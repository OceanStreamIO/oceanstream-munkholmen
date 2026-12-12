"""Count the 38 kHz echoes of the middle of the water column by night and by day.

Reads the published whole-deployment MVBS (10 s x 0.5 m), from outputs/ when it is there
or else from the public bucket, checks it against outputs/MANIFEST.csv, and writes
site/assets/data/day-night.json.

A cell counts as an echo when it is louder than -75 dB, between 15 and 65 m: below the
band that fills the upper 12 m at all hours, and clear of the seabed at 72.7-74.6 m.
Night is from sunset to sunrise at the buoy (NOAA's solar equations). 10 April is left
out of the averages: for 3.5 hours of it the echosounder pinged every 0.17 s, which put a
false bottom at 15-35 m.
"""
import csv
import hashlib
import json
import math
import urllib.request
from pathlib import Path

import numpy as np
import xarray as xr

ROOT = Path(__file__).resolve().parents[2]
RELATIVE = 'ek80/campaign/campaign_mvbs_short_pulse.nc'
PUBLIC = 'https://oceanstream-bucket.s3.waw3-1.cloudferro.com/munkholmen/dataset/'
LATITUDE, LONGITUDE = 63.4575, 10.3722
THRESHOLD, TOP, BOTTOM = -75.0, 15.0, 65.0


def source_file():
    path = ROOT / 'outputs' / RELATIVE
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(PUBLIC + RELATIVE, path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    with (ROOT / 'outputs/MANIFEST.csv').open() as handle:
        expected = next(row['sha256'] for row in csv.DictReader(handle) if row['path'] == RELATIVE)
    assert digest == expected, 'The MVBS file differs from the published manifest'
    return path, digest


def sun_minutes(day):
    """Sunrise and sunset in minutes after midnight UTC, for a date."""
    number = int((day - day.astype('datetime64[Y]')).astype(int)) + 1
    g = 2 * math.pi / 365 * (number - 0.5)
    equation = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g)
                         - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    declination = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g)
                   + 0.000907 * math.sin(2 * g) - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    latitude = math.radians(LATITUDE)
    half_day = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(latitude) * math.cos(declination))
                                      - math.tan(latitude) * math.tan(declination)))
    return 720 - 4 * (LONGITUDE + half_day) - equation, 720 - 4 * (LONGITUDE - half_day) - equation


def clock(minutes):
    return f'{int(minutes // 60):02d}:{int(minutes % 60):02d}'


def analyse(sv, time, depth, threshold=THRESHOLD, top=TOP, bottom=BOTTOM):
    layer = sv[:, (depth >= top) & (depth <= bottom)]
    valid = np.isfinite(layer)
    loud = valid & (np.where(valid, layer, -999) > threshold)
    days = time.astype('datetime64[D]')
    minutes = (time - days).astype('timedelta64[s]').astype(float) / 60
    night = np.zeros(len(time), bool)
    for day in np.unique(days):
        sunrise, sunset = sun_minutes(day)
        here = days == day
        night[here] = (minutes[here] < sunrise) | (minutes[here] > sunset)
    used = days > np.datetime64('2026-04-10')
    share = lambda mask: 100 * loud[mask].sum() / valid[mask].sum()
    hours = time.astype('datetime64[h]')
    hourly = {str(hour) + ':00Z': round(float(share(hours == hour)), 2) for hour in np.unique(hours)}
    return share(used & night), share(used & ~night), hourly


def main():
    path, digest = source_file()
    with xr.open_dataset(path) as ds:
        sv = ds['Sv'].isel(channel=0).transpose('ping_time', 'depth').values
        time, depth = ds['ping_time'].values, ds['depth'].values
    night, day, hourly = analyse(sv, time, depth)
    sun = {str(d): dict(zip(('sunrise_utc', 'sunset_utc'), map(clock, sun_minutes(d))))
           for d in np.unique(time.astype('datetime64[D]'))}
    result = {
        'source': f'outputs/{RELATIVE}', 'source_sha256': digest,
        'method': f'Share of valid 38 kHz MVBS cells louder than {THRESHOLD:g} dB between {TOP:g} and {BOTTOM:g} m, '
                  'from 11 April to the end of the record. Night is from sunset to sunrise at the buoy.',
        'night_percent': round(float(night), 2), 'day_percent': round(float(day), 2),
        'sun': sun, 'hourly_percent': hourly,
    }
    (ROOT / 'site/assets/data/day-night.json').write_text(json.dumps(result, indent=2) + '\n')
    print(f'night {night:.2f}%  day {day:.2f}%')
    for threshold, top, bottom in [(-80, 15, 65), (-70, 15, 65), (-65, 15, 65), (-75, 15, 40), (-75, 40, 65)]:
        n, d, _ = analyse(sv, time, depth, threshold, top, bottom)
        print(f'  {threshold} dB, {top}-{bottom} m: night {n:.3f}%  day {d:.3f}%')


if __name__ == '__main__':
    main()

"""Reproduce the article's ADCP/CTD summaries and figures from checked-in data.

Run with numpy, pandas, xarray, netCDF4 and matplotlib installed.
Preserves instrument-invalid velocities and excludes flagged seabed sidelobes.
No extra correlation/tilt screening, gap filling or acoustic attribution is done.
"""
from pathlib import Path
import hashlib
import json

import numpy as np
import pandas as pd
import xarray as xr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'site/assets/sensors'
DATA = ROOT / 'site/assets/data'
INK, TEAL, GOLD, PAPER = '#102e39', '#28777d', '#b17732', '#f6f4ed'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = pd.read_csv(ROOT / 'outputs/MANIFEST.csv').set_index('path')
    inputs = ['adcp/munkholmen_adcp_currents_5min.nc', 'ctd/munkholmen_ctd_1min.csv']
    for name in inputs:
        assert digest(ROOT / 'outputs' / name) == manifest.loc[name, 'sha256'], name
    ds = xr.load_dataset(ROOT / 'outputs' / inputs[0])
    ctd = pd.read_csv(ROOT / 'outputs' / inputs[1], parse_dates=['time'])
    times = pd.DatetimeIndex(ds.time.values)
    clean = ~ds.sidelobe_contaminated.values.astype(bool)
    speed = ds.current_speed.values.copy()
    speed[:, ~clean] = np.nan
    depth = ds.depth.values
    stats = []
    for i, d in enumerate(depth):
        finite = speed[:, i][np.isfinite(speed[:, i])]
        stats.append(dict(depth_m=float(d), sidelobe_excluded=bool(not clean[i]),
                          valid_profiles=int(len(finite)), total_profiles=len(times),
                          median_speed_m_s=float(np.median(finite)) if len(finite) else None,
                          p95_speed_m_s=float(np.quantile(finite, .95)) if len(finite) else None))
    gaps = [dict(before=times[i-1].isoformat(), after=times[i].isoformat())
            for i in range(1, len(times)) if (times[i]-times[i-1]).total_seconds() > 600]
    summary = {
        'source_sha256': {name: digest(ROOT/'outputs'/name) for name in inputs},
        'method': 'Summaries of the published products; original invalid values retained; sidelobe_contaminated cells excluded. No added velocity QC or gap filling.',
        'adcp': {'profiles': len(times), 'start_utc': times[0].isoformat(),
                 'end_utc': times[-1].isoformat(), 'gaps': gaps, 'cells': stats},
        'ctd': {'rows': len(ctd), 'start_utc': ctd.time.iloc[0].isoformat(),
                'end_utc': ctd.time.iloc[-1].isoformat(),
                'values': {col: {'min': float(ctd[col].min()), 'max': float(ctd[col].max()),
                                 'mean_of_minute_means': float(ctd[col].mean()),
                                 'first': float(ctd[col].iloc[0]), 'last': float(ctd[col].iloc[-1])}
                           for col in ['salinity_PSU', 'temperature_degC', 'pressure_dbar']}}
    }
    (DATA / 'sensor-summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    pd.DataFrame(stats).to_csv(DATA/'adcp-depth-summary.csv', index=False)

    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                         'axes.labelcolor': INK, 'text.color': INK,
                         'xtick.color': INK, 'ytick.color': INK,
                         'axes.edgecolor': '#a7b7b7', 'figure.facecolor': PAPER,
                         'axes.facecolor': '#e3e7e5', 'savefig.facecolor': PAPER})
    fig, (ax, profile) = plt.subplots(1, 2, figsize=(11.4, 4.6),
                                     gridspec_kw={'width_ratios': [3.6, 1]}, layout='constrained')
    cmap = LinearSegmentedColormap.from_list('currents', ['#205b86','#88c4d2','#f7f6ef','#e5b872','#a45b29'])
    east = ds.east_velocity.values.copy()
    east[~np.isfinite(speed)] = np.nan
    edges_y = np.r_[depth - 2.5, depth[-1] + 2.5]
    # Plot individual five-minute windows; no polygons span the missing files.
    x = mdates.date2num(times.to_pydatetime())
    breaks = np.r_[0, np.flatnonzero(np.diff(x) > 10/1440)+1, len(x)]
    for a, b in zip(breaks[:-1], breaks[1:]):
        edges_x = np.r_[x[a]-2.5/1440, (x[a:b-1]+x[a+1:b])/2, x[b-1]+2.5/1440]
        mesh = ax.pcolormesh(edges_x, edges_y, np.ma.masked_invalid(east[a:b].T),
                             cmap=cmap, vmin=-.2, vmax=.2, rasterized=True)
    ax.axhspan(depth[13]-2.5, depth[-1]+2.5, facecolor='#c8cecb', hatch='///', edgecolor='#8c9c99', linewidth=0)
    ax.set(ylim=(77, 1), ylabel='Nominal depth (m)', title='Current component towards east / west')
    ax.xaxis.set_major_locator(mdates.DayLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d Apr'))
    ax.xaxis.set_minor_locator(mdates.HourLocator(byhour=[12]))
    ax.set_xlim(x[0]-2.5/1440, x[-1]+2.5/1440)
    ax.set_xlabel('2026 · UTC; grey gaps contain no usable samples')
    cb=fig.colorbar(mesh, ax=ax, orientation='horizontal', pad=.13, fraction=.055, extend='both')
    cb.set_label('Eastward velocity (m/s)     negative = west     positive = east')
    med = [s['median_speed_m_s'] if s['median_speed_m_s'] is not None else np.nan for s in stats]
    profile.barh(depth, med, height=3.6, color=TEAL)
    profile.axhspan(depth[13]-2.5, depth[-1]+2.5, facecolor='#c8cecb', hatch='///', edgecolor='#8c9c99', linewidth=0)
    profile.set(ylim=(77,1), xlim=(0,.18), title='Median speed', xlabel='Horizontal speed (m/s)')
    profile.set_xticks([0,.08,.16])
    profile.grid(axis='x', alpha=.2)
    for ax_ in (ax, profile):
        ax_.spines[['top','right']].set_visible(False)
    fig.savefig(OUT/'adcp-currents.png', dpi=200)
    plt.close(fig)

    fig, axs = plt.subplots(2, 1, figsize=(10.8, 4.5), sharex=True, layout='constrained')
    for ax_, col, color, label in zip(axs, ['salinity_PSU','temperature_degC'], [TEAL,GOLD],
                                     ['Salinity (PSU)', 'Temperature (°C)']):
        ax_.plot(ctd.time, ctd[col], color=color, linewidth=1.6)
        ax_.set_ylabel(label)
        ax_.set_facecolor(PAPER)
        ax_.grid(alpha=.22)
        ax_.spines[['top','right']].set_visible(False)
    axs[0].set_title('A near-surface record at about 1.1 dbar', loc='left', pad=12)
    axs[1].xaxis.set_major_locator(mdates.HourLocator())
    axs[1].xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    axs[1].set_xlabel('13 April 2026 · UTC · one-minute means')
    axs[1].set_xlim(ctd.time.iloc[0], ctd.time.iloc[-1])
    fig.savefig(OUT/'ctd-water-properties.png', dpi=200)
    plt.close(fig)
    manifest_path = DATA/'asset-manifest.json'
    assets = json.loads(manifest_path.read_text())
    generated = [('adcp-currents.png', inputs[0]), ('ctd-water-properties.png', inputs[1])]
    for name, source in generated:
        relative = 'assets/sensors/' + name
        assets = [a for a in assets if a['file'] != relative]
        assets.append({'file': relative, 'source': 'outputs/' + source,
                       'source_sha256': digest(ROOT/'outputs'/source),
                       'sha256': digest(OUT/name), 'credit': 'SINTEF OceanLab data; OceanStream figure',
                       'rights': 'CC0 1.0', 'transform': 'processing/story/analyze_sensors.py; no gap filling; ADCP requires both horizontal components and excludes flagged seabed sidelobes'})
    manifest_path.write_text(json.dumps(assets, indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()

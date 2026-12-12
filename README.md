# OceanStream at Munkholmen Observatory, April 2026

Processing code, configuration and data products for the echosounder deployment on the SINTEF OceanLab Munkholmen buoy in Trondheim Fjord, 10–14 April 2026.

A Simrad EK80 WBT Mini (38 and 200 kHz) pinged from the buoy's moonpool for 3.5 days while the buoy's own Nortek Signature100 ADCP and Sea-Bird SBE19plus CTD recorded currents and water properties. The raw echosounder data were first processed on the edge device that collected them, an NVIDIA Jetson Orin NX with 16 GB of memory, using [echopype](https://github.com/OSOceanAcoustics/echopype) and the [OceanStream](https://github.com/OceanStreamIO/oceanstream-cli) batch pipeline. The products here come from a second run of the same pipeline on the Prefect worker of the OceanStream Denoise Lab, on the [EDITO DataLab](https://datalab.dive.edito.eu), made the way the lab runs it: reading the raw files from the Azure file share they were uploaded to, and writing every product to object storage.

<img width="3006" height="1834" alt="munkholmen-edge-to-cloud" src="https://github.com/user-attachments/assets/4ff5556c-69b9-40ab-bb3b-9e884ddad1f0" />

## Contents

The story of the deployment is [Listening beneath Munkholmen](https://library.oceanstream.io/oceanlab-storymap/),
a story map, also as [an article](docs/blog/listening-beneath-munkholmen.md) and
[a PDF](output/pdf/listening-beneath-munkholmen.pdf). [site/README.md](site/README.md)
says how the site is built.

| Path | What it holds |
|---|---|
| `outputs/` | The small data products, and `MANIFEST.csv` with checksums for every product file |
| `processing/` | The scripts and configuration that produced them |
| `metadata/` | The dataset description, the dataset record metadata, and the water properties used for calibration |
| `stac/` | The STAC catalogue of the products in the bucket, with absolute links so it opens from a clone |
| `site/` | The story map, built with [PostDoc](https://postdoc.dev) |
| `docs/` | The documentation, as Markdown pages ready for a MkDocs site: getting the data, the products, the processing, the Denoise Lab, the software, and the technical report for the project. Start at `docs/index.md` |
| `requirements.txt` | Package versions used for the run |

The EK80 MVBS stores, the ADCP echosounder Sv and the full-rate CTD record are not in this repository; they are in the public bucket described below, and `outputs/MANIFEST.csv` lists their checksums. The raw EK80 files (124 GB) are not distributed.

## Where the data are

Everything the run produced is in a public S3 bucket at CloudFerro (Warsaw), readable without credentials:

`s3://oceanstream-bucket/munkholmen/` — endpoint `https://s3.waw3-1.cloudferro.com`, or over HTTPS at `https://oceanstream-bucket.s3.waw3-1.cloudferro.com/munkholmen/`

| Prefix | What it holds |
|---|---|
| `dataset/` | The packaged dataset: everything in `outputs/` plus the files marked † below, the dataset README, the processing files and `MANIFEST.csv` |
| `sv/YYYY-MM-DD/` | Sv at the full ping rate in 0.106 m range bins, one Zarr store per day |
| `products/YYYY-MM-DD/` | The denoised, seabed-masked and pruned Sv, the MVBS (Zarr and NetCDF), and echograms of each stage |
| `products/MUNKHOLMEN_2026/` | The whole-deployment MVBS (Zarr) |
| `products/campaign/` | The whole-deployment echograms |
| `products/collection.json` | The STAC Collection: one Item per day (`products/YYYY-MM-DD/item.json`) listing that day's stores, NetCDF files and echograms, and the whole-deployment and dataset files as Collection assets |

The STAC catalogue starts at `https://oceanstream-bucket.s3.waw3-1.cloudferro.com/munkholmen/products/collection.json`. A [STAC Browser](https://project-oceanstream-766383-0.lab.dive.edito.eu/) on the EDITO DataLab shows it ready-made, and any STAC client can read it. `stac/` in this repository holds the same documents with every link absolute. In all, `sv/` holds 1.8 GB in 9 500 objects, `products/` 0.6 GB in 9 100, and `dataset/` 0.2 GB in 65 files.

The bucket and the STAC Browser are in the OceanStream project space on the [EDITO DataLab](https://datalab.dive.edito.eu), where the processing ran. The packaged dataset in `dataset/` will also be deposited on Zenodo: `metadata/zenodo.json` holds the record's metadata, and the DOI will be added here once the deposit exists.

The denoised, seabed-masked and pruned stores do not repeat the Sv. They hold what each step removed — one flag bit per filter, the background noise level of every ping, and the pings that pruning kept — and oceanstream rebuilds the Sv from them and the `sv/` store when they are opened (see "Reading the data").

## Data products

`metadata/dataset_README.md` is the full description: variables, units, file formats, processing steps, recording gaps and known limitations. Read it before using the data. Files marked † are in the bucket and the published dataset only.

| Product | File |
|---|---|
| EK80 MVBS, whole deployment (10 s × 0.5 m cells) | `outputs/ek80/campaign/campaign_mvbs_short_pulse.nc` and `.zarr.zip` † |
| EK80 MVBS, one per day | `outputs/ek80/YYYY-MM-DD/*--mvbs.nc` and `.zarr.zip` † |
| EK80 MVBS echograms, per day and whole deployment | `outputs/ek80/*/echograms/*.png` † |
| Gaps between pings longer than 5 s | `outputs/ek80/ek80_recording_gaps.csv` |
| ADCP currents, ENU, 5-minute averages | `outputs/adcp/munkholmen_adcp_currents_5min.nc` |
| ADCP echosounder Sv at 70, 90 and 120 kHz | `outputs/adcp/munkholmen_adcp_echosounder_sv.nc` † |
| CTD, 1-minute means | `outputs/ctd/munkholmen_ctd_1min.csv` |
| CTD, full rate | `outputs/ctd/munkholmen_ctd_4hz.csv` † |
| EK80 Sv, full ping rate, and the denoising masks | bucket `sv/` and `products/` |
| EK80 echograms of the Sv, denoised, pruned and MVBS data, in three colour maps | bucket `products/YYYY-MM-DD/{raw,denoised,pruned,mvbs}/` |

### Reading the data

```python
import xarray as xr

# from outputs/ after packaging, or from the bucket's dataset/ folder
mvbs = xr.open_dataset("outputs/ek80/campaign/campaign_mvbs_short_pulse.nc")
sv_38 = mvbs["Sv"].isel(channel=0)   # channel 1 is 200 kHz

# straight from the bucket, without credentials. zarr_format=3 is needed: the
# bucket answers 403, not 404, for the Zarr v2 files xarray looks for first.
base = "https://oceanstream-bucket.s3.waw3-1.cloudferro.com/munkholmen"
campaign = xr.open_zarr(f"{base}/products/MUNKHOLMEN_2026/campaign_mvbs_short_pulse.zarr", zarr_format=3)
mvbs_day = xr.open_zarr(f"{base}/products/2026-04-12/2026-04-12--short_pulse--mvbs.zarr", zarr_format=3)

# the pruned Sv, rebuilt from its masks and the sv/ store (needs oceanstream)
from oceanstream.echodata.products import resolve_at

S3 = {"anon": True, "client_kwargs": {"endpoint_url": "https://s3.waw3-1.cloudferro.com"}}

def open_public(uri):
    return xr.open_zarr(uri, zarr_format=3, storage_options=S3)

pruned = "s3://oceanstream-bucket/munkholmen/products/2026-04-12/2026-04-12--short_pulse--pruned.zarr"
sv = resolve_at(open_public(pruned), pruned, open_public)
```

The `dataset/` folder holds plain files (NetCDF, zipped Zarr, CSV, PNG) that download over HTTPS, e.g. `https://oceanstream-bucket.s3.waw3-1.cloudferro.com/munkholmen/dataset/MANIFEST.csv`, or all at once with `aws s3 sync --no-sign-request --endpoint-url https://s3.waw3-1.cloudferro.com --region us-east-1 s3://oceanstream-bucket/munkholmen/dataset/ .` (any region works; the CLI just needs one).

A Zarr store is a folder of many small objects, not one file, so its URL does not download in a browser. Copy one the same way, e.g. `aws s3 sync --no-sign-request --endpoint-url https://s3.waw3-1.cloudferro.com --region us-east-1 s3://oceanstream-bucket/munkholmen/products/MUNKHOLMEN_2026/campaign_mvbs_short_pulse.zarr campaign_mvbs_short_pulse.zarr`; the copy opens with a plain `xr.open_zarr`. In the STAC catalogue every Zarr asset carries `xarray:open_kwargs`, so xarray-aware STAC clients open them correctly.

Three things to know before interpreting the data:

- The 200 kHz channel is dominated by noise below about 10 m.
- The band at 15–35 m between 12:10 and 15:38 on 10 April (38 kHz) is consistent with a false bottom caused by the fast ping rate used during those hours, not biology.
- The echosounder was not calibrated with a reference sphere; Sv uses the factory gains stored in the raw files.

## Processing

| Step | Script |
|---|---|
| Copy the ADCP, CTD and EK80 index files from the Azure file share | `processing/fetch_from_fileshare.py` |
| ADCP and CTD products, and the water properties for the EK80 calibration | `processing/process_munkholmen_sensors.py` |
| Table of recording gaps, read from the EK80 `.idx` files | `processing/export_ping_gaps.py` |
| EK80: raw → Sv, then denoise → seabed mask → prune → MVBS → echograms → whole-deployment MVBS | `processing/run-munkholmen-apr2026.sh` with `processing/munkholmen_denoise.toml` |
| Echogram previews (≤2000 px), run by the script above | `processing/make_thumbnails.py` |
| Write the empty chunks Zarr skips, so the public stores read without listing rights; run by the script above | `processing/fill_empty_chunks.py` |
| Run the EK80 script on the Denoise Lab's Prefect worker | `processing/submit_to_denoise_lab.py` |
| Assemble `outputs/` and the dataset | `processing/package_munkholmen_dataset.py` |
| STAC catalogue, in the bucket and in `stac/` | `processing/publish_stac.py` |

The EK80 run script is a thin wrapper around `process_from_raw.py` from the oceanstream-cli repository. It runs it in the two steps the OceanStream Denoise Lab uses: first the Sv of each day, one process per day, into the `sv` container; then everything from denoising on, which reads that Sv and writes into the `products` container. Raw files are read straight from the file share and deleted once converted. What differs from an open-ocean survey run:

- every file is cropped to 100 m range (the recording range alternated between 100 m and 500 m over a 74 m seabed);
- sound speed and absorption come from the measured temperature (ADCP) and salinity (CTD), not the values entered in the EK80 software;
- Sv is averaged into 0.106 m range bins and stored as 32-bit floats, so that a full day can be denoised in 16 GB of memory;
- the denoise reference layers sit inside the 74 m water column;
- the seabed is detected at the leading edge of its echo — the seabed surface — and masked from 0.5 m above it;
- no GPS merge, no NASC and no map tiles, because the platform is stationary;
- one pulse setting throughout, so there is no combined long- and short-pulse echogram.

The same days are also set up in the OceanStream Denoise Lab, as the survey `munkholmen-2026` with the preset `munkholmen-fjord` (this repository's `munkholmen_denoise.toml`), for trying other denoising parameters on the most representative day, 12 April. The survey carries the settings above — the 100 m crop, the range bins, the transducer depth, the measured water properties, no GPS — and starts each run with the seabed mask (leading edge, 0.5 m), the 1 m surface exclusion and the 0.5 m × 10 s MVBS, so a lab run reproduces this processing: Sv the lab computes for a day matches the published `sv/` store exactly.

## Software

| | |
|---|---|
| [oceanstream](https://github.com/OceanStreamIO/oceanstream-cli) | The batch pipeline (`scripts/batch_processing/process_from_raw.py`), the stores of masks over a shared Sv, the seabed detectors and the STAC writer. It is on PyPI as `oceanstream` (0.1.1, January 2026), but that release predates this work — the product stores, the STAC catalogue, the shallow-site options and the leading-edge seabed line came later — so install it from the repository, as in "Reproducing" |
| [echopype](https://github.com/OceanStreamIO/echopype), branch `oceanstream-integration` | The OceanStream fork of echopype, which converts the raw files and computes Sv |
| OceanStream Denoise Lab | The web application the products were made with: it runs the pipeline on a Prefect worker, keeps every product in object storage, and shows the echograms of each stage side by side. It runs on the EDITO DataLab and will be released as open source under [OceanStreamIO](https://github.com/OceanStreamIO); it is growing from a tool for tuning the denoising into a web lab for the whole echodata processing chain |
| [EDITO DataLab](https://datalab.dive.edito.eu) | The platform of the European Digital Twin Ocean, on which the lab, the bucket and the STAC Browser run |

`docs/software.md` says more about each.

## Reproducing

The run starts from the raw EK80, ADCP and CTD files, which are not part of this repository.

```bash
# 1. Python packages
pip install -r requirements.txt

# 2. echopype (OceanStream fork) and oceanstream-cli, next to this repository.
#    The PyPI release of oceanstream is older than this work: use the repository,
#    which has the --seabed-line option (October 2026) the run script needs.
git clone -b oceanstream-integration https://github.com/OceanStreamIO/echopype.git
git clone https://github.com/OceanStreamIO/oceanstream-cli.git oceanstream
pip install -e ./echopype -e ./oceanstream

# 3. The small raw inputs from the file share (the EK80 files are read in step 5)
cd oceanstream-munkholmen/processing
export AZURE_STORAGE_CONNECTION_STRING='…'   # the storage account holding the share
python fetch_from_fileshare.py --share sintef-ek80-oceanlab --dest ~/data/raw/ek80 --include '*.idx'
python fetch_from_fileshare.py --share sintef-ek80-oceanlab --dest ~/data/raw \
    --include 'adcp/*' --include 'ctd/*'

# 4. Sensors first: this writes the water properties the EK80 run reads
python process_munkholmen_sensors.py --adcp-dir ~/data/raw/adcp --ctd-dir ~/data/raw/ctd \
    --out-dir ~/data/munkholmen_2026/sensors
python export_ping_gaps.py --raw-dir ~/data/raw/ek80 --out ~/data/munkholmen_2026/ek80_recording_gaps.csv

# 5. EK80 pipeline, raw files from the share, products to S3
#    (S3 endpoint and keys from AWS_S3_ENDPOINT and AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY)
RAW_SOURCE=fileshare FILE_SHARE=sintef-ek80-oceanlab \
STORAGE_BACKEND=s3 S3_BUCKET=my-bucket S3_PREFIX=munkholmen \
EXPERIMENT_ROOT=~/data/munkholmen_2026 SV_PARALLEL_DAYS=1 ./run-munkholmen-apr2026.sh

# 6. Package, and publish the STAC catalogue
python package_munkholmen_dataset.py --root ~/data/munkholmen_2026 \
    --products s3://my-bucket/munkholmen/products
python publish_stac.py --root s3://my-bucket/munkholmen \
    --public-base https://my-bucket.<endpoint host>/munkholmen --copy ../stac
```

With the raw files already on disk, run step 5 with `RAW_SOURCE=local RAW_DIR=~/data/raw/ek80`; with `STORAGE_BACKEND=local` the products go under `EXPERIMENT_ROOT` and step 6 needs no `--products`. `RESUME_STAGE=5` re-runs everything from denoising without touching the Sv (`submit_to_denoise_lab.py --products-only` on the lab). Each day in flight needs 10–16 GB of memory and up to 30 GB of scratch, so raise `SV_PARALLEL_DAYS` only on a host sized for it.

The published products were made on the Denoise Lab's Prefect worker instead of step 5: `submit_to_denoise_lab.py` packs the run script, the denoise configuration and the water properties into a bundle, uploads it to the lab's `batch/` area and starts the lab's `denoise-lab-batch/batch` deployment, which runs both steps one day at a time with the worker's pipeline and credentials. That run took 6.3 hours, one day at a time on 8 CPUs; the one on the Jetson about 6 hours. On 5 October 2026 the products were made again from the same Sv (`--products-only`, 1.8 hours) to mask the seabed from its leading edge instead of the deepest seabed echo, which had left the edge of the seabed echo visible above the mask in up to 13 % of pings.

## Project and funding

This deployment is work package 2 of *Digital Solutions for Automated Monitoring of Seaweed Farm Operations*, a twelve-month project (2026) of Pine View Software AS, the company behind OceanStream, with SINTEF Ocean AS as R&D supplier, co-funded by Akershus fylkeskommune (AFK). The project builds and tests an automated way of monitoring seaweed farms from uncrewed surface vessels and fixed sensors. This work package put an echosounder on the SINTEF OceanLab Munkholmen buoy for five days to produce a benchmark water-column dataset, characterise the platform's noise, and run the OceanStream edge-to-cloud pipeline on real field data. What came out of it, what was learned and what is still open are in [docs/report.md](docs/report.md), written to serve as the technical part of the project report.

## Licence and credits

The code is released under the MIT licence (see `LICENSE`). The data products in `outputs/` and in the bucket are released under CC0 1.0. The photographs in `site/assets/photos/` are under neither licence: ask before reusing them.

The EK80 WBT Mini was loaned by NTNU. The ADCP and CTD data come from the SINTEF OceanLab Munkholmen observatory. Built on [echopype](https://github.com/OSOceanAcoustics/echopype).

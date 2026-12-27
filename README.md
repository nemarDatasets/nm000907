# Replication Data for: Attending multiple languages: the relation between individual multilingual language use and attentional control

## Overview

This BIDS 1.10.0 derivative contains continuous fNIRS data from the attentional blink task in DataverseNL release 1.1. It includes **27 subjects** and **27 SNIRF recordings** (one per subject), **44 channels per recording** (22 source-detector pairs, each with HbO and HbR), sampled at **7.8125 Hz** (0.128 seconds between samples), with **13.74 hours** of recording in total.

The signals are processed oxygenated and deoxygenated hemoglobin changes, not raw optical intensities. The source authors converted raw intensity to optical density and then to hemoglobin changes with the modified Beer-Lambert law (partial path length correction of 0.1). The raw intensities are not in the release. No filtering, resampling, cropping or rescaling was applied during the conversion to BIDS.

## Source

- Dataset record: Saskia Nijmeijer, *Replication Data for: Attending multiple languages: the relation between individual multilingual language use and attentional control*, DataverseNL, version 1.1, https://doi.org/10.34894/TMF6J8 (DOI 10.34894/TMF6J8).
- Associated preprint: https://doi.org/10.31234/osf.io/kuv7f.
- Licence: CC0-1.0, as stated by the source record.

Please cite both the dataset record and the preprint.

## Scope

Of the three release files, only `HbDataLagBlink.mat` contains fNIRS recordings. The conversion retained all 27 time series and their stimulus groups. It omitted the original MATLAB container, local folder descriptions and probe head mesh. `data_share.csv` (questionnaire and behavioural scores of 53 participants) and `metadata_behavioral_data.csv` (its variable descriptions) are not converted or included; they are available from the source record.

The source record describes 55 students. The preprint states: "Due to technical issues, fNIRS was only recorded for a subset of the participants (n=27)." These 27 are the subjects in this dataset. `participants.tsv` contains only the 27 participant labels.

## Recording

According to the preprint, data were recorded with a NIRScout system and NIRStar software (NIRx), with 8 sources and 8 detectors (760 and 850 nm) in an EasyCap textile cap. The preprint reports an acquisition rate of approximately 7.8 Hz. The montage covers the prefrontal cortex on both hemispheres.

## Task and events

In `task-attentionalblink`, participants reported up to two targets in a rapid stream of items. The second target was the third (Lag 3) or eighth (Lag 8) item after the first. The 27 event tables contain 10,056 events. Onsets are relative to the first sample, and `value` is the stimulus amplitude stored there, not an event code.

The release does not define its event names. Read against the conditions in the preprint, they presumably mean:

| trial_type | presumed condition |
| --- | --- |
| `Lag00` | no-target trial |
| `Lag01` | single-target trial |
| `Lag3Det` | Lag 3 trial, second target reported (no blink) |
| `Lag3unDet` | Lag 3 trial, second target missed (blink) |
| `Lag8` | Lag 8 trial |

## Contents

- `sub-*/nirs/`: SNIRF recordings with BIDS sidecars and channel, optode and event tables.
- `derivatives/fnirs-montage/`: approximate optode and channel positions in fsaverage space.
- `derivatives/neuralreport/`: automated quality report covering all 27 recordings.
- `code/`: conversion scripts, processing example, and quality-check and review records.

## Known issues

- One recording has no Lag 3 events because both Lag 3 groups are empty in the source file.
- Units are given as uM, following the convention of the toolbox used by the source authors; the release does not state a unit. With the 0.1 path length correction the values are larger than usual micromolar estimates.
- The source file does not state the coordinate frame of the optode positions.

## Privacy

The SNIRF measurement date and time fields contain `unknown`. The participant table excludes demographics and questionnaire responses.

## Ethics

Quoted from the associated preprint (https://doi.org/10.31234/osf.io/kuv7f): "The study was approved by the local ethics committee of the faculty of Behavioral and Social Sciences of the University of Groningen and written informed consent was given by all participants."

## Provenance and File Inventory

The current `HEAD` revision contains 27 hydrated NIRx SNIRF recordings (`0` unhydrated, `0` zero-signal channels marked `good`), and zero `.zip`, image, document, `.mat`, `.sd`, or `.nirs` files outside `derivatives/neuralreport/report.html`. Source deposit: DataverseNL `https://doi.org/10.34894/TMF6J8` (v1.1, `CC0-1.0`). Any `image-or-document-file` or `mat/superseded-absent` entries in prior screen reports refer strictly to earlier removed commits.

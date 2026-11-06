# Review packet: dataverse_10_34894_tmf6j8

- cid: doi:10.34894/tmf6j8 | family: NIRS-toolbox nirs.core.Data (.mat) | census format: NIRS-toolbox nirs.core.Data (.mat) | device: unknown | licence: CC0-1.0 | census hours  | census participants 
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/dataverse_10_34894_tmf6j8/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/546deb190c/scripts/fnirs_bids (commit 546deb190c)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/546deb190c/scripts/fnirs_bids/configs/dataverse_10_34894_tmf6j8.json

## Gate report
```json
{
 "id": "dataverse_10_34894_tmf6j8",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 110,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 109,
   "warning:TOO_FEW_AUTHORS": 1
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 27,
  "ok": 27,
  "data_exact": 27,
  "n_times_ok": 27,
  "time_equal": 27,
  "mne_ok": 27
 },
 "events": {
  "expected": 10056,
  "tsv": 10056,
  "src_stim_rows": 10056,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0,
  "onsets_beyond_recording": 0,
  "onset_unparsable": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 169,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 169,
 "bytes": 144205762,
 "subjects": 27,
 "hours": 13.741,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format table; formats seen {'duplicates_by_fingerprint': 0}; selected 27; ok 27; fail 0; subjects 27 (census measured unknown); hours 13.741; subject rules {'regex': 27}
- errors: 0
- first and last recordings (of 27):
  - {"bids": "sub-20/nirs/sub-20_task-attentionalblink_nirs.snirf", "n_times_src": 12668, "n_times_out": 12668, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 376, "events_tsv": 376, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 1621.5, "pos_dim": 3, "mne_ok": true, "notes": ["hemoglobin channels as released by the NIRS toolbox (link types hbo / hbr)", "optode positions from the NIRS toolbox probe (optodes_registered), unit as stated (mm)", "hemoglobin unit uM written as SNIRF dataUnit (from the documented export convention of the software, not the dataset (NIRS toolbox nirs.modules.BeerLambertLaw (https://github.com/huppertt/nirs-toolbox/blob/master/%2Bnirs/%2Bmodules/BeerLambertLaw.m); release file description of)); values unchanged", "probe wavelengths [760.0, 850.0] nm (hemoglobin-only source file) from stated by the associated paper (Nijmeijer et al. 2
  - {"bids": "sub-21/nirs/sub-21_task-attentionalblink_nirs.snirf", "n_times_src": 14417, "n_times_out": 14417, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 371, "events_tsv": 371, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 1845.38, "pos_dim": 3, "mne_ok": true, "notes": ["hemoglobin channels as released by the NIRS toolbox (link types hbo / hbr)", "optode positions from the NIRS toolbox probe (optodes_registered), unit as stated (mm)", "hemoglobin unit uM written as SNIRF dataUnit (from the documented export convention of the software, not the dataset (NIRS toolbox nirs.modules.BeerLambertLaw (https://github.com/huppertt/nirs-toolbox/blob/master/%2Bnirs/%2Bmodules/BeerLambertLaw.m); release file description of)); values unchanged", "probe wavelengths [760.0, 850.0] nm (hemoglobin-only source file) from stated by the associated paper (Nijmeijer et al. 
  - {"bids": "sub-22/nirs/sub-22_task-attentionalblink_nirs.snirf", "n_times_src": 15019, "n_times_out": 15019, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 379, "events_tsv": 379, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 1922.43, "pos_dim": 3, "mne_ok": true, "notes": ["hemoglobin channels as released by the NIRS toolbox (link types hbo / hbr)", "optode positions from the NIRS toolbox probe (optodes_registered), unit as stated (mm)", "hemoglobin unit uM written as SNIRF dataUnit (from the documented export convention of the software, not the dataset (NIRS toolbox nirs.modules.BeerLambertLaw (https://github.com/huppertt/nirs-toolbox/blob/master/%2Bnirs/%2Bmodules/BeerLambertLaw.m); release file description of)); values unchanged", "probe wavelengths [760.0, 850.0] nm (hemoglobin-only source file) from stated by the associated paper (Nijmeijer et al. 
  - {"bids": "sub-51/nirs/sub-51_task-attentionalblink_nirs.snirf", "n_times_src": 15353, "n_times_out": 15353, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 374, "events_tsv": 374, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 1965.18, "pos_dim": 3, "mne_ok": true, "notes": ["hemoglobin channels as released by the NIRS toolbox (link types hbo / hbr)", "optode positions from the NIRS toolbox probe (optodes_registered), unit as stated (mm)", "hemoglobin unit uM written as SNIRF dataUnit (from the documented export convention of the software, not the dataset (NIRS toolbox nirs.modules.BeerLambertLaw (https://github.com/huppertt/nirs-toolbox/blob/master/%2Bnirs/%2Bmodules/BeerLambertLaw.m); release file description of)); values unchanged", "probe wavelengths [760.0, 850.0] nm (hemoglobin-only source file) from stated by the associated paper (Nijmeijer et al. 
  - {"bids": "sub-53/nirs/sub-53_task-attentionalblink_nirs.snirf", "n_times_src": 12818, "n_times_out": 12818, "n_ch_src": 44, "data_exact": true, "time_equal": true, "events_src": 379, "events_tsv": 379, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 1640.7, "pos_dim": 3, "mne_ok": true, "notes": ["hemoglobin channels as released by the NIRS toolbox (link types hbo / hbr)", "optode positions from the NIRS toolbox probe (optodes_registered), unit as stated (mm)", "hemoglobin unit uM written as SNIRF dataUnit (from the documented export convention of the software, not the dataset (NIRS toolbox nirs.modules.BeerLambertLaw (https://github.com/huppertt/nirs-toolbox/blob/master/%2Bnirs/%2Bmodules/BeerLambertLaw.m); release file description of)); values unchanged", "probe wavelengths [760.0, 850.0] nm (hemoglobin-only source file) from stated by the associated paper (Nijmeijer et al. 2
- aggregates over recordings: {'data_exact': 27, 'time_equal': 27, 'mne_ok': 27, 'optodes_differ_from_first_run': 0, 'pos_dim_3': 27, 'events_from_reader_stim': 27}

## Tree (top level + first subject; tree total 169 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-20
- sub-21
- sub-22
- sub-23
- sub-24
- sub-25
- sub-26
- sub-27
- sub-28
- sub-33
- sub-34
- sub-35
- sub-36
- sub-37
- sub-39
- sub-40
- sub-41
- sub-42
- sub-43
- sub-44

## dataset_description.json
```
{
  "Name": "Prefrontal fNIRS during an attentional blink task in multilingual students (Nijmeijer et al. 2022)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "derivative",
  "License": "CC0-1.0",
  "Authors": [
    "Nijmeijer, Saskia"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.34894/TMF6J8",
    "https://doi.org/10.31234/osf.io/kuv7f"
  ],
  "GeneratedBy": [
    {
      "Name": "Depositor processing (as released)",
      "Description": "Preprocessed/epoched as released by the depositor: this copy converts the released derivative files, not a raw recording. The release holds hemoglobin changes computed by the authors with the NIRS toolbox (modified Beer-Lambert law, partial path length correction 0.1), not the raw NIRScout intensities (release file description: \"raw fNIRS intensity signal was converted to changes in optical density and then to changes in oxygenated hemoglobin (oxy-Hb) and deoxygenated hemoglobin (deoxy-Hb)\")."
    },
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "546deb190c",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.34894/TMF6J8",
      "URL": "https://doi.org/10.34894/TMF6J8"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.31234/osf.io/kuv7f)."
}

```
## participants.tsv
```
participant_id
sub-20
sub-21
sub-22
sub-23
sub-24
sub-25
sub-26
sub-27
sub-28
sub-33
sub-34
sub-35
sub-36
sub-37
sub-39
sub-40
sub-41
sub-42
sub-43
sub-44
sub-45
sub-46
sub-47
sub-48
sub-49
sub-51
sub-53

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  }
}

```
## README
```
# Replication Data for: Attending multiple languages: the relation between individual multilingual language use and attentional control (fNIRS)

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Dataset type: derivative

- Preprocessed/epoched as released by the depositor: this copy converts the released derivative files, not a raw recording. The release holds hemoglobin changes computed by the authors with the NIRS toolbox (modified Beer-Lambert law, partial path length correction 0.1), not the raw NIRScout intensities (release file description: "raw fNIRS intensity signal was converted to changes in optical density and then to changes in oxygenated hemoglobin (oxy-Hb) and deoxygenated hemoglobin (deoxy-Hb)").
- dataset_description.json therefore says DatasetType "derivative", with this statement in GeneratedBy.

## Source

- Repository: dataverse (doi:10.34894/tmf6j8)
- Dataset DOI: https://doi.org/10.34894/TMF6J8
- URL: https://doi.org/10.34894/TMF6J8
- Creators (repository metadata): Nijmeijer, Saskia
- Publication year: 2022
- Licence stated by the source: CC0-1.0
- Associated paper: doi:10.31234/osf.io/kuv7f (Attending multiple languages: the relation between individual multilingual language use and attentional control) [repository metadata (unknown)]

## Contents of this copy

- Recordings converted: 27 of 27 selected (table files in the release); subjects: 27; total duration: 13.741 h.
- fNIRS recording files found by the census, by format: {}. Only the table files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'csv': 2, '': 1}. They stay available from the source repository.
- Not converted: data_share.csv (per-participant questionnaire, language-use and behavioural scores; semicolon-separated; header plus 53 participant rows) and metadata_behavioral_data.csv (its variable descriptions); they stay in the source release. The object description field (the authors' local folder path) and the probe head-mesh are not carried.
- Tasks (BIDS task labels): attentionalblink.
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWHBO': 594, 'NIRSCWHBR': 594}. channels.tsv units are n/a unless the SNIRF file states a dataUnit or the Data provenance section below gives the unit.

## Participants

- participants.tsv lists the 27 converted subjects. Only participant_id is given as a column; see the notes below for what the release states about the participants.
- Per-participant demographic, language-use and behavioural data of the 53 analysed participants (codes AB_<n>; BIDS sub-<n> = AB_<n>) are in data_share.csv of the source release (semicolon-separated; variables explained in metadata_behavioral_data.csv); 26 of the 27 fNIRS subjects have a row there, sub-37 has none. They are not merged into participants.tsv.
- Paper (Nijmeijer et al. 2022, PsyArXiv doi:10.31234/osf.io/kuv7f): "Due to technical issues, fNIRS was only recorded for a subset of the participants (n=27)."; "The remaining 53 participants (33 females, 20 males) were 20.6 (SD = 2.06) year old on average, with an age range of 18 to 29." (paper values; they describe the full behavioural sample).

## Conversion

- NIRS toolbox nirs.core.Data objects (MATLAB .mat, one object per recording, read with mat-io) were written to SNIRF 1.1. Hemoglobin columns became processed channels (SNIRF dataType 99999 with dataTypeLabel HbO/HbR; BIDS types NIRSCWHBO/NIRSCWHBR); values are unchanged. Source/detector indices are the source and detector numbers of the NIRS toolbox probe link table stored in each object (probe.link); positions as stored in the source. Events are the stimulus groups stored in each object (onset, duration, amplitude).
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled by this conversion (the released files are already processed by the depositor, see Dataset type). The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 27 of 27 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: hemoglobin channels as released by the NIRS toolbox (link types hbo / hbr); hemoglobin unit uM written as SNIRF dataUnit (from the documented export convention of the software, not the dataset (NIRS toolbox nirs.modules.BeerLambertLaw (https://github.com/huppertt/nirs-toolbox/blob/master/%2Bnirs/%2Bmodules/BeerLambertLaw.m); release file description of)); values unchanged; optode positions from the NIRS toolbox probe (optodes_registered), unit as stated (mm); probe wavelengths [760.0, 850.0] nm (hemoglobin-only source file) from stated by the associated paper (Nijmeijer et al. 2022, PsyArXiv preprint doi:10.31234/osf.io/kuv7f (Methods, fNIRS data acquisition); the dataset is its replication data).

## Data provenance

Acquisition facts that the recording files do not state, with where each value comes from. Confidence: stated (the release), paper (associated paper), device-spec (manufacturer specification of the named model), software-convention (documented export convention of the software that wrote the files), derived-from-data (a test on the data).

| Fact | Value | Source | Quote | Confidence |
|---|---|---|---|---|
| Wavelengths (nm) | 760.0, 850.0 | Nijmeijer et al. 2022, PsyArXiv preprint doi:10.31234/osf.io/kuv7f (Methods, fNIRS data acquisition); the dataset is its replication data | In total, 16 optodes (8 sources, 8 detectors) with dual-wavelength (760 and 850 nm) were symmetrically placed in a textile cap | paper |
| Hemoglobin unit | uM | NIRS toolbox nirs.modules.BeerLambertLaw (https://github.com/huppertt/nirs-toolbox/blob/master/%2Bnirs/%2Bmodules/BeerLambertLaw.m); release file description... | PPF = 5 / 50; % partial pathlength factor ... % calculates chromophore concentration (uM) ... d_chr(:,:,j) = (d(:,d_idx)*w*iEL') * 1e6; // "Changes in hemoglobin were computed using the modified Beer-Lambert Law, with a partial path length correction of 0.1. To read the data, the NIRS Toolbox (Brain Analyzir) is necessary" | software-convention |
| Sampling frequency (Hz) | 7.8125 | time vector of every nirs.core.Data object in HbDataLagBlink.mat (read with mat-io 1.0.2) | median time step 0.128 s (min 0.128, max 0.128) in all 27 objects -> 7.8125 Hz | derived-from-data |
| Device | NIRx NIRScout (NIRStar software) | Nijmeijer e
```
## sample sub-20/nirs/sub-20_task-attentionalblink_nirs.json
```
{
  "TaskName": "attentionalblink",
  "SamplingFrequency": 7.8125,
  "NIRSChannelCount": 44,
  "NIRSSourceOptodeCount": 8,
  "NIRSDetectorOptodeCount": 8,
  "RecordingDuration": 1621.5,
  "RecordingType": "continuous",
  "FactsProvenance": {
    "wavelengths": {
      "Value": [
        760.0,
        850.0
      ],
      "Confidence": "paper",
      "Source": "Nijmeijer et al. 2022, PsyArXiv preprint doi:10.31234/osf.io/kuv7f (Methods, fNIRS data acquisition); the dataset is its replication data",
      "Quote": "In total, 16 optodes (8 sources, 8 detectors) with dual-wavelength (760 and 850 nm) were symmetrically placed in a textile cap",
      "Note": "hemoglobin-only release: the probe wavelengths are carried for MNE; the data values are not affected"
    },
    "hb_unit": {
      "Value": "uM",
      "Confidence": "software-convention",
      "Source": "NIRS toolbox nirs.modules.BeerLambertLaw (https://github.com/huppertt/nirs-toolbox/blob/master/%2Bnirs/%2Bmodules/BeerLambertLaw.m); release file description of HbDataLagBlink.mat (DataverseNL doi:10.34894/TMF6J8)",
      "Quote": "PPF = 5 / 50;   % partial pathlength factor ... % calculates chromophore concentration (uM) ... d_chr(:,:,j) = (d(:,d_idx)*w*iEL') * 1e6;  ||  \"Changes in hemoglobin were computed using the modified Beer-Lambert Law, with a partial path length correction of 0.1. To read the data, the NIRS Toolbox (Brain Analyzir) is necessary\"",
      "Note": "micromolar changes computed with the toolbox defa
```
## sample sub-20/nirs/sub-20_task-attentionalblink_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 hbo	NIRSCWHBO	S1	D1	n/a	uM	good
S1_D1 hbr	NIRSCWHBR	S1	D1	n/a	uM	good
S1_D3 hbo	NIRSCWHBO	S1	D3	n/a	uM	good
S1_D3 hbr	NIRSCWHBR	S1	D3	n/a	uM	good
S2_D1 hbo	NIRSCWHBO	S2	D1	n/a	uM	good
S2_D1 hbr	NIRSCWHBR	S2	D1	n/a	uM	good
S2_D2 hbo	NIRSCWHBO	S2	D2	n/a	uM	good
S2_D2 hbr	NIRSCWHBR	S2	D2	n/a	uM	good
S2_D4 hbo	NIRSCWHBO	S2	D4	n/a	uM	good
S2_D4 hbr	NIRSCWHBR	S2	D4	n/a	uM	good
S3_D1 hbo	NIRSCWHBO	S3	D1	n/a	uM	good
S3_D1 hbr	NIRSCWHBR	S3	D1	n/a	uM	good
S3_D2 hbo	NIRSCWHBO	S3	D2	n/a	uM	good
S3_D2 hbr	NIRSCWHBR	S3	D2	n/a	uM	good
S3_D3 hbo	NIRSCWHBO	S3	D3	n/a	uM	good
S3_D3 hbr	NIRSCWHBR	S3	D3	n/a	uM	good
S3_D4 hbo	NIRSCWHBO	S3	D4	n/a	uM	good
S3_D4 hbr	NIRSCWHBR	S3	D4	n/a	uM	good
S4_D1 hbo	NIRSCWHBO	S4	D1	n/a	uM	good
S4_D1 hbr	NIRSCWHBR	S4	D1	n/a	uM	good
S4_D3 hbo	NIRSCWHBO	S4	D3	n/a	uM	good
S4_D3 hbr	NIRSCWHBR	S4	D3	n/a	uM	good
S5_D5 hbo	NIRSCWHBO	S5	D5	n/a	uM	good
S5_D5 hbr	NIRSCWHBR	S5	D5	n/a	uM	good
S5_D7 hbo	NIRSCWHBO	S5	D7	n/a	uM	good
S5_D7 hbr	NIRSCWHBR	S5	D7	n/a	uM	good
S6_D5 hbo	NIRSCWHBO	S6	D5	n/a	uM	good
S6_D5 hbr	NIRSCWHBR	S6	D5	n/a	uM	good
S6_D6 hbo	NIRSCWHBO	S6	D6	n/a	uM	good
S6_D6 hbr	NIRSCWHBR	S6	D6	n/a	uM	good
S6_D8 hbo	NIRSCWHBO	S6	D8	n/a	uM	good
S6_D8 hbr	NIRSCWHBR	S6	D8	n/a	uM	good
S7_D5 hbo	NIRSCWHBO	S7	D5	n/a	uM	good
S7_D5 hbr	NIRSCWHBR	S7	D5	n/a	uM	good
S7_D6 hbo	NIRSCWHBO	S7	D6	n/a	uM	good
S7_D6 hbr	NIRSCWHBR	S7	D6	n/a	uM	good
S7_D7 hbo	NIRSCWHBO	S7	D7	n/a	uM	good
S7_D7 hbr	NIRSCWHBR	S7	D7	n/a	uM	goo
```
## sample sub-20/nirs/sub-20_task-attentionalblink_events.tsv
```
onset	duration	trial_type	value
9.872	1.0	Lag8	1.0
14.692	1.0	Lag3unDet	0.5
19.292	1.0	Lag8	1.0
23.412	1.0	Lag01	1.0
27.672	1.0	Lag00	1.0
32.132	1.0	Lag00	1.0
36.192	1.0	Lag01	1.0
40.772	1.0	Lag3Det	0.5
45.112	1.0	Lag00	1.0
49.092	1.0	Lag8	1.0
53.572	1.0	Lag3unDet	0.5
57.932	1.0	Lag01	1.0
63.312	1.0	Lag00	1.0
68.252	1.0	Lag8	1.0
73.252	1.0	Lag01	1.0
77.992	1.0	Lag3unDet	0.5
82.752	1.0	Lag01	1.0
87.512	1.0	Lag00	1.0
92.432	1.0	Lag00	1.0
97.512	1.0	Lag01	1.0
102.532	1.0	Lag8	1.0
107.112	1.0	Lag3Det	0.5
111.752	1.0	Lag3Det	0.5
116.172	1.0	Lag8	1.0
120.412	1.0	Lag3Det	0.5
126.212	1.0	Lag00	1.0
130.172	1.0	Lag01	1.0
134.732	1.0	Lag8	1.0
140.012	1.0	Lag01	1.0
145.012	1.0	Lag3Det	0.5
149.592	1.0	Lag00	1.0
153.612	1.0	Lag8	1.0
158.192	1.0	Lag00	1.0
161.712	1.0	Lag3Det	0.5
165.772	1.0	Lag00	1.0
169.332	1.0	Lag01	1.0
176.592	1.0	Lag3Det	0.5
183.452	1.0	Lag01	1.0
187.432	1.0	Lag8	1.0
191.412	1.0	Lag8	1.0
195.692	1.0	Lag01	1.0
199.632	1.0	Lag00	1.0
203.372	1.0	Lag3unDet	0.5
207.612	1.0	Lag01	1.0
211.472	1.0	Lag8	1.0
215.592	1.0	Lag8	1.0
219.652	1.0	Lag3unDet	0.5
223.692	1.0	Lag00	1.0
227.412	1.0	Lag8	1.0
231.512	1.0	Lag3unDet	0.5
235.552	1.0	Lag3unDet	0.5
240.672	1.0	Lag00	1.0
244.332	1.0	Lag01	1.0
248.492	1.0	Lag00	1.0
252.252	1.0	Lag01	1.0
256.212	1.0	Lag8	1.0
259.972	1.0	Lag8	1.0
264.032	1.0	Lag01	1.0
268.012	1.0	Lag3Det	0.5
272.132	1.0	Lag01	1.0
275.652	1.0	Lag00	1.0
279.652	1.0	Lag3Det	0.5
283.852	1.0	Lag00	1.0
287.832	1.0	Lag8	1.0
292.952	1.0	Lag3unDet	0.5
296.992	1.0	Lag01	1.0
301
```
## sample sub-20/nirs/sub-20_optodes.tsv
```
name	type	x	y	z
S1	source	-25.6449	99.0998	-7.39961
S2	source	-67.8237	58.6356	-17.7064
S3	source	-41.1266	85.591	4.53426
S4	source	-27.989	92.4633	8.6093
S5	source	32.6876	98.7562	-10.49
S6	source	72.6386	58.7671	-25.1234
S7	source	49.0481	85.3364	-0.268494
S8	source	37.3135	92.0821	4.18193
D1	detector	-51.3524	83.8522	-12.9413
D2	detector	-60.4691	59.7617	12.1481
D3	detector	-30.3642	87.2844	21.5182
D4	detector	-64.9038	59.2034	-2.58752
D5	detector	57.0191	83.5528	-18.6416
D6	detector	68.7122	59.8767	5.15394
D7	detector	40.4114	87.074	17.6448
D8	detector	71.4798	59.3279	-9.87641

```
## sample sub-20/nirs/sub-20_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "mm",
  "NIRSCoordinateSystemDescription": "Optode positions as stored in the source file probe (3-D). The source file does not state the coordinate frame, so it is reported as Other; positions were not transformed or replaced by a template."
}

```

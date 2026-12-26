# Review packet: dataverse_10_34894_tmf6j8

- cid: doi:10.34894/tmf6j8 | family: NIRS-toolbox nirs.core.Data (.mat) | census format: NIRS-toolbox nirs.core.Data (.mat) | device: unknown | licence: CC0-1.0 | census hours  | census participants 
- BIDS tree: <PATH_TO_DATA>
- converter snapshot: <PATH_TO_DATA> (commit 546deb190c)
- dataset config: <PATH_TO_DATA>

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

## Release documentation

The gate results above describe the initial conversion. See the root README.md for the current scope, equipment, consent statement and source citation. The current sidecars and tables accompany each recording.

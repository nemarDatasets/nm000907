# MNE-BIDS-Pipeline-style settings for dataverse_10_34894_tmf6j8 (Created with the project data; edit for your analysis).
# Run: python code/processing/fnirs_pipeline.py --config code/processing/config.py

bids_root = '../..'                 # this deposit's root, relative to this file
deriv_root = None                   # default: <bids_root>/derivatives/fnirs-pipeline
subjects = 'all'
sessions = 'all'
task = 'attentionalblink'
runs = 'all'
conditions = ['Lag8', 'Lag01', 'Lag00', 'Lag3Det', 'Lag3unDet']   # trial_type values in events.tsv
task_is_rest = False
epochs_tmin = -5.0
epochs_tmax = 15.0
baseline = (None, 0)
l_freq = 0.01
h_freq = 0.5
sci_threshold = 0.5                 # scalp-coupling index; only applied to raw intensity / OD data
tddr = True
ppf = 6.0
short_channel_regression = True   # needs mne-nirs; short channels found by code/qc
reject = None
hb_already = True                 # True: the files hold HbO/HbR already (OD / Beer-Lambert steps skipped)
n_jobs = 1

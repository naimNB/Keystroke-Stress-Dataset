# Keystroke Stress Dataset

Research materials accompanying **Investigating Wearable-Free Stress Estimation Using Keystroke Dynamics: An Exploratory Feasibility Study**.

The study examined whether keyboard-derived measurements can estimate smartwatch-derived reference stress scores without wearable measurements at inference. It includes 102 typing sessions from 19 participants. The scores are consumer-device reference measurements, not clinical diagnoses.

## Available materials

- [Dataset summary](dataset_summary.csv): aggregate counts, not individual session records.
- [Core feature dictionary](data_dictionary.md): descriptions of the 24 typing predictors and the grouping and outcome fields.
- [Results](results/experiments/archived/): four archived benchmark tables, containing 225 configurations in total.
- [Verification script](verify_archived_results.py): checks selected reported results without training or access to participant records.

Run `python verify_archived_results.py` with Python 3 from this directory. No additional packages are required.

## Data access and privacy

The original session-level dataset remains in restricted storage. A reduced 26-field candidate has been prepared, excluding key-sequence summaries, free text, exact timestamps and individual watch readings. Participant codes are pseudonyms, not a guarantee of anonymity. Individual-level behavioral features and stress scores are not included in this public repository pending disclosure-risk review and confirmation of release terms.

The public summary and benchmark outputs support inspection of reported results, but do not enable independent retraining. No claim of complete experimental reproducibility is made. The wider feature analysis and smartwatch disagreement analysis require additional restricted fields.

## Research limitations

Small, unequal participant session counts, imperfect smartwatch reference measurements, and exploratory model selection limit interpretation. The reported typing-only performance was limited. These materials are not intended for diagnosis or monitoring individuals.

## Citation

Associated manuscript (not yet published): *Investigating Wearable-Free Stress Estimation Using Keystroke Dynamics: An Exploratory Feasibility Study*. No journal acceptance or DOI is claimed. Data and code redistribution terms have not been finalized.

# Core analysis data dictionary

Column names follow the archived experiment scripts. These are operational feature descriptions, not a certification of the original collector's formulas or units. Consult the collector source before interpreting values. Retain the original label and row order for historical reproduction; do not reconstruct or silently replace labels.

| Field(s) | Meaning / analysis role |
|---|---|
| user_id | Participant grouping identifier; never a core predictor |
| avg_stress | Stored smartwatch-derived reference score; regression outcome and source of exploratory classification labels |
| WPM, WPM_char_only, active_WPM | Typing speed indicators |
| mean_iki, median_iki, min_iki, cv | Inter-key interval summaries and variability indicator |
| iki_p10, iki_p25, iki_p75, iki_p90 | Inter-key interval percentiles |
| mean_dwell, dwell_median, dwell_std, hold_time_variability | Key hold duration summaries and variability |
| mean_flight_time, flight_median, flight_std | Inter-key flight timing summaries |
| error_rate, backspace_ratio | Recorded editing/error proxies; not validated ground-truth errors |
| pause_ratio, bursts_per_minute | Pause and typing burst measures |
| typing_efficiency, active_to_overall_wpm_ratio | Derived typing efficiency and speed ratio indicators |

These 24 core predictors are explicitly listed in the four archived scripts. The wide regression feature set is selected dynamically and must be audited separately; a reduced dataset does not reproduce the historical wide-feature analysis. Binary threshold 50 and other exploratory bands are not clinical diagnoses. No exact timestamps, text or sequences are needed by the core models, but behavioral measurements and stress scores can remain sensitive.

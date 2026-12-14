# Independent check of matched days

Mine: `output/matched_days_offset7_window1_2016-2025.csv`  
Theirs: `data/matched_days.csv`

- Meetings in my file: 79; in their file: 79; in both: 79
- Columns compared: before_date, after_date, window_days, before_move_pct, decision_move_pct, after_move_pct, included, exclusion_reason, comparison_avg_pct, gap_pp
- Columns in only one file (not compared): after_prev_price, after_price, before_prev_price, before_price, decision_prev_price, decision_price

**Result: files agree.**

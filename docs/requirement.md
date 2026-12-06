# Requirement Tracebility Table

Test files are in `tests/`.

| ID | Requirement | Verified by |
|---|---|---|
| FR1 | Calculate taxi, trip, contingency, alternate and final reserve fuel | `test_planning`: `test_fuel_plan_matches_hand_calculation`, `test_contingency_floor_applies_on_short_sector`, `test_longer_flights_always_need_more_fuel` |
| FR2 | Account for wind and the cost of carrying extra fuel | `test_performance`: `test_wind_changes_air_distance`; `test_planning`: `test_extra_fuel_costs_fuel_to_carry` |
| FR3 | Calculate range protected by reserves | `test_performance`: `test_range_reverses_fuel_burn`; `test_planning`: `test_range_closes_at_exactly_required_fuel` |
| FR4 | Assess dispatch against fuel and weight limits | `test_planning`: `test_dispatch_go`, `test_dispatch_marginal`, `test_dispatch_no_go_below_required`, `test_dispatch_limits`; `test_simulation`: `test_dispatch_scenarios_are_caught` |
| FR5 | Classify in-flight fuel status against defined criteria | `test_monitoring`: `test_classification_boundaries`, `test_less_fuel_is_never_less_severe`, `test_perfect_flight_stays_normal_with_steady_estimate`; `test_climb`: `test_climb_is_shared_across_short_segments` |
| FR6 | Detect burn above the model | `test_monitoring`: `test_leak_raises_discrepancy_and_escalates`, `test_small_excess_within_noise_is_ignored`, `test_better_than_model_burn_earns_no_credit`; `test_simulation`: `test_leaks_are_detected`, `test_nominal_flights_dispatch_and_rarely_alarm` |
| FR7 | Reject bad data and fail safe | `test_monitoring`: `test_bad_reading_is_rejected`, `test_empty_tank_reading_is_accepted`, `test_spike_hidden_by_segment_burn_is_rejected`, `test_repeated_bad_data_raises_status_to_caution`, `test_bad_data_never_lowers_status`; `test_simulation`: `test_high_gauge_fault_is_rejected`, `test_low_gauge_fault_raises_an_alarm_known_limit` |
| FR8 | Generate reproducible simulated data | `test_system`: `test_generated_files_are_identical_for_the_same_seed`; `test_simulation`: `test_same_seed_gives_identical_data`, `test_all_scenarios_are_generated`; `verify.py` data check |
| FR9 | Keep criteria configurable without code changes | `test_config`: `test_criteria_can_change_without_code`, `test_unsafe_criteria_are_rejected`; `test_system`: `test_changing_criteria_file_changes_result_without_code_change` |
| FR10 | Exchange data through documented files | `test_system`: `test_command_line_end_to_end`, `test_bad_flight_file_is_rejected`, `test_bad_telemetry_is_rejected` |
| NFR1 | Fail cleanly on invalid input | `test_system`: `test_command_line_reports_bad_input_with_exit_code_2`, `test_unknown_flight_and_aircraft_are_errors`; `test_models`: `test_invalid_flights_are_rejected` |
| NFR2 | Run with no runtime dependencies and no network use | `pyproject.toml`, `bandit` |
| NFR3 | Assess a flight in under 1 ms | `scripts/benchmark.py`, `docs/evidence/benchmark.json` |
| NFR4 | Run on Python 3.13 and later, on Windows and Linux | GitHub Actions matrix: Python 3.13 and 3.14 on both systems |
| NFR5 | State that it is not for operational use | `test_system`: `test_command_line_end_to_end` |
| NFR6 | The scenario label must not influence the result | `test_simulation`: `test_scenario_label_does_not_affect_the_result` |
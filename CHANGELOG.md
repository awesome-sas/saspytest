# Changelog

User-visible changes to `saspytest` are recorded here and in GitHub Releases.

## 2.0.1 - 2026-12-30
- Declare Python 3.14 and 3.15 support in package metadata and CI.

## 2.0.0 - 2026-12-30
- Breaking change: remove the pandas dependency and the `get_dataset_as_df()` API.
- Add optional keyword-only `criterion` to `assert_datasets_equal` for absolute
  numeric tolerance while preserving default comparison behavior.
- Include PROC COMPARE mismatch diagnostics in dataset comparison failures,
  including failures with custom messages.

## 1.0.0 - 2026-09-07
- initial release
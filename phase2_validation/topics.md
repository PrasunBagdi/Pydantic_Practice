# Phase 2: Validation

Topics covered:

- Field validators (`@field_validator`)
  - `mode="before"` vs `mode="after"`
  - Returning transformed values vs raising `ValueError`
  - One validator on several fields, and `"*"` for all fields
- Model validators (`@model_validator`)
  - `mode="before"`: intercepting raw input
  - `mode="after"`: cross-field rules and conditional requirements

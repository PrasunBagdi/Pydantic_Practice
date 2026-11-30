# Phase 1: Foundations

Topics covered:

- `BaseModel` and type hints
  - Basic types: `str`, `int`, `float`, `bool`
  - `X | None` (modern union syntax), required vs optional vs nullable
  - Fields with defaults vs required fields
  - Nested models, lists and dicts of models
- `Field()`
  - `default` and `default_factory`
  - Constraints: `gt`, `ge`, `lt`, `le`, `min_length`, `max_length`, `pattern`
  - `alias`
  - `title` and `description`
- Special types
  - `EmailStr`, `HttpUrl`
  - `UUID`, `datetime`, `date`, `Decimal`
  - `Literal` for restricted values
  - `Annotated[X, Field(...)]` for reusable constrained types
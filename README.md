# Pydantic v2 Practice

Exercises from a six-phase Pydantic v2 roadmap, worked through to prepare for building FastAPI backends.

The exercises come from a structured curriculum written with AI assistance. The solutions are my own.

---

## Scope

| Phase | Topics | Folder |
| --- | --- | --- |
| 1 | `BaseModel`, `Field()`, special types, `Annotated` | `phase1_foundations/` |
| 2 | Field and model validators, strict vs lax mode | `phase2_validation/` |
| 3 | `model_validate`, `model_dump` options, serializers | `phase3_serialization/` |
| 4 | `ConfigDict`: `extra`, `frozen`, aliases, `from_attributes` | `phase4_config/` |
| 5 | Discriminated unions, generics, `RootModel`, recursive models | `phase5_advanced_types/` |
| 6 | `pydantic-settings`: env vars, `.env`, nested settings | `phase6_settings/` |

---

## Related Projects that built on top of this practice

- Orders API: [link to be added]
- Webhook Receiver: [link to be added]
- App Config & ORM Read Schemas: [link to be added]

---

## Layout

```
phaseN_name/
└── test_qNN_topic.py
```

Each question file holds:

- Doc String describing the question
- Solution
- Tests

---

## Running

Requires Python 3.[x]

- Setup

```bash
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

- Testing

```bash
# everything
pytest -v

# one phase
pytest phase1_foundations/ -v

# one question
pytest phase1_foundations/test_q01_required_vs_default.py -v
```

Phase 1 needs `pydantic[email]` and Phase 6 needs `pydantic-settings`; both are in `requirements.txt`.
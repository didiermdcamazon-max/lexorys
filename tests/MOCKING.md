# LEXORYS — Mocking avancé

## Techniques utilisées

| Technique | Usage |
|-----------|-------|
| `@patch.dict(os.environ)` | Simulation des secrets PISTE |
| `patch.object` | Isolation du routeur |
| `MagicMock` | Comportements complexes |
| Vérification d’isolation | Aucun secret ne fuit dans les payloads |

## Lancer

```bash
python -m unittest tests/test_mocking.py -v
```

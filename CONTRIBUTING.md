# Cum contribui la proiect-final

Mulțumesc că vrei să ajuți! Urmează pașii de mai jos.

## Raportarea unei probleme
1. Verifică în fila **Issues** dacă problema nu este deja raportată.
2. Deschide un Issue nou cu titlu clar, pașii de reproducere, rezultatul așteptat și cel obținut.
3. Adaugă eticheta potrivită (`bug`, `enhancement`, `documentation`).

## Propunerea unei modificări
1. Creează o ramură din `main`: `git checkout -b nume-scurt-al-modificarii`.
2. Fă commit-uri mici, cu mesaje clare la imperativ („Adaugă…”, „Corectează…”).
3. Rulează testele local: `pip install -r requirements.txt` apoi `pytest`.
4. Deschide un Pull Request către `main` și descrie ce ai schimbat și de ce.
5. Pentru modificări de interfață atașează capturi „înainte / după”.

## Reguli de cod
- Python 3.10+, stil PEP 8.
- Orice funcție nouă are cel puțin un test în `tests/`.
- PR-ul se îmbină doar dacă verificarea **Python tests** (GitHub Actions) este verde.

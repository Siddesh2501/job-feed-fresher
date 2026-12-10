# What broke, what changed, what was thrown away

- `min_years` read the last number in "0-2 yrs", so freshers were judged as 2 years.
- `normalize_city` looked up aliases case-sensitively, so "Bangalore"/"PUNE" slipped through.
- `dedupe` compared company/title/city case-sensitively, so the same post appeared twice.
- Fixed `min_years` to take the lowest number and made city aliases case-insensitive.
- Made dedupe case-insensitive and alias-aware; tracking params no longer matter.
- Added `search(jobs, city, role_contains, fresher_only)` sorted newest first.
- Added `app.py`, a stdlib HTTP server exposing `GET /jobs?city=Pune&q=analyst`.
- Added a mobile-first `index.html` with city filter and search over `data/jobs.json`.
- Threw away nothing; kept the original function names and file layout.

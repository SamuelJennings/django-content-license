# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Each change is recorded as a file in
`changelog.d/`, and a release collects those files into a section for its version.

## [Unreleased]

<!-- scriv-insert-here -->

## [v0.4.1] - 2026-12-28

### Changed

- The changelog is now `CHANGELOG.md` (it was `HISTORY.md`). Each change is recorded as a
  file in `changelog.d/`, and a release collects those files into the new version's section.

- mvp-shared 0.8.0 is used for development tooling.

### Fixed

- `get_<field>_display()` renders the attribution again. The bundled
  `licensing/snippet.html` had its template tags broken across lines, so it failed to compile
  and the method returned an empty string for every object.

## [v0.4.0] - 2026-12-14

### Internal / tooling

- Development uses mvp-shared 0.7.0.

## [v0.3.2] - 2026-11-27

### Fixed

- Migration `0002` copies URLs in the database being migrated. It used to read and write the
  default database, so `migrate --database=<alias>` failed once the default one was migrated.

## [v0.3.1] - 2026-10-26

### Changed (BREAKING)

- **Support matrix narrowed to actively-supported releases**: Python **≥3.11** (was ≥3.10)
  and Django **5.2 LTS, 6.0 and 6.1** (dropped 3.2/4.1/4.2/5.0). Consumers on older
  Python/Django should pin an earlier release.

### Fixed

- Upgrading a database with more than one licence to 0.3.0 no longer fails on the unique
  `canonical_url` index. Migration `0002` now copies each licence's `URL` into
  `canonical_url` before the constraint is added, so no licence loses its URL. The migration
  can also be reversed on a populated table, copying `canonical_url` back into `URL`.

### Internal / tooling

- The package is built with hatchling instead of poetry-core, and developed with uv instead
  of Poetry. The wheel contains the same files as before. The source distribution does too,
  plus the repository's `.gitignore`, which hatchling includes.
- Django 6.1 is supported, and tested on every change alongside 5.2 and 6.0.
- CI calls `django-mvp/shared` v0.6.0.
- CI now delegates to the shared `django-mvp/shared` reusable workflows (`tests.yml`, `build.yml`).
- Dev toolchain consolidated into the `fairdm-dev-tools` bundle (pytest, ruff, black, mypy, deptry).
- Modernised pre-commit config; test runner is now pytest (pytest-django).
- Fixed a broken `django_db_setup` override in `tests/conftest.py` that prevented the suite
  from running under pytest.
- Corrected the PyPI license classifier (MIT, was mislabelled BSD).

## [v0.1.0] - 2023-01-22

- First release on PyPI.

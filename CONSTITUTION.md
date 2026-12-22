# django-content-license Constitution

<!-- Changes go through a human-reviewed pull request of their own, never mid-feature. Read
     when planning a change and when reviewing one. -->

## Core articles

### Article I — Testing
Every change follows [`docs/contributing/standards/testing.md`](docs/contributing/standards/testing.md): what gets a test
and what does not, the test-first cycle, test structure and fixtures, and the coverage floors.

### Article II — Simplicity
Start with the simplest design that satisfies the spec. New dependencies, new abstractions,
and new infrastructure each require a stated justification in plan.md Complexity Tracking.
YAGNI over speculation. This package is deliberately small (one model, one field, a handful
of utils) — keep it that way.

### Article III — Anti-Abstraction
No wrapper layers, base classes, or "future-proofing" indirection without a present, concrete
second use. Prefer duplication over the wrong abstraction. A second use also counts as
present when it is in another approved specification built in the same batch, such as several
features specified together from one prototype.

### Article IV — Integration-First
Contracts and integration points are designed and tested before internals are polished.
Acceptance scenarios exercise the package the way users touch it: `INSTALLED_APPS` config,
declaring a `LicenseField` on a host model, and rendering attribution via
`obj.get_<field>_display()`.

### Article V — Security & data-safety
Values interpolated into rendered output are escaped through Django's template layer, never
hand-built string interpolation of model or user data. Secrets live in runtime config, never
in code, fixtures, or version control. Authentication, authorisation, cryptography and
permission changes never take a shortened review path.

### Article VI — Documentation
Public API changes ship their docs in the same PR: README updated and the change recorded in `changelog.d/`. Docstrings,
component annotations and code comments follow
[`docs/contributing/standards/code-documentation.md`](docs/contributing/standards/code-documentation.md). If the repo ships
built docs, they must build clean. The README carries a one-line description kept identical to
the package metadata summary, a Scope & philosophy section, install + quick start, and absolute
URLs so it renders on the package index.

### Article VII — Dependency discipline
A new runtime dependency requires a stated justification (Simplicity applied to the dependency
tree; prefer the shared `mvp-shared` toolchain bundle over ad-hoc dev deps). `deptry` must
pass: no unused, missing, or transitively-relied-upon dependencies.

### Article VIII — Internationalization
User-facing strings are translatable. In Python (models, forms, views, admin, template tags,
validators) they are wrapped with `gettext_lazy` (imported as `_`); templates load
`{% load i18n %}` and wrap strings with `{% trans %}` / `{% blocktrans %}`. Model `verbose_name`
/ `verbose_name_plural` and form `label` / `help_text` / `error_messages` use `gettext_lazy`; pure
acronyms are exempt. A package ships a base English (`en`) catalog and a `locale/` directory so
host projects can compile or extend translations. CI runs `makemessages` clean over the source as
the i18n gate; correct wrapper usage is otherwise enforced by review, and a hard-coded user-visible
string in a PR is a blocking comment. A package with no user-facing strings satisfies this
trivially. This article covers the package only (`licensing/`). The `example/` app is never
translated: it carries no translation markup, `makemessages` runs from inside the package
directory so it never reads `example/`, and translation markup in `example/` is a blocking
comment in review. Any `LocaleMiddleware` and `set_language` wiring in `example/` stays, so the
package's own translations can be seen working.

### Article IX — Data-model conventions (Django)
Every model field is a deliberate indexing decision. Because consumers of a published package cannot
add their own indexes, any field with a plausible lookup / filter / ordering path is indexed at its
definition (`db_index`, `unique`, an FK's automatic index, or a composite `Meta.constraints` /
`Meta.indexes`); a field with no query path stays unindexed to avoid write cost. The choice —
indexed or not, and why — is recorded (plan `data-model.md` or `decisions.md`). `verbose_name` and
`help_text` are mandatory on every model field (Article VIII). **Migrations are consolidated per
PR:** the migrations a feature branch introduces are squashed into as few files as possible before
the PR is submitted (branch-local and unapplied, so safe at any release stage); data migrations
(`RunPython`/`RunSQL`) are exempt from auto-regeneration — keep them via `squashmigrations` or
standalone.

### Article X — Cohesion (Python)
Related behaviour is grouped in a class, not scattered across module-level functions.

**The test:** two or more module-level functions that share a *subject* belong on a class. They
share a subject when they operate on the same data, take the same first argument, are only
meaningful in sequence, or are named around the same noun (`build_x`, `validate_x`, `render_x`).

**Why this is a standard and not a taste.** In a published package, a class is the extension
point. A consumer who needs different behaviour subclasses it and overrides one method. A module
of functions can only be monkey-patched, which is not a supported interface and breaks on any
internal change. Grouping also gives the behaviour a name, a place for shared configuration, and
one import instead of six.

**Shape:** shared state or configuration → a regular class holding it. Grouping for namespacing
with no shared state → still a class, with `@classmethod`/`@staticmethod`, or a small frozen
dataclass carrying the config. Expose a module-level convenience function only as a thin wrapper
over the class, never as the implementation.

**Django first.** Where the framework already owns the grouping, use it rather than inventing a
class: a `QuerySet`/`Manager` method instead of a function taking a queryset, a model method or
property instead of a function taking an instance, a `Form`/`Serializer` method instead of a free
validation function, a `TemplateView` method instead of a helper called by a view.

**Django standards.** Where code lives in a Django codebase, and when a new abstraction is worth
adding, is set out in [`docs/contributing/standards/django.md`](docs/contributing/standards/django.md).

**Exceptions — narrow, and stated rather than assumed.** A genuinely standalone pure function with
no siblings. Framework-dictated module shapes: `conftest.py` fixtures, migrations, `urls.py`,
`apps.py`, decorator-registered template tags and filters, signal receivers, management-command
entry points. Factory functions that return the class. A module of independent utilities that
genuinely share no subject.

**This does not license abstraction.** Article III still holds: one class grouping today's
behaviour is the goal, not a base class, a registry, or a hierarchy built for a second
implementation that does not exist. Grouping related functions is organisation; adding a layer
between the caller and the work is not.

## Project articles

### Article XI — Public API stability
The public API is the `License` model, `LicenseField`, the injected `get_<field>_display()`
contract, the `licensing/snippet.html` template, and the documented helpers in
`licensing.utils`. Breaking changes to any of these require a deprecation path (warn one
minor release before removal) and a `changelog.d/` entry. Semver applies (currently 0.x: minor =
may break with notice).

### Article XII — Compatibility matrix
Supported Python/Django versions are whatever the CI matrix declares — the matrix is
authoritative. Policy: track only actively-supported Django releases. Current
matrix: **Django 5.2 LTS + 6.0 + 6.1**, Python **3.11–3.13** (package floor `>=3.11`; CI test
matrix Python 3.12–3.13 per the shared workflow default). New code must pass the full matrix;
dropping a version is a constitution-level change recorded in `changelog.d/`.

### Article XIII — Attribution & data-safety contract
Rendered attribution MUST escape all interpolated values (host title, creators, license
name/URL) — attribution HTML is only ever returned through Django's template layer +
`mark_safe`, never hand-built string interpolation of model data (the concrete instantiation
of Article V for this package). Licenses are retired by
deprecation, never deletion (ADR-0003); migrations follow deprecate-then-remove and keep the
bundled `creativecommons.json.gz` fixture loadable.

## Quality bar

- Test coverage meets the floors in `docs/contributing/standards/testing.md`; `codecov.yml` is the
  reference.
- Every public API change updates the README and records a `changelog.d/` entry in the same PR.
- Lint, type-check (`mypy licensing/`) and `deptry` pass. All three run as local pre-commit hooks
  and in CI.

**Package-specific** (this repo is a published package):
- The package builds and its metadata is valid.
- The README renders on the package index — absolute URLs only.
- The public API honors the deprecation policy (Article XI).

## Non-negotiables

- Tests, build and lint pass before a change merges. Nobody overrides a red check.
- The default branch requires one approval, and the author of a change never approves it.

<!-- Semantic versioning: MAJOR for a removed or redefined article, MINOR for a new article or
     materially expanded guidance, PATCH for wording. -->

---

**Version**: 2.1.1 | **Ratified**: 2026-07-15 | **Last Amended**: 2026-11-11

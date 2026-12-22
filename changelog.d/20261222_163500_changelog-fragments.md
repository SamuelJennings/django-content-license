### Changed

- The changelog is now `CHANGELOG.md` (it was `HISTORY.md`). Each change is recorded as a
  file in `changelog.d/`, and a release collects those files into the new version's section.

### Fixed

- `get_<field>_display()` renders the attribution again. The bundled
  `licensing/snippet.html` had its template tags broken across lines, so it failed to compile
  and the method returned an empty string for every object.

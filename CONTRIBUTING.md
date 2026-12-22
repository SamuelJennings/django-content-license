# Contributing

Contributions are welcome, and they are greatly appreciated! Every
little bit helps, and credit will always be given.

You can contribute in many ways:

## Types of Contributions

### Report Bugs

Report bugs at https://github.com/SamuelJennings/django-content-license/issues.

If you are reporting a bug, please include:

* Your operating system name and version.
* Any details about your local setup that might be helpful in troubleshooting.
* Detailed steps to reproduce the bug.

### Fix Bugs

Look through the GitHub issues for bugs. Anything tagged with "bug"
is open to whoever wants to implement it.

### Implement Features

Look through the GitHub issues for features. Anything tagged with "feature"
is open to whoever wants to implement it.

### Write Documentation

Django Content License could always use more documentation, whether as part of the
official Django Content License docs, in docstrings, or even on the web in blog posts,
articles, and such.

### Submit Feedback

The best way to send feedback is to file an issue at https://github.com/SamuelJennings/django-content-license/issues.

If you are proposing a feature:

* Explain in detail how it would work.
* Keep the scope as narrow as possible, to make it easier to implement.
* Remember that this is a volunteer-driven project, and that contributions
  are welcome :)

## Get Started!

>[!Note]
> This package uses uv for dependency management. If you are unfamiliar with uv, please see the [uv documentation](https://docs.astral.sh/uv/) and install it before continuing.

Ready to contribute? Here's how to set up `django-content-license` for local development.

1. Fork the `django-content-license` repo on GitHub.
2. Clone your fork locally::

    $ git clone git@github.com:your_name_here/django-content-license.git

3. Install the dev environment with uv:

    $ uv sync

4. Create a branch for local development::

    $ git checkout -b name-of-your-bugfix-or-feature

   Now you can make your changes locally.

5. Write tests for any code changes where applicable, following
   [the testing standards](docs/contributing/standards/testing.md). Docstrings and comments follow
   [the code documentation standards](docs/contributing/standards/code-documentation.md). Where code
   lives is set out in [the Django standards](docs/contributing/standards/django.md).

> [!Note]
> This package provides some helpful utility scripts via the `invoke` package that help with code quality and testing. Invoke is installed with the dev dependencies, so you should be able to run the following commands from the root of the project with `uv run`. To see what commands are available to you, run:

    $ uv run invoke --list

6. When you're done making changes, check that your changes pass all code quality checks.

    $ uv run pre-commit run --all-files

7. Now make sure all tests are passing

    $ uv run invoke test

8. Commit your changes and push your branch to GitHub::

    $ git add .
    $ git commit -m "Your detailed description of your changes."
    $ git push origin name-of-your-bugfix-or-feature

9.  Submit a pull request through the GitHub website.

## Pull Request Guidelines

Before you submit a pull request, check that it meets these guidelines:

1. Pull requests that modify functionality should include tests and udpated documentation.
2. Make sure that all tests pass for all supported Python versions.
3. Record the change as a file in `changelog.d/`, and never edit `CHANGELOG.md` (see below).

## Recording a change

Each change adds one Markdown file to `changelog.d/`, so two pull requests never edit the same
file. Run `uv run scriv create`, or add the file by hand as
`changelog.d/<yyyymmdd>_<hhmmss>_<short-name>.md`. It holds one `### Added`, `### Changed`,
`### Deprecated`, `### Removed`, `### Fixed` or `### Security` heading and a bullet that says what
changed for the people who use the package. The release collects the files into a new version
section of `CHANGELOG.md` and deletes them.

# CI Images for Python

This is an official Docker image containing various stable and in-development
Python releases.  It is based on [Ubuntu 24.04 LTS](http://releases.ubuntu.com/24.04/).

The `active` (a.k.a. `main`) image contains all of the currently maintained
versions of Python. None of the [EOL'd](https://endoflife.date/python)
versions are built or are available for testing purposes. Note that we
recommend against using `main` as it may soon be
[deprecated](https://gitlab.com/python-devs/ci-images/-/issues/20).  These are
the current versions that are available:

<!---
It would be great if we could create this list dynamically, since it's the we already auto-detect the active
versions from the git tags.  For now, when new versions come out, I just edit this list manually, using the
GitLab web UI.
--->

* Python 3.15.0a0 (pre-alpha from [git head](https://github.com/python/cpython/tree/main))
* [Python 3.14.0](https://www.python.org/downloads/release/python-314/)
* [Python 3.13.8](https://www.python.org/downloads/release/python-3138/)
* [Python 3.12.12](https://www.python.org/downloads/release/python-31212/)
* [Python 3.11.14](https://www.python.org/downloads/release/python-31114/)
* [Python 3.10.19](https://www.python.org/downloads/release/python-31019/)
* [Python 3.9.24](https://www.python.org/downloads/release/python-3924)

# Python executables

Each supported Python version can be invoked directly using the `pythonX.Y` executable, all of which live in
parallel in `/usr/local/bin` (generally on `$PATH`).  For example:

```
$ python3.14 -V
```

For Python 3.13 and beyond, both the standard build and the [free-threading (a.k.a. "No
GIL")](https://py-free-threading.github.io/) binaries are available.  The free-threading binary has a `t` at
the end, e.g.

```
$ python3.14t -V
```

# Other tools

A number of additional Ubuntu packages are installed by default, as well as the latest version of
[uv](https://docs.astral.sh/uv/).  See the
[Dockerfile](https://gitlab.com/python-devs/ci-images/-/blob/main/Dockerfile) for details.

# Using the image

We are publishing this Docker image on
[GitLab](https://gitlab.com/python-devs/ci-images/container_registry).

For example:

```
$ docker run registry.gitlab.com/python-devs/ci-images:active python3.11 -c "import sys; print(sys.version)"
```

You can pull the container with this command:

```
$ docker pull registry.gitlab.com/python-devs/ci-images:active
```

If you want to use this image in your own CI pipelines (e.g. a
[.gitlab-ci.yml](https://gitlab.com/help/ci/yaml/README.md) file for a GitLab
shared runner), use this URL to refer to the image:

```
registry.gitlab.com/python-devs/ci-images:active
```

Here's [an example](https://gitlab.com/warsaw/gitlab-ci/-/blob/main/common-gitlab-ci.yml#L45).

# Contributing

Feel free to help us by submitting
[merge requests](https://gitlab.com/python-devs/ci-images/merge_requests) or
[issues](https://gitlab.com/python-devs/ci-images/issues).

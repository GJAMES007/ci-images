FROM ubuntu:24.04
LABEL python.ci-image.authors="Barry Warsaw <barry@python.org>"

ARG SERIES
ENV SERIES=${SERIES}

ENV PATH="/usr/local/bin:$PATH"

# Enable source repositories so we can use `apt build-dep` to get all required
# build dependencies.
RUN sed -i 's/^Types: deb$/Types: deb deb-src/' /etc/apt/sources.list.d/ubuntu.sources

ADD get-pythons.sh /usr/local/bin/get-pythons.sh
ADD get_versions.py /usr/local/bin/get_versions.py
ADD test_pythons.py /usr/local/bin/test_pythons.py

# Set Debian front-end to non-interactive so that apt doesn't ask for
# prompts later.
ENV  DEBIAN_FRONTEND=noninteractive

RUN useradd runner --create-home && \
    # Create and change permissions for builds directory.
    mkdir /builds && \
    chown runner /builds && \
    export LC_ALL=C.UTF-8 && export LANG=C.UTF-8

# Use a new layer here so that these static changes are cached from above
# layer.  Update Ubuntu and install the build-deps.
RUN apt-get -qq -o=Dpkg::Use-Pty=0 update && \
    apt-get -qq -o=Dpkg::Use-Pty=0 -y dist-upgrade && \
    # Use python3.12 build-deps for Ubuntu 24.04
    apt-get -qq -o=Dpkg::Use-Pty=0 build-dep -y python3.12 && \
    apt-get -qq -o=Dpkg::Use-Pty=0 install -y python3-pip python3-venv pipx && \
    apt-get -qq -o=Dpkg::Use-Pty=0 install -y wget unzip git jq curl && \
    # Remove apt's lists to make the image smaller.
    rm -rf /var/lib/apt/lists/*

# Install uv into /usr/local for convenience: https://docs.astral.sh/uv/
WORKDIR /tmp
RUN curl -LsSf https://astral.sh/uv/install.sh | env UV_INSTALL_DIR="/usr/local/bin" sh

# Get and install all versions of Python.
RUN /usr/local/bin/get_versions.py && /usr/local/bin/get-pythons.sh > /dev/null
RUN mv versions.txt /usr/local/bin/versions.txt

# Switch to runner user and set the workdir.
USER runner
WORKDIR /home/runner

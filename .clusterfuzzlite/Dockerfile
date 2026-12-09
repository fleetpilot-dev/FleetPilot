# SPDX-FileCopyrightText: Copyright the FleetPilot contributors
# SPDX-License-Identifier: GPL-3.0-or-later
# ClusterFuzzLite build image for FleetPilot's Atheris fuzzers (fuzz/).
FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:febf673cdf02b4bce82d4fcc62e3fefcb3a8699e120f89ed65337a7c47782daa
COPY . $SRC/fleetpilot
WORKDIR $SRC/fleetpilot
COPY .clusterfuzzlite/build.sh $SRC/

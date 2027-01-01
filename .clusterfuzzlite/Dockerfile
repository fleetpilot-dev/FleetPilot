# SPDX-FileCopyrightText: Copyright the FleetPilot contributors
# SPDX-License-Identifier: GPL-3.0-or-later
# ClusterFuzzLite build image for FleetPilot's Atheris fuzzers (fuzz/).
FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:305dcef4d002898941a92580ab0014cacecf6a6ea368abc9a9707cbf979e1c9d
COPY . $SRC/fleetpilot
WORKDIR $SRC/fleetpilot
COPY .clusterfuzzlite/build.sh $SRC/

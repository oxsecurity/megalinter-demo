#!/usr/bin/env bash
set -euo pipefail

IMAGE_TAG=$1
docker build -t "weather:${IMAGE_TAG}" .

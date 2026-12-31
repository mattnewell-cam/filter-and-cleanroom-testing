#!/bin/sh
# Downloads the NOAA ISD-lite hourly files listed in data/stations.tsv (5 years each)
# and the Census 2023 metro population file. ~26 MB.
cd "$(dirname "$0")/data" && mkdir -p isd
[ -s cbsa.csv ] || curl -s -o cbsa.csv https://www2.census.gov/programs-surveys/popest/datasets/2020-2023/metro/totals/cbsa-est2023-alldata.csv
[ -s isd-history.csv ] || curl -s -o isd-history.csv https://noaa-isd-pds.s3.amazonaws.com/isd-history.csv
while IFS="$(printf '\t')" read r icao id name; do
  for y in 2019 2020 2021 2022 2023; do
    f=isd/$id-$y.gz
    [ -s $f ] || curl -s -f -o $f https://noaa-isd-pds.s3.amazonaws.com/isd-lite/data/$y/$id-$y.gz || echo "missing $icao $y"
  done
done < stations.tsv

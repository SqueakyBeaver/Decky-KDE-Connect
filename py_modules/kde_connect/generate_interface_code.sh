#! /usr/bin/env bash

DIRECTORY="./introspections"

for xml_file in "$DIRECTORY"/*.xml; do
  if [[ -f $xml_file ]]; then
    base_name=$(basename "$xml_file" .xml)
    output_file="interfaces/$base_name.py"

    if [[ -e $output_file ]]; then
      echo "Skipping $output_file (already exists)"
      continue
    fi

    python -m sdbus gen-from-file "$xml_file" > "$output_file"
    echo "Generated $output_file from $xml_file"
  fi
done


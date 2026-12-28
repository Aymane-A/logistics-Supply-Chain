import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { feature } from "topojson-client";
import { geoCentroid } from "d3-geo";

const packagePath = path.dirname(fileURLToPath(import.meta.resolve("world-atlas/countries-110m.json")));
const sourcePath = path.join(packagePath, "countries-110m.json");
const outputPath = path.resolve("static/data/countries-110m.geojson");
const topology = JSON.parse(fs.readFileSync(sourcePath, "utf8"));
const collection = feature(topology, topology.objects.countries);

const output = {
  type: "FeatureCollection",
  metadata: {
    source: "Natural Earth 1:110m via world-atlas",
    license: "Natural Earth public domain; world-atlas package distributed under ISC",
    generated: "LogiChain local build asset",
  },
  features: collection.features.map((country) => ({
    type: "Feature",
    id: country.id,
    properties: {
      name: country.properties?.name || `Country ${country.id}`,
      centroid: geoCentroid(country).map((value) => Number(value.toFixed(5))),
    },
    geometry: country.geometry,
  })),
};

fs.mkdirSync(path.dirname(outputPath), { recursive: true });
fs.writeFileSync(outputPath, JSON.stringify(output));
console.log(`Wrote ${output.features.length} countries to ${outputPath}`);

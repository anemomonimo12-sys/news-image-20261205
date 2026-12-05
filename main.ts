// Entry point for the news-image-20261205 make.fun entry.
//
// The repository ships a finished front-page image, entry.png, beside
// this file. At run time the grader expects that image to appear as
// entry.png inside the output directory, so all this program does is
// copy the file across, creating the destination folder first when it
// does not exist yet.

import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const scriptDir = dirname(fileURLToPath(import.meta.url));
const source = join(scriptDir, "entry.png");

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outputDir, { recursive: true });

const destination = join(outputDir, "entry.png");
copyFileSync(source, destination);

console.log(`copied ${source} -> ${destination}`);

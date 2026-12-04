// Entry program for make.fun competition news-image-20261204:
// "Sum up 4 December's world news in one image".
//
// The image (entry.png, a newspaper front page drawn for Friday
// 4 December 2026) ships in this repository. This program copies it to
// the output directory as entry.png. No network, standard library
// only, deterministic: running it twice writes byte-identical output.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = dirname(fileURLToPath(import.meta.url));
const source = join(repoRoot, "entry.png");
if (!existsSync(source)) {
  throw new Error(`entry.png not found in repository root: ${source}`);
}
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));

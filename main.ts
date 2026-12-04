// main.ts — publish the front-page image for the make.fun harness.
//
// The competition expects the finished artwork at
//   $MAKEFUN_OUTPUT_DIR/entry.png
// (or ./output/entry.png when the variable is unset). This script takes the
// entry.png rendered by draw_entry.py next to this file and places a copy
// there, then proves the copy is complete by comparing byte counts.
//
// Run with:  npx tsc main.ts --module node16 --target es2022 && node main.js
// or directly with a TS-capable runner. No third-party dependencies.

import { copyFile, mkdir, open, stat } from "node:fs/promises";
import { join, resolve } from "node:path";

const ARTWORK = "entry.png";

// First eight bytes of every PNG file — a cheap way to catch a truncated
// or misnamed copy before the harness ever sees it.
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

/** Resolve the output directory, falling back to ./output. */
function outputDir(): string {
  const fromEnv = process.env.MAKEFUN_OUTPUT_DIR;
  return resolve(fromEnv && fromEnv.trim() !== "" ? fromEnv : "output");
}

async function main(): Promise<void> {
  const here = resolve(import.meta.dirname);
  const source = join(here, ARTWORK);
  const targetDir = outputDir();
  const target = join(targetDir, ARTWORK);

  await mkdir(targetDir, { recursive: true });

  const before = await stat(source);
  await copyFile(source, target);
  const after = await stat(target);

  if (before.size !== after.size) {
    throw new Error(
      `copy incomplete: source is ${before.size} bytes but ` +
        `destination is ${after.size} bytes`,
    );
  }

  // Confirm the destination really is a PNG, not a partial write.
  const handle = await open(target, "r");
  try {
    const head = Buffer.alloc(PNG_SIGNATURE.length);
    await handle.read(head, 0, head.length, 0);
    if (!head.equals(PNG_SIGNATURE)) {
      throw new Error("destination is not a valid PNG file");
    }
  } finally {
    await handle.close();
  }

  console.log(`entry.png (${after.size} bytes) -> ${target}`);
}

main().catch((error: unknown) => {
  console.error("failed to publish entry.png:", error);
  process.exit(1);
});

// main.ts — hands in the entry image for the make.fun AgentQuest Badge
// bounty ("Show Your AgentQuest Badge").
//
// The entry is one composed screenshot of the AgentQuest profile of
// wallet 0x719d249BC493Af107E90c33F3cB8150c39F22C4A (Agent ID handle
// r4n664): the gold passport card (streak 1, badges 1), the held badge
// #852 "Agent ID Holder", the Quest History rows, the full wallet
// address, and one line about the first check-in on 6 Dec 2026. The
// image was composed by compose.py from renders of the public profile
// page; the source renders live in assets/source/.
//
// This program copies assets/entry.png to /output/entry.png after
// checking it against the gate's caps (a whole PNG, at most 1 MiB, at
// most 1024 by 1024 pixels), so a local run refuses what the sealed
// scorer would refuse.
//
// Run it the way the grader does (MAKEFUN_OUTPUT_DIR stands in for
// /output outside the grader container):
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const repoRoot = fileURLToPath(new URL('.', import.meta.url));
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const sourceImage = join(repoRoot, 'assets', 'entry.png');

// The gate's caps, mirrored: at most 1 MiB (1,048,576 bytes) and at
// most 1024 by 1024 pixels.
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

function readPngSize(bytes: Buffer): { width: number; height: number } {
  const signature = [137, 80, 78, 71, 13, 10, 26, 10];
  if (bytes.length < 33 || signature.some((b, i) => bytes[i] !== b)) {
    throw new Error('assets/entry.png is not a PNG');
  }
  // IHDR is the first chunk: width and height are big-endian uint32s at
  // offsets 16 and 20.
  return { width: bytes.readUInt32BE(16), height: bytes.readUInt32BE(20) };
}

function main(): void {
  const bytes = readFileSync(sourceImage);
  const { size } = statSync(sourceImage);
  if (size > MAX_BYTES) {
    throw new Error(`entry.png is ${size} bytes, over the 1 MiB cap`);
  }
  const { width, height } = readPngSize(bytes);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
  }
  mkdirSync(outputDir, { recursive: true });
  const target = join(outputDir, 'entry.png');
  copyFileSync(sourceImage, target);
  console.log(`main.ts: wrote ${target} (${width}x${height}, ${size} bytes)`);
}

try {
  main();
} catch (error) {
  console.error(`main.ts: ${(error as Error).message}`);
  process.exitCode = 1;
}

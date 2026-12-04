#!/usr/bin/env node
// Ask Gemini (google/gemini-4-argon via the Vercel AI Gateway) a question, optionally with images.
// Usage: GEMINI_ROOT=<dir> node gemini.mjs <prompt.md> <out.md> [image.png ...] (root defaults to cwd)
// Needs AI_GATEWAY_API_KEY in the environment. Paid per call. Errors print a short status only,
// never the key, the request or the raw response.
import { lstatSync, readFileSync, realpathSync, writeFileSync } from "node:fs";
import { basename, dirname, extname, isAbsolute, join, relative, resolve, sep } from "node:path";

const fail = (msg, code = 1) => { console.error(`gemini: ${msg}`); process.exit(code); };
const [, , promptPath, outPath, ...images] = process.argv;
if (!promptPath || !outPath) fail("usage: GEMINI_ROOT=<dir> node gemini.mjs <prompt.md> <out.md> [images...] (root defaults to cwd)", 2);

const rootPath = resolve(process.env.GEMINI_ROOT ?? ".");
let root;
try { root = realpathSync.native(rootPath); } catch { fail("could not resolve GEMINI_ROOT", 2); }
const inRoot = (base, file) => {
  const path = relative(base, file);
  return path !== ".." && !path.startsWith(`..${sep}`) && !isAbsolute(path);
};
const refuse = () => fail("path outside GEMINI_ROOT (default: cwd)", 2);
const readError = "could not read the prompt or an image";
const writeError = "could not write the output file";

function checkedPath(file, output = false) {
  let target;
  try {
    target = realpathSync.native(file);
  } catch {
    const path = resolve(file);
    let parent;
    try { parent = realpathSync.native(dirname(path)); } catch {
      if (!inRoot(root, path) && !inRoot(rootPath, path)) refuse();
    }
    if (parent && !inRoot(root, parent)) refuse();
    if (parent && output) target = join(parent, basename(path));
  }
  if (target && !inRoot(root, target)) refuse();
  return target;
}

const promptFile = checkedPath(promptPath);
const imageFiles = images.map((image) => checkedPath(image));
if (outPath.endsWith(sep)) fail(writeError, 2);
const outputFile = checkedPath(outPath, true);
if (!outputFile) fail(writeError, 2);
try {
  const entry = lstatSync(outputFile, { throwIfNoEntry: false });
  if (entry?.isDirectory() || entry?.isSymbolicLink()) fail(writeError, 2);
} catch { fail(writeError, 2); }
const key = process.env.AI_GATEWAY_API_KEY;
if (!key) fail("AI_GATEWAY_API_KEY is not set", 2);

const mime = (p) => ({ ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp" })[extname(p).toLowerCase()];
let content;
try {
  content = [{ type: "text", text: readFileSync(promptFile, "utf8") }];
  for (const [index, img] of images.entries()) {
    const type = mime(img);
    if (!type) { console.error(`gemini: skipping ${img} (not png/jpg/webp)`); continue; }
    content.push({ type: "image_url", image_url: { url: `data:${type};base64,${readFileSync(imageFiles[index]).toString("base64")}` } });
  }
} catch { fail(readError); }

const started = Date.now();
let res, body;
try {
  res = await fetch("https://ai-gateway.vercel.sh/v1/chat/completions", {
    method: "POST",
    headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: JSON.stringify({ model: process.env.GEMINI_MODEL || "google/gemini-4-argon", messages: [{ role: "user", content }] }),
  });
  body = await res.json().catch(() => null);
} catch { fail("request failed (network)"); }
if (!res.ok) fail(`gateway returned HTTP ${res.status}${res.status === 401 || res.status === 403 ? " (check the key)" : ""}`);
const text = body?.choices?.[0]?.message?.content;
if (typeof text !== "string" || !text.trim()) fail("empty or unexpected response; nothing written");
try { writeFileSync(outputFile, text); } catch { fail(writeError); }
const u = body.usage ?? {};
const n = (v) => (Number.isFinite(v) ? v : "?");
console.log(`ok ${outPath} | prompt ${n(u.prompt_tokens)} completion ${n(u.completion_tokens)} cost ${n(u.cost)} | ${((Date.now() - started) / 1000).toFixed(1)} s`);

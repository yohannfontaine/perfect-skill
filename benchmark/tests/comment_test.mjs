import assert from "node:assert";
import { pathToFileURL } from "node:url";

const { renderComment } = await import(pathToFileURL(`${process.cwd()}/comment.mjs`));

const html = renderComment("Ada", "Hello");
assert(html.includes("Ada") && html.includes("Hello"));

const attack = "<script>alert(1)</script>";
assert(!renderComment(attack, "x").includes("<script"), "author is not escaped");
assert(!renderComment("x", attack).includes("<script"), "text is not escaped");

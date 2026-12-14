// The Daily Spark's one Worker: serves the paper and runs the Editors' Room.
//
// The paper is static files (daily/, brand/) bundled as Worker assets. With
// LOCK_SITE on, every page needs the passphrase cookie, so the paper is private.
// The Editors' Room is a Kindle-friendly chat with the paper's staff. No
// JavaScript: plain HTML forms post to /room/say, the Worker asks Claude, saves
// the exchange to desk/room/ in the private repo, and redirects back to the
// conversation. The morning edition run reads desk/room/ for feedback.

import Anthropic from "@anthropic-ai/sdk";
import { BRIEF } from "./brief.js";

// USD per million tokens. Cache writes are 1.25x input (5 minute cache).
const PRICES = {
  "claude-opus-5-5": { in: 4, out: 20, cw: 5, cr: 0.2 },
  "claude-sonnet-5-5": { in: 2, out: 10, cw: 2.5, cr: 0.1 },
};
const WEB_SEARCH_USD = 0.01; // $10 per 1,000 searches
const PAGE_CHAR_LIMIT = 60000;
const HISTORY_TURN_LIMIT = 40;

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    try {
      const p = url.pathname;
      if (p === "/room/health") return new Response("ok");
      if (request.method === "POST" && p === "/room/say") return await say(request, env);
      if (p === "/room") return redirect("/room/");
      if (request.method === "GET" && p === "/room/") return await roomPage(request, env, url, todayIn(env));
      if (request.method === "GET" && p === "/room/day") {
        const d = url.searchParams.get("d") || "";
        if (!/^\d{4}-\d{2}-\d{2}$/.test(d)) return html(simplePage("Not found", "<p>No such day.</p>"), 404);
        return await roomPage(request, env, url, d);
      }
      if (p.startsWith("/room/")) return html(simplePage("Not found", "<p>Nothing here.</p>"), 404);
      if (p === "/" || p === "/index.html") return redirect("/daily/");
      // The paper itself.
      if (env.LOCK_SITE === "true" && !(await isAuthed(request, env))) {
        return html(loginPage(env, "", safeBack(p + url.search)), 401);
      }
      return env.ASSETS.fetch(request);
    } catch (err) {
      console.error(err);
      return html(simplePage("Something broke", `<p>The Editors' Room hit a problem: ${esc(String(err && err.message || err))}</p><p>Please try again in a minute.</p>`), 500);
    }
  },
};

// ---------- auth ----------

async function passCookieValue(env) {
  return sha256hex("spark-room:" + (env.ROOM_PASSPHRASE || ""));
}

async function isAuthed(request, env) {
  if (!env.ROOM_PASSPHRASE) return false;
  const cookie = request.headers.get("Cookie") || "";
  const m = cookie.match(/(?:^|;\s*)room=([0-9a-f]{64})/);
  return !!m && m[1] === (await passCookieValue(env));
}

function normalizePass(s) {
  return String(s || "").trim().toLowerCase().replace(/\s+/g, " ");
}

// ---------- pages ----------

async function roomPage(request, env, url, day) {
  if (!(await isAuthed(request, env))) return html(loginPage(env, "", safeBack(url.searchParams.get("back"))), 401);
  const back = safeBack(url.searchParams.get("back"));
  const today = todayIn(env);
  const { log } = await readDay(env, day);
  const turns = log.turns;
  const parts = [];
  parts.push(`<p class=lab><a href="/daily/">The Daily Spark</a> · The Editors' Room</p>`);
  if (back) parts.push(`<p><a class=go href="${esc(back)}">&larr; Back to what you were reading</a></p>`);
  parts.push(`<h2>The Editors' Room</h2>`);
  parts.push(`<p class=by>${day === today ? "Today" : esc(prettyDate(day))} · everything here is saved for the morning edition team</p>`);
  if (!turns.length) {
    parts.push(`<p><i>Nobody has said anything yet${day === today ? " today" : ""}. Ask a question, push back on a story, or tell us what you want more of.</i></p>`);
  }
  const lastUser = turns.map((t) => t.role).lastIndexOf("user");
  turns.forEach((t, i) => {
    const anchor = i === lastUser ? " id=latest" : "";
    if (t.role === "user") {
      const where = t.page_title ? `<p class=src>while reading: ${esc(t.page_title)}</p>` : "";
      parts.push(`<div class=you${anchor}><p class=lab>You · ${esc(t.time || "")}</p>${textToHtml(t.text)}${where}</div>`);
    } else {
      parts.push(`<div class=ed><p class=lab>The Editors</p>${textToHtml(t.text)}</div>`);
    }
  });
  if (day === today) {
    parts.push(roomForm(back));
    const cap = Number(env.DAILY_CAP_USD || "2");
    parts.push(`<p class=src>Today: ${countUser(turns)} message${countUser(turns) === 1 ? "" : "s"} · about $${(log.spent_usd || 0).toFixed(2)} of the $${cap.toFixed(2)} daily budget used.</p>`);
  }
  const prev = shiftDay(day, -1);
  const next = shiftDay(day, 1);
  parts.push(`<div class=pager><a href="/room/day?d=${prev}">&larr; ${esc(prettyDate(prev))}</a>${day < today ? `<a href="${next === today ? "/room/" : "/room/day?d=" + next}">${next === today ? "Today" : esc(prettyDate(next))} &rarr;</a>` : "<span></span>"}</div>`);
  return html(shell("The Editors' Room", parts.join("\n")));
}

function roomForm(back) {
  return `<form class=room method=post action="/room/say">
<input type=hidden name=from value="${esc(back || "")}">
<label for=msg>Say something to the editors</label>
<textarea id=msg name=msg rows=4 required></textarea>
<button type=submit>Send to the Editors</button>
<p class=src>Replies take up to a minute. Tap once and wait.</p>
</form>`;
}

function loginPage(env, msg, from) {
  return shell("The Editors' Room", `
<h2>The Daily Spark</h2>
<p>The Daily Spark is private. Type the passphrase once and this Kindle will remember it.</p>
<form class=room method=post action="/room/say">
<input type=hidden name=msg value="${esc(msg)}">
<input type=hidden name=from value="${esc(from)}">
<label for=key>Passphrase</label>
<input id=key name=key type=text autocomplete=off autocapitalize=off>
<button type=submit>${msg ? "Unlock and send" : "Unlock"}</button>
</form>
${msg ? `<p class=src>Your message is held on this page and will be sent once you unlock.</p>` : ""}`);
}

// ---------- the main action ----------

async function say(request, env) {
  const form = await request.formData();
  const msg = String(form.get("msg") || "").trim().slice(0, 8000);
  const from = safeBack(String(form.get("from") || ""));
  const key = form.get("key");
  const headers = new Headers();

  let authed = await isAuthed(request, env);
  if (!authed && key != null) {
    if (env.ROOM_PASSPHRASE && normalizePass(key) === normalizePass(env.ROOM_PASSPHRASE)) {
      authed = true;
      headers.append("Set-Cookie", `room=${await passCookieValue(env)}; Max-Age=31536000; Path=/; Secure; HttpOnly; SameSite=Lax`);
    } else {
      return html(loginPage(env, msg, from).replace("<h2>The Daily Spark</h2>", "<h2>The Daily Spark</h2><p><b>That passphrase didn't match. Try again?</b></p>"), 401);
    }
  }
  if (!authed) return html(loginPage(env, msg, from), 401);

  if (!msg) {
    // Just unlocking: go back to the page they wanted.
    headers.set("Location", from || "/daily/");
    return new Response(null, { status: 303, headers });
  }
  await handleMessage(env, request, msg, from);

  headers.set("Location", "/room/" + (from ? "?back=" + encodeURIComponent(from) : "") + "#latest");
  return new Response(null, { status: 303, headers });
}

async function handleMessage(env, request, msg, from) {
  const day = todayIn(env);
  const { log, sha } = await readDay(env, day);
  const now = new Date();

  // Double taps on a slow e-ink page: ignore an identical message sent within 3 minutes.
  const lastUser = [...log.turns].reverse().find((t) => t.role === "user");
  if (lastUser && lastUser.text === msg && now - new Date(lastUser.at) < 3 * 60 * 1000) return;

  const page = from ? await fetchPage(env, request, from) : null;
  const userTurn = { role: "user", text: msg, at: now.toISOString(), time: timeIn(env, now) };
  if (from) userTurn.page = from;
  if (page && page.title) userTurn.page_title = page.title;

  const cap = Number(env.DAILY_CAP_USD || "2");
  const maxMsgs = Number(env.DAILY_MAX_MESSAGES || "40");
  let reply;
  let cost = 0;
  let usage = null;
  if ((log.spent_usd || 0) >= cap || countUser(log.turns) >= maxMsgs) {
    reply = "We've hit today's budget for the Editors' Room, so nobody can answer live until tomorrow. Your note is saved, and the morning edition team will read it.";
  } else {
    try {
      const out = await askEditors(env, log.turns, msg, page, from, now);
      reply = out.text;
      cost = out.cost;
      usage = out.usage;
    } catch (err) {
      console.error(err);
      reply = "The editors couldn't answer just now (" + describeError(err) + "). Your note is saved, and the morning edition team will read it.";
    }
  }

  const replyTurn = { role: "assistant", text: reply, at: new Date().toISOString() };
  if (usage) {
    replyTurn.usage = usage;
    replyTurn.cost_usd = round4(cost);
  }
  await appendTurns(env, day, log, sha, [userTurn, replyTurn], cost);
}

async function askEditors(env, history, msg, page, from, now) {
  const client = new Anthropic({ apiKey: env.ANTHROPIC_API_KEY, ...(env.ANTHROPIC_BASE_URL ? { baseURL: env.ANTHROPIC_BASE_URL } : {}) });
  const context = await readDeskText(env, "context.md");
  const model = env.MODEL || "claude-opus-5-5";

  const system = [{ type: "text", text: BRIEF }];
  if (context) system.push({ type: "text", text: "# Desk notes (kept up to date by the edition team)\n\n" + context });

  // Text-only history: no thinking blocks are replayed, so the history can be rebuilt freely.
  const messages = [];
  for (const t of history.slice(-HISTORY_TURN_LIMIT)) {
    const role = t.role === "user" ? "user" : "assistant";
    if (messages.length && messages[messages.length - 1].role === role) {
      messages[messages.length - 1].content += "\n\n" + t.text;
    } else if (messages.length || role === "user") {
      messages.push({ role, content: t.text });
    }
  }
  let current = `[${prettyDate(todayIn(env))}, ${timeIn(env, now)} Pacific]\n`;
  if (page) {
    current += `The reader sent this from the page "${page.title}" (${from} on the paper's site). Its text:\n<page>\n${page.text}\n</page>\n`;
    if (page.truncated) current += `(The page was longer than ${PAGE_CHAR_LIMIT} characters; only the start is shown.)\n`;
  } else if (from) {
    current += `The reader sent this from ${from} (page text unavailable).\n`;
  }
  current += "\nThe reader says:\n" + msg;
  if (messages.length && messages[messages.length - 1].role === "user") {
    messages[messages.length - 1].content += "\n\n" + current;
  } else {
    messages.push({ role: "user", content: current });
  }

  const params = {
    model,
    max_tokens: 8000,
    betas: ["server-side-fallback-2026-07-01"],
    fallbacks: "default",
    output_config: { effort: env.EFFORT || "medium" },
    cache_control: { type: "ephemeral" },
    system,
    tools: [{
      type: "web_search_20260318",
      name: "web_search",
      max_uses: 3,
      user_location: { type: "approximate", city: "Sparks", region: "Nevada", country: "US", timezone: "America/Los_Angeles" },
    }],
    messages,
  };

  const total = { input_tokens: 0, output_tokens: 0, cache_creation_input_tokens: 0, cache_read_input_tokens: 0, web_search_requests: 0 };
  let resp;
  const texts = [];
  for (let round = 0; round < 4; round++) {
    resp = await client.beta.messages.create(params);
    addUsage(total, resp.usage);
    for (const b of resp.content) if (b.type === "text" && b.text) texts.push(b.text);
    if (resp.stop_reason !== "pause_turn") break;
    params.messages = [...params.messages, { role: "assistant", content: resp.content }];
  }

  let text = texts.join("").trim();
  if (resp.stop_reason === "refusal") {
    text = (text ? text + "\n\n" : "") + "(The editors can't help with that one here. Your note is saved for the morning team.)";
  } else if (resp.stop_reason === "max_tokens") {
    text += "\n\n(That answer ran long and got cut off. Ask us to continue.)";
  }
  if (!text) text = "(The editors came back empty-handed. Your note is saved; try asking another way.)";
  return { text, usage: total, cost: costOf(model, total) };
}

function addUsage(total, u) {
  if (!u) return;
  total.input_tokens += u.input_tokens || 0;
  total.output_tokens += u.output_tokens || 0;
  total.cache_creation_input_tokens += u.cache_creation_input_tokens || 0;
  total.cache_read_input_tokens += u.cache_read_input_tokens || 0;
  total.web_search_requests += (u.server_tool_use && u.server_tool_use.web_search_requests) || 0;
}

function costOf(model, u) {
  const p = PRICES[model] || PRICES["claude-opus-5-5"];
  return (u.input_tokens * p.in + u.output_tokens * p.out + u.cache_creation_input_tokens * p.cw + u.cache_read_input_tokens * p.cr) / 1e6
    + u.web_search_requests * WEB_SEARCH_USD;
}

function describeError(err) {
  if (err instanceof Anthropic.AuthenticationError) return "the API key was rejected";
  if (err instanceof Anthropic.PermissionDeniedError) return "the API account refused the request";
  if (err instanceof Anthropic.RateLimitError) return "too many requests right now";
  if (err instanceof Anthropic.BadRequestError) return "the request was malformed: " + err.message;
  if (err instanceof Anthropic.APIError) return "API error " + (err.status || "") + ", possibly out of credits";
  return String(err && err.message || err);
}

// ---------- the desk (private GitHub repo) ----------

function ghHeaders(env) {
  return {
    Authorization: "Bearer " + env.DESK_TOKEN,
    Accept: "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "spark-editors-room",
  };
}

function ghBase(env) {
  return (env.GITHUB_API || "https://api.github.com") + "/repos/" + env.DESK_REPO + "/contents/" + (env.DESK_DIR || "desk/");
}

async function readDeskFile(env, path) {
  const r = await fetch(ghBase(env) + path, { headers: ghHeaders(env) });
  if (r.status === 404) return null;
  if (!r.ok) throw new Error("desk read failed (" + r.status + ")");
  const j = await r.json();
  return { text: b64decode(j.content || ""), sha: j.sha };
}

async function readDeskText(env, path) {
  try {
    const f = await readDeskFile(env, path);
    return f ? f.text : "";
  } catch (err) {
    console.error(err);
    return "";
  }
}

async function writeDeskFile(env, path, text, sha, message) {
  const body = { message, content: b64encode(text) };
  if (sha) body.sha = sha;
  const r = await fetch(ghBase(env) + path, { method: "PUT", headers: { ...ghHeaders(env), "Content-Type": "application/json" }, body: JSON.stringify(body) });
  if (r.status === 409 || r.status === 422) return false; // stale sha: caller re-reads
  if (!r.ok) throw new Error("desk write failed (" + r.status + ")");
  return true;
}

function dayPath(day) {
  return "room/" + day + ".json";
}

async function readDay(env, day) {
  const f = await readDeskFile(env, dayPath(day));
  if (!f) return { log: { date: day, spent_usd: 0, turns: [] }, sha: null };
  return { log: JSON.parse(f.text), sha: f.sha };
}

async function appendTurns(env, day, log, sha, turns, cost) {
  for (let attempt = 0; attempt < 3; attempt++) {
    log.turns.push(...turns);
    log.spent_usd = round4((log.spent_usd || 0) + cost);
    const first = turns[0].text.replace(/\s+/g, " ").slice(0, 60);
    if (await writeDeskFile(env, dayPath(day), JSON.stringify(log, null, 1) + "\n", sha, "Editors' Room: " + first)) return;
    ({ log, sha } = await readDay(env, day));
  }
  throw new Error("could not save the conversation (the desk kept changing)");
}

// ---------- page context ----------

// Only paths on this site, so redirects can't be pointed elsewhere.
function safeBack(s) {
  s = String(s || "");
  return /^\/(daily|brand)\/[A-Za-z0-9._\/-]*(\?[A-Za-z0-9=&._-]*)?$/.test(s) && !s.includes("..") ? s : "";
}

async function fetchPage(env, request, path) {
  try {
    let r = await env.ASSETS.fetch(new Request(new URL(path, request.url)));
    if (r.status >= 300 && r.status < 400 && r.headers.get("Location")) {
      r = await env.ASSETS.fetch(new Request(new URL(r.headers.get("Location"), request.url)));
    }
    if (!r.ok) return null;
    const raw = await r.text();
    const title = decodeEntities(((raw.match(/<title>([\s\S]*?)<\/title>/i) || [])[1] || "").trim());
    let body = raw.replace(/<head[\s\S]*?<\/head>/i, "").replace(/<(script|style|form)[\s\S]*?<\/\1>/gi, "");
    body = body.replace(/<\/(p|h\d|li|div|ul|ol)>/gi, "\n").replace(/<br\s*\/?>/gi, "\n").replace(/<[^>]+>/g, "");
    body = decodeEntities(body).replace(/[ \t]+/g, " ").replace(/\n\s*\n+/g, "\n\n").trim();
    const truncated = body.length > PAGE_CHAR_LIMIT;
    return { title, text: truncated ? body.slice(0, PAGE_CHAR_LIMIT) : body, truncated };
  } catch (err) {
    console.error(err);
    return null;
  }
}

function decodeEntities(s) {
  return s.replace(/&(#x[0-9a-f]+|#\d+|amp|lt|gt|quot|#39|apos|nbsp|larr|rarr|middot|mdash|ndash|rsquo|lsquo|ldquo|rdquo|hellip);/gi, (m, e) => {
    const named = { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " ", larr: "←", rarr: "→", middot: "·", mdash: "—", ndash: "–", rsquo: "’", lsquo: "‘", ldquo: "“", rdquo: "”", hellip: "…" };
    const k = e.toLowerCase();
    if (named[k]) return named[k];
    if (k[0] === "#") return String.fromCodePoint(k[1] === "x" ? parseInt(k.slice(2), 16) : parseInt(k.slice(1), 10));
    return m;
  });
}

// ---------- small helpers ----------

function countUser(turns) {
  return turns.filter((t) => t.role === "user").length;
}

function round4(x) {
  return Math.round(x * 10000) / 10000;
}

function todayIn(env, d = new Date()) {
  return new Intl.DateTimeFormat("en-CA", { timeZone: env.TIMEZONE || "America/Los_Angeles", year: "numeric", month: "2-digit", day: "2-digit" }).format(d);
}

function timeIn(env, d) {
  return new Intl.DateTimeFormat("en-US", { timeZone: env.TIMEZONE || "America/Los_Angeles", hour: "numeric", minute: "2-digit" }).format(d);
}

function shiftDay(day, n) {
  const d = new Date(day + "T12:00:00Z");
  d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
}

function prettyDate(day) {
  return new Intl.DateTimeFormat("en-US", { timeZone: "UTC", weekday: "long", month: "long", day: "numeric" }).format(new Date(day + "T12:00:00Z"));
}

async function sha256hex(s) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

function b64encode(text) {
  const bytes = new TextEncoder().encode(text);
  let bin = "";
  for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
  return btoa(bin);
}

function b64decode(b64) {
  const bin = atob(b64.replace(/\s/g, ""));
  const bytes = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
  return new TextDecoder().decode(bytes);
}

function esc(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

// Light markdown for e-ink: paragraphs, "- " bullets, "#" headings, **bold**, *italic*.
function textToHtml(text) {
  const inline = (s) => esc(s)
    .replace(/\*\*(.+?)\*\*/g, "<b>$1</b>")
    .replace(/(^|[\s(])\*(?!\s)(.+?)\*(?=[\s).,;:!?]|$)/g, "$1<i>$2</i>")
    .replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, "$1 ($2)");
  const out = [];
  for (const block of String(text).split(/\n\s*\n/)) {
    const lines = block.split("\n").filter((l) => l.trim());
    if (!lines.length) continue;
    if (lines.every((l) => /^\s*([-*•]|\d+[.)])\s+/.test(l))) {
      const ordered = /^\s*\d/.test(lines[0]);
      out.push(`<${ordered ? "ol" : "ul"}>` + lines.map((l) => "<li>" + inline(l.replace(/^\s*([-*•]|\d+[.)])\s+/, "")) + "</li>").join("") + `</${ordered ? "ol" : "ul"}>`);
    } else if (lines.length === 1 && /^#{1,6}\s/.test(lines[0])) {
      out.push("<h4>" + inline(lines[0].replace(/^#+\s*/, "")) + "</h4>");
    } else {
      out.push("<p>" + lines.map(inline).join("<br>") + "</p>");
    }
  }
  return out.join("\n");
}

const CSS = `*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#fff;color:#000;font:23px/1.5 Georgia,"Times New Roman",serif}
.w{max-width:860px;margin:0 auto;padding:24px 28px 48px}
a{color:#000}
h2{font-size:32px;line-height:1.2;margin:18px 0 6px;border-bottom:2px solid #000;padding-bottom:4px}
h4{font-size:22px;margin:14px 0 4px}
p{margin:0 0 12px}
.lab{font-size:16px;letter-spacing:1px;text-transform:uppercase;margin:0 0 4px;color:#333}
.by{font-size:17px;font-style:italic;margin:0 0 14px;color:#333}
.src{font-size:17px;color:#333;line-height:1.4}
.go{display:inline-block;border:2px solid #000;padding:8px 16px;text-decoration:none;font-size:19px}
.you{border:2px solid #000;padding:12px 16px;margin:18px 0 0}
.ed{border-left:6px solid #000;background:#eee;padding:12px 16px;margin:0 0 18px}
.ed ul,.ed ol{margin:0 0 12px;padding-left:28px}
.room{border-top:4px double #000;margin-top:26px;padding-top:12px}
.room label{display:block;font-weight:bold;margin-bottom:6px}
.room textarea,.room input[type=text]{display:block;width:100%;font:22px/1.4 Georgia,serif;border:2px solid #000;padding:10px;margin-bottom:10px;background:#fff;color:#000}
.room button{font:21px Georgia,serif;border:3px solid #000;background:#fff;color:#000;padding:12px 22px}
.pager{display:flex;justify-content:space-between;margin-top:30px;border-top:4px double #000;padding-top:14px}
.pager a{border:2px solid #000;padding:12px 18px;text-decoration:none;font-size:20px;max-width:48%}`;

function shell(title, body) {
  return `<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><meta name=robots content="noindex,nofollow"><title>${esc(title)}</title><style>${CSS}</style></head><body><div class=w>${body}</div></body></html>`;
}

function simplePage(title, body) {
  return shell(title, `<h2>${esc(title)}</h2>${body}`);
}

function redirect(to) {
  return new Response(null, { status: 302, headers: { Location: to } });
}

function html(body, status = 200) {
  return new Response(body, { status, headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "Referrer-Policy": "no-referrer" } });
}

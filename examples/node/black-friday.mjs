// Submit one PoYo Black Friday deal request, poll until it finishes, print the result URL(s).
//
//   export POYO_API_KEY=your-key
//   node examples/node/black-friday.mjs nano-banana-2-bf "A cozy reading nook, warm light" --resolution 4K
//   node examples/node/black-friday.mjs wan3.0-text-to-video "A paper boat on a calm pond" --resolution 480p
//
// Node.js 18+ (built-in fetch), no dependencies.

const BASE = "https://api.poyo.ai";
const IMAGE_MODELS = new Set(["nano-banana-pro-bf", "nano-banana-pro-edit-bf", "nano-banana-2-bf", "nano-banana-2-edit-bf"]);

const [model, prompt, ...rest] = process.argv.slice(2);
if (!model || !prompt) {
  console.error('usage: node black-friday.mjs <model> "<prompt>" [--resolution 4K|720p] [--duration 5] [--aspect-ratio 16:9] [--image-url URL]');
  process.exit(2);
}
const opts = { duration: 5, aspectRatio: "16:9", imageUrls: [] };
for (let i = 0; i < rest.length; i += 2) {
  const [flag, value] = [rest[i], rest[i + 1]];
  if (flag === "--resolution") opts.resolution = value;
  else if (flag === "--duration") opts.duration = Number(value);
  else if (flag === "--aspect-ratio") opts.aspectRatio = value;
  else if (flag === "--size") opts.size = value;
  else if (flag === "--image-url") opts.imageUrls.push(value);
}

const key = process.env.POYO_API_KEY;
if (!key) {
  console.error("Set POYO_API_KEY first (see .env.example).");
  process.exit(1);
}

const headers = { Authorization: `Bearer ${key}`, "Content-Type": "application/json" };
const input = { prompt };
if (opts.imageUrls.length) input.image_urls = opts.imageUrls;
if (IMAGE_MODELS.has(model)) {
  input.resolution = opts.resolution || "1K";
  if (opts.size) input.size = opts.size;
} else {
  Object.assign(input, { resolution: opts.resolution || "720p", duration: opts.duration, aspect_ratio: opts.aspectRatio });
}

const submitted = await (await fetch(`${BASE}/api/generate/submit`, {
  method: "POST", headers, body: JSON.stringify({ model, input }),
})).json();
if (submitted.code !== 200) {
  console.error("Submit failed:", JSON.stringify(submitted).slice(0, 500));
  process.exit(1);
}
const taskId = submitted.data.task_id;
console.log("task_id:", taskId);

const deadline = Date.now() + 15 * 60 * 1000;
while (Date.now() < deadline) {
  await new Promise((r) => setTimeout(r, 5000));
  const status = await (await fetch(`${BASE}/api/generate/status/${taskId}`, { headers })).json();
  const data = status.data || {};
  console.log("status:", data.status);
  if (data.status === "finished") {
    for (const f of data.files || []) console.log(f.file_url);
    console.log("credits:", data.credits_amount);
    process.exit(0);
  }
  if (data.status === "failed") {
    console.error("Task failed:", data.error_message);
    process.exit(1);
  }
}
console.error("Timed out; check the task later with GET /api/generate/status/<task_id>.");
process.exit(1);

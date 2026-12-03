# Black Friday AI API Deals 2026 on PoYo

![PoYo Black Friday 2026: up to 87% below official prices](assets/black-friday-2026.jpg)

**Up to 87% below official prices**, from Black Friday to Cyber Monday (Nov 10 – Nov 30, 2026).
PoYo is one API for 100+ AI models across image, video and text. For Black Friday, popular models are on sale, new deals drop every Monday, and every price holds through Cyber Monday.

- Sale ends **Nov 30, 23:59 UTC**
- New deals every Monday. **Drop 3 opens Mon, Nov 23, 00:00 UTC**
- One API key, credits never expire

**All deals, live countdown and the savings calculator:** https://poyo.ai/black-friday?utm_source=github&utm_medium=readme&utm_campaign=black-friday-2026

## Deals

Prices are per image or per second of video. 1 PoYo credit = $0.005.

### Drop 1 · Nano Banana Pro (up to 57% off, 87% below Google)

Posters with text, product shots, consistent characters across images. Call the **`-bf` model IDs**:
`nano-banana-pro-bf` (generate) and `nano-banana-pro-edit-bf` (edit, up to 14 reference images).

| Resolution | Regular | Black Friday | Google official |
|---|---:|---:|---:|
| 1K | $0.04 | **$0.02** (50% off) | $0.134 |
| 2K | $0.04 | **$0.02** (50% off) | $0.134 |
| 4K | $0.07 | **$0.03** (57% off) | $0.24 |

### Drop 1 · Nano Banana 2 (up to 67% off)

High-volume generation, social images, fast drafts. Call the **`-bf` model IDs**:
`nano-banana-2-bf` (generate) and `nano-banana-2-edit-bf` (edit, up to 14 reference images).

| Resolution | Regular | Black Friday | Google official |
|---|---:|---:|---:|
| 1K | $0.025 | **$0.015** (40% off) | $0.067 |
| 2K | $0.04 | **$0.015** (63% off) | $0.101 |
| 4K | $0.06 | **$0.02** (67% off) | $0.151 |

### Drop 2 · Wan 3.0 (50% off)

Videos up to 30 seconds with sound, from text, start and end frames, or image, video and audio references.
**Keep your usual model IDs**, the sale price is applied automatically:
`wan3.0-text-to-video`, `wan3.0-image-to-video`, `wan3.0-reference-to-video`.

| Resolution | Regular | Black Friday |
|---|---:|---:|
| 480p | $0.05/s | **$0.025/s** |
| 720p | $0.10/s | **$0.05/s** |
| 1080p | $0.20/s | **$0.10/s** |

### Drop 2 · Wan 3.0 Video Prime (30% off)

The faster Wan 3.0 tier: same inputs and output length, quicker turnaround. Usual model IDs, sale price applied automatically:
`wan3.0-prime-text-to-video`, `wan3.0-prime-image-to-video`, `wan3.0-prime-reference-to-video`.

| Resolution | Regular | Black Friday |
|---|---:|---:|
| 480p | $0.068/s | **$0.048/s** |
| 720p | $0.14/s | **$0.098/s** |
| 1080p | $0.28/s | **$0.196/s** |

Wan 3.0 regular prices equal Alibaba Cloud Model Studio's international list prices (read 2026-11-19). Google prices are from the Gemini API pricing page, standard tier (read 2026-11-09).

### Builder and productivity (not API per-token pricing)

After you test models, ship a hosted app from a prompt. This row is workspace software, not an API price table like the sections above.

| Product | What you ship | Deal |
|---|---|---|
| [Taskade](https://www.taskade.com/pricing) | Taskade Genesis turns one prompt into a working app you can host—a CRM, client portal, booking page, or invoice tracker. Taskade EVE is the agent in the workspace. | Code **CYBER**: 30% off the first invoice on a yearly plan for new subscribers through December 31, 2026. Type **CYBER** on the payment page at checkout. Yearly plans qualify; Max monthly qualifies. Monthly Starter, Pro, and Business do not. Enterprise and one-time license do not. |

## Quick start

1. Get an API key at https://poyo.ai?utm_source=github&utm_medium=readme&utm_campaign=black-friday-2026 and set it:

   ```bash
   export POYO_API_KEY=your-key
   ```

2. Submit a task. Every model uses the same endpoint, `POST https://api.poyo.ai/api/generate/submit`:

   ```bash
   curl -X POST https://api.poyo.ai/api/generate/submit \
     -H "Authorization: Bearer $POYO_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{
       "model": "nano-banana-pro-bf",
       "input": {
         "prompt": "Product photo of a ceramic mug, soft daylight",
         "resolution": "4K"
       }
     }'
   ```

   ```bash
   curl -X POST https://api.poyo.ai/api/generate/submit \
     -H "Authorization: Bearer $POYO_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{
       "model": "wan3.0-text-to-video",
       "input": {
         "prompt": "A paper boat drifting across a calm pond at sunrise",
         "resolution": "720p",
         "duration": 5,
         "aspect_ratio": "16:9"
       }
     }'
   ```

3. Poll `GET https://api.poyo.ai/api/generate/status/<task_id>` until `status` is `finished`, then download `files[].file_url`. Or pass a `callback_url` when you submit.

Full scripts that submit, poll and print the result URL:

- [examples/python/black_friday.py](examples/python/black_friday.py)
- [examples/node/black-friday.mjs](examples/node/black-friday.mjs)

```bash
python examples/python/black_friday.py nano-banana-2-bf "A cozy reading nook, warm light" --resolution 4K
node examples/node/black-friday.mjs wan3.0-text-to-video "A paper boat on a calm pond" --resolution 480p
```

## Docs

- Nano Banana Pro / Nano Banana 2: https://docs.poyo.ai/api-manual/image-series/nano-banana-2
- Wan 3.0: https://docs.poyo.ai/api-manual/video-series/wan-3-0-video
- Wan 3.0 Video Prime: https://docs.poyo.ai/api-manual/video-series/wan-3-0-video-prime

## FAQ

**Do I need a coupon code?** No. Nano Banana deals are charged on the `-bf` model IDs; Wan 3.0 deals are applied automatically on the usual IDs.

**When do the prices end?** Every deal holds until Nov 30, 23:59 UTC.

**Will there be more deals?** Yes, a new drop opens every Monday. Drop 3 opens Mon, Nov 23, 00:00 UTC. Watch https://poyo.ai/black-friday?utm_source=github&utm_medium=readme&utm_campaign=black-friday-2026

**Do credits expire?** No.

## License

Example code: MIT. See [LICENSE](LICENSE).

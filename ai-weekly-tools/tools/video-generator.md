# Google AI Studio VO3.1 -- Free Video Generation Guide

Generate AI videos for free using Google's Veo 3.1 (VO3.1) model through AI Studio.

---

## Access

1. Go to **https://aistudio.google.com**
2. Sign in with your Google account
3. Navigate to the video generation section
4. Select **Veo 3.1** (or VO3.1) as the model
5. No API key required for basic free-tier usage

---

## How It Works

- **Input**: Text prompt describing the video you want
- **Output**: Short video clip (typically 4-8 seconds)
- **Quality**: Surprisingly good -- coherent motion, decent lighting, recognizable subjects
- **Cost**: Free tier available (with daily generation limits)
- **Processing time**: Usually 1-3 minutes per video

---

## Prompt Structure

### Basic format:
```
[Subject] + [Action] + [Setting] + [Style/Mood] + [Camera]
```

### Examples:

**Simple:**
```
A golden retriever running through a field of wildflowers on a sunny day
```

**Detailed:**
```
A woman in a red dress walking down a rain-soaked city street at night,
neon signs reflecting in puddles, cinematic lighting, slow motion,
shot on 35mm film
```

**Product-style:**
```
A sleek black smartphone rotating slowly on a white surface,
soft studio lighting, product photography style,
shallow depth of field
```

**Abstract:**
```
Liquid mercury flowing and morphing into geometric shapes,
dark background, dramatic top lighting, macro lens,
smooth continuous motion
```

---

## Prompting Best Practices

### Do:
- **Be specific about motion**: "walking slowly", "spinning clockwise", "camera panning left"
- **Describe lighting**: "golden hour", "neon-lit", "soft diffused light", "dramatic shadows"
- **Specify camera style**: "drone shot", "close-up", "tracking shot", "static wide angle"
- **Include mood/atmosphere**: "peaceful", "energetic", "mysterious", "warm"
- **Reference film styles**: "Wes Anderson aesthetic", "noir", "documentary style"
- **Mention time of day**: "sunset", "blue hour", "midday sun", "overcast"

### Don't:
- Don't write a paragraph -- keep it focused (2-4 sentences max)
- Don't request specific text/logos appearing in the video (AI video struggles with text)
- Don't expect exact lip-synced speech
- Don't request extremely long or complex action sequences
- Don't include violent, explicit, or prohibited content

---

## Use Cases

### Social Media Content
```
Smooth aerial drone shot flying over turquoise ocean waves
crashing on a white sand beach, sunrise, warm colors,
cinematic 4K quality
```

### Product Demos
```
Hands unboxing a premium tech gadget from a minimalist white box,
overhead camera angle, soft natural window light,
satisfying ASMR-style reveal
```

### Presentations / Slides
```
Abstract blue and purple particles flowing in a wave pattern,
dark background, futuristic tech aesthetic,
seamless looping motion, 4K
```

### Website Hero Backgrounds
```
Soft bokeh lights slowly moving and pulsing in warm gold tones,
dark background, out of focus, dreamy atmosphere,
suitable for website background loop
```

### Educational / Explainer
```
3D animation of Earth rotating slowly in space,
visible atmosphere glow, stars in background,
smooth continuous rotation, NASA-style visualization
```

### Artistic / Creative
```
Oil paint style animation of Van Gogh's Starry Night coming to life,
stars swirling, clouds moving, brushstrokes visible,
painterly texture, dreamy motion
```

---

## Workflow: From Prompt to Usable Video

1. **Write your prompt** using the structure above
2. **Generate** in AI Studio
3. **Review** the output -- does it match your intent?
4. **Iterate** -- modify the prompt and regenerate if needed
5. **Download** the video file
6. **Post-process** if needed:
   - Trim/crop in any video editor
   - Add text overlays
   - Adjust color grading
   - Loop for backgrounds
   - Add audio/music

### Recommended post-processing tools:
- **CapCut** (free, mobile + desktop) -- quick edits, text overlays
- **DaVinci Resolve** (free) -- professional color grading, effects
- **FFmpeg** (CLI) -- batch processing, format conversion, looping

### Make a seamless loop (FFmpeg):
```bash
ffmpeg -stream_loop 3 -i input.mp4 -c copy looped_output.mp4
```

### Convert to GIF for web:
```bash
ffmpeg -i input.mp4 -vf "fps=15,scale=480:-1" -loop 0 output.gif
```

---

## Quality Comparison

| Feature | VO3.1 (Google) | Sora (OpenAI) | Runway Gen-3 | Pika |
|---------|---------------|---------------|---------------|------|
| Price | Free tier | Paid | Paid ($12+/mo) | Free tier |
| Length | 4-8 sec | Up to 60 sec | 4-16 sec | 3-4 sec |
| Quality | Good | Excellent | Very good | Good |
| Speed | 1-3 min | Varies | 1-2 min | ~1 min |
| Realism | Solid | Best-in-class | Strong | Decent |
| Text rendering | Poor | Better | Poor | Poor |
| Availability | Open (Google acct) | ChatGPT Plus | Subscription | Open |

**Bottom line:** VO3.1 is the best free option available. For hobby projects, social media, and prototyping, it is more than sufficient. For professional/commercial work requiring longer clips or highest fidelity, paid tools may still edge ahead.

---

## Limitations

- **Length**: Clips are short (4-8 seconds typically)
- **Text in video**: AI video models still struggle to render readable text
- **Faces**: May have artifacts or uncanny quality on human faces
- **Hands/fingers**: Can have anatomical issues (common across all AI video models)
- **Consistency**: Multiple generations of the same prompt will produce different results
- **Daily limits**: Free tier has generation quotas -- check current limits in AI Studio
- **No audio**: Generated videos are silent -- add audio in post-production

---

## Tips for IX Ruby / Business Use

For IX Ruby content and business applications:

### Client presentations:
```
Modern office space with large windows, morning light streaming in,
minimalist desk with laptop, plant, and coffee cup,
slow camera push-in, professional corporate aesthetic
```

### Website backgrounds:
```
Abstract gradient mesh slowly morphing between deep purple and teal,
smooth organic motion, dark backdrop,
subtle particles floating, suitable for dark-theme website
```

### Social proof / testimonials:
```
Happy diverse team of professionals collaborating around a table,
natural office lighting, warm tones, candid documentary style,
camera slowly moving around the group
```

Generate multiple variations and pick the best one. At zero cost for the free tier, iteration is the strategy.

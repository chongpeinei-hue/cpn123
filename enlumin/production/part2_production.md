# Part 2, The Light Is Born: Dreamina prompts (34 s)

Story and dialogue: `../prompts/30s/part2_30s.md`.

**How it works:** for each shot, first make the **image** (Dreamina AI Image, 9:16), using the avatar frames as references, then turn it into video with **image-to-video** and the short **motion prompt**. When there's a picture, the motion prompt only says what moves.

**References:** A = Santubong frame, B = Sejinjang frame, C = Enlumin frame (from `../prompts/character_avatars.md`). If your Dreamina version takes only one reference per image, use the one for the character closest to the camera.

| Shot | Time in the edit | Generate | Trim to |
|---|---|---|---|
| 1a | 0–6 s | 10 s video | 6 s |
| 1b | 6–14 s | 10 s video | 8 s |
| 2 | 14–24 s | 10 s video | 10 s |
| 3a | 24–29 s | 5 s video | 5 s |
| 3b | 29–34 s | 5 s video | 5 s |

---

## Shot 1a: the sisters at sunrise (references A and B)

**Image:**

```
Vertical 9:16. Sunrise over the sea at Santubong. On the wooden veranda of a kampung house on stilts, two princess sisters work side by side, laughing together. Left: Puteri Santubong, tall, slender, very long straight black hair with silver threads, teal and indigo baju kurung, seated at a wooden songket loom. Right: Puteri Sejinjang, sturdy, sun-browned, messy bun with a crown of river stones, gold and terracotta baju kurung, holding a tall wooden pestle over a wooden mortar of rice. In the sky behind them, the sunrise light spreads across the clouds in the shape of a calm vast king's face with a crown of light rays. Warm gold light. Stylized 3D animated feature film look, ancient Borneo, no modern objects.
```

**Motion (10 s):**

```
The sisters laugh as they work: the loom beater taps, the pestle thuds down into the rice. The king's face in the clouds slowly glows brighter; both sisters stop and look up, amazed. Slow push-in.
```

## Shot 1b: the blessing arrives (reference C)

Make two images: the **start** (the seed of light) and the **end** (Enlumin standing). Then use Dreamina's **first and last frame** option if your version has it, so the face at the end matches your Enlumin.

**Start image:**

```
Vertical 9:16. Golden sunrise over clear green shallow sea at Santubong, the mountain shaped like a sleeping woman in the distance. A single bright ray of sunlight comes down from the clouds and touches the water, where a small glowing gold seed of light floats with a thin crack across it. Stylized 3D animated feature film look, ancient Borneo, no modern objects.
```

**End image** (reference C):

```
Vertical 9:16. The same young woman as the reference image, Enlumin, standing knee-deep in clear green shallow sea at golden sunrise, waving one hand hello, wide curious eyes, open delighted smile, round tortoiseshell glasses, big curly dark brown bun, mustard-yellow coat over a white top, silver two-pronged headband with an arc of bright blue lightning. Soft gold sparkles drifting around her. The mountain shaped like a sleeping woman in the distance. Stylized 3D animated feature film look, ancient Borneo setting.
```

**Motion (10 s):**

```
The ray of sunlight folds down into the glowing seed. The seed cracks open in a soft burst of gold light, and a young woman rises out of the light, stands up in the shallow water, blinks, and waves. Slow push-in.
```

**No first-and-last-frame option?** Use only the end image as the first frame, with this motion prompt: `A soft burst of gold light fades away around her; she blinks at everything for the first time, looks down at the water, then up, and waves happily. Slow push-in.`

## Shot 2: they remember the Mandate (references A, B and C)

**Image:**

```
Vertical 9:16. Morning on a black rock by the sea. Three figures sit side by side. Left: Puteri Santubong, tall, slender, very long straight black hair with silver threads, teal and indigo baju kurung. Centre: Enlumin, a young woman with round tortoiseshell glasses, big curly dark brown bun, mustard-yellow coat, silver two-pronged headband with a glowing blue lightning arc. Right: Puteri Sejinjang, sturdy, sun-browned, messy bun with a crown of river stones, gold and terracotta baju kurung. Warm sea light. Stylized 3D animated feature film look, ancient Borneo setting.
```

**Motion (10 s):**

```
The lightning arc on the middle woman's headband brightens and gold light washes over the sisters' faces. Golden mist swirls around them, showing a palace of clouds and a king on a sunrise throne. The sisters' eyes widen, then they hug, laughing, almost slipping off the rock.
```

## Shot 3a: Enlumin sees (reference C)

**Image:**

```
Vertical 9:16. Close-up of the same young woman as the reference image, Enlumin, standing at the water's edge looking down, round tortoiseshell glasses, big curly dark brown bun, mustard-yellow coat, silver two-pronged headband with a violet lightning arc. In the calm water at her feet, a reflection that is not hers: a carved wooden river boat carrying a handsome young prince in a gold headcloth, a thin wisp of purple smoke curling above him. Stylized 3D animated feature film look, ancient Borneo setting.
```

**Motion (5 s):**

```
Her smile fades and her eyes go distant; the lightning arc on her headband flickers from blue to violet. The reflection in the water ripples, and the prince's boat in it slowly drifts forward.
```

## Shot 3b: the sisters laugh (references A, B and C)

**Image:**

```
Vertical 9:16. A golden beach in the morning. Two princess sisters with arms linked, laughing loudly: Puteri Santubong, tall, slender, very long straight black hair with silver threads, teal baju kurung; Puteri Sejinjang, sturdy, sun-browned, messy bun with a crown of river stones, gold baju kurung. Beside them, a young woman in round tortoiseshell glasses and a mustard-yellow coat smiles uncertainly. Behind them, the wide river mouth; far away, under a cloud with a faint purple glow, a small boat glints gold. Stylized 3D animated feature film look, ancient Borneo setting.
```

**Motion (5 s):**

```
The sisters laugh and shake their heads; the young woman beside them smiles uncertainly. The camera slowly tilts up past them to the river mouth, where a small boat glints gold under a faint purple cloud.
```

---

## Checklist

- [ ] Each sister has her colours and prop (Santubong: teal, loom or belidak; Sejinjang: gold, pestle).
- [ ] Enlumin keeps her glasses, yellow coat and headband in every shot.
- [ ] The headband arc is blue in shots 1b and 2, and violet in 3a.
- [ ] No text or modern objects in the pictures.
- [ ] Then edit in CapCut with the dialogue and sound from `../prompts/30s/part2_30s.md`.

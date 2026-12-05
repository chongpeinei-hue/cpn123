# ENLUMIN: production plan and craft guide

Read this before generating any clip. It covers the format, the visual rules that keep six parts looking like one film, the character keys, how each Dreamina prompt is built, and the order to make things in.

---

## 1. Format

| | |
|---|---|
| Series | 6 parts, one 40-second vertical video each |
| Each part | **30 s version:** 3 clips × 10 seconds (`../prompts/30s/`). **40 s version:** 4 clips × 10 seconds (`../prompts/dreamina_partN_4clips.md`). Generated in Dreamina, assembled in CapCut |
| Total | 30 s version: 18 clips, 3 minutes. 40 s version: 24 clips, 4 minutes |
| Aspect | 9:16, export 1080 × 1920 |
| Voice | Added in CapCut after the pictures are done (narrator, dialogue) |
| End card | Every part: *Understand the place. Understand yourself. Enlumin.* |

**Spoken-word budget:** at most about 22 words per 10-second clip, so about 60 words for a 30-second part (about 2.5 words a second, with room to breathe). Every clip script in this folder keeps to it.

**Halves:** when a clip has two locations, it is split into **a** and **b**, two 5-second generations cut together. Dreamina handles one place and one action well, and two places badly.

---

## 2. The story arc on one page

| Part | Title | What changes | Energy moment |
|---|---|---|---|
| 1 | The Light That Fell | The Mandate is given; Bayang's storm makes the light fall past the wonders to Santubong | The fall becomes heat, the heat moves the river |
| 2 | The Light Is Born | Before Serapi comes, the sisters live happily together; at sunrise the King sends Enlumin as a blessing; she makes them remember the Mandate and warns that jealousy will come with a prince; they laugh it off | Sunrise becomes Enlumin; light wakes memory |
| 3 | The Storm | Bayang whispers; Serapi proposes; the sisters fight; Enlumin is hurt and distorted | Light becomes thunder, wind and rain |
| 4 | The Cost | The sisters find Enlumin hurt and the village dark; the stone and ripples; the four teacups | Anger becomes guilt, guilt can become repair |
| 5 | Santubong's Side | The old wound; Bayang has no power over a light without memory; envy turned to admiration | Envy becomes admiration |
| 6 | The Light Returns | The King comes to judge; Enlumin sees the love that remains; Dayang testifies; the light is relit | Thread → fire → ash → rice |

**The core principle in every part:** energy is never created or destroyed, only changed. Each part shows one transformation on screen, and that shot gets the boldest sound and light.

---

## 3. Visual bible

### Colour arc

The colour tells the story even with the sound off.

| Part | Mood | Palette | Light |
|---|---|---|---|
| 1 | Wonder, then falling | Night indigo, starlight silver, spark gold | Moonlight and one point of gold |
| 2 | Harmony | Sea teal, sun gold, padi green | Warm morning sun, soft and even |
| 3 | Conflict | Bruised purple, storm green, lightning white | Harsh, flickering; Santubong side cool, Sejinjang side warm |
| 4 | Grief | Ash grey, mud brown, one amber lamp | Flat grey daylight; only the lamp is warm |
| 5 | Clarity | Dawn rose, mist white, fading purple | Low sunrise, mist burning off |
| 6 | Return | Gold, violet and blue, then city lights | Light from above, then dusk into night |

### Camera language

| When | Camera |
|---|---|
| Harmony (Parts 2, 6 ending) | Slow push-ins, eye level, steady |
| Bayang is present | She sits at the edge of frame or in reflections; slow creep toward faces |
| Conflict (Part 3) | Handheld shake, low angles, fast whip pans |
| Consequence (Part 4) | Wide and still, high angles looking down on the damage |
| Myth moments (cleft, islands, the King) | Very wide, the characters tiny, the land huge |

### Motifs to repeat

| Motif | First appears | Returns |
|---|---|---|
| One deep gong | Part 1 opening | Every part's final second |
| The mountain shaped like a sleeping woman | Part 1 landing | Behind the sisters in every part; cleft from Part 3 on |
| The two-rivers cloth on the loom | Part 2 | Torn in Part 5, crooked and hung over the market in Part 6 |
| A stone and its ripples | Part 4 | Echoed as rings of light in Part 6 |
| A purple wisp | Part 1 storm | At someone's ear in Part 3; small and thin in Parts 5 and 6 |
| The sape melody | Part 2 | Returns when Enlumin's light reveals the love in Part 6 |

### Enlumin's states

Enlumin is a young woman in round glasses and a mustard-yellow coat, with a silver two-pronged headband. The lightning arc between the prongs is her life force: its colour and strength show how she is. Her glasses, coat and headband are the only modern-looking things in the old world, on purpose: she is knowledge from outside time.

| State | Look | Movement |
|---|---|---|
| Folded (Part 1) | A tiny gold spark in the hornbill's basket | Falls, drifts, rests; then bursts up as a column of light |
| Healthy (Part 2) | Bright blue arc, wide-eyed, smiling, waving | Curious, bouncy, looks at everything as if for the first time |
| Distorted (Part 3) | The arc explodes into jagged white and violet lightning | Arms flung wide, hair blown loose, lightning pouring from her into the clouds |
| Hurt (Part 4) | Arc a faint grey flicker, glasses cracked, coat muddy | Lies dazed, sits only with help |
| Folded again (Part 5) | Too weak to hold her shape: a faint spark in Grandfather Lin's porcelain bowl | Off screen |
| Relit (Part 6) | The spark unfolds into her, dim; then the arc blazes blue, violet, gold | Stands, smiles, light spreads from her |

---

## 4. Character keys

Dreamina does not remember earlier clips, so each prompt repeats the key of every character in it. Copy them exactly. Full avatar prompts are in `../prompts/character_avatars.md`, and the locked reference images for Santubong, Sejinjang and Enlumin are in `../references/`.

| Character | Key to paste |
|---|---|
| Santubong | tall, slender, very long straight black hair with silver threads, teal and indigo baju kurung, silver wave-pattern songket |
| Sejinjang | sturdy, broad-shouldered, sun-browned, messy bun with a crown of river stones, gold and terracotta baju kurung, green songket |
| Enlumin | a cheerful young woman with wide curious eyes behind round tortoiseshell glasses, dark brown hair in a big curly bun, a mustard-yellow coat over a white top, and a thin silver headband with two prongs and an arc of blue lightning crackling between them |
| Bayang | a woman-shaped figure of purple dusk smoke, long hair drifting without wind, eyes like two small mirrors |
| Prince Serapi | a handsome young Borneo hill prince, gold headcloth, dark red songket, easy charming smile |
| Grandfather Lin | an old Chinese junk trader, thin white beard, faded indigo cotton jacket, kind deep-lined eyes |
| Dayang | a small Malay fisherman's daughter about seven years old, short black hair, faded blue sarong |
| The King of Kayangan | a giant king formed of cloud and sunrise light, a crown of light rays, a calm vast face |
| The hornbill | a rhinoceros hornbill, black and white feathers, red-orange casque |

---

## 5. How a prompt is built

Every prompt follows the same order, because video models give most weight to what comes first:

1. **Camera and shot:** "Slow push-in, medium shot", "Very wide aerial shot".
2. **Who:** the character keys.
3. **The one action:** a single verb chain, said plainly.
4. **Where:** the place, in a few concrete nouns.
5. **Light and colour:** from the colour arc above.
6. **Style tail** (same every time): `stylized 3D animated film look, cinematic lighting, ancient Borneo, no modern objects, vertical 9:16`. In clips with Enlumin, write `ancient Borneo setting` instead of `no modern objects`, or the model may remove her glasses and coat.

Rules of thumb:

- **About 60 to 120 words.** Shorter prompts drift off-model; longer ones lose the action.
- **Describe what the camera sees, never what a character thinks.** Write "her eyes widen and she grips the pestle", not "she feels jealous".
- **No words in the picture.** Add every title and caption in CapCut. Models misspell text.
- **Fight scenes stay mythic.** Show the swing and the land splitting, not the impact on a body. Write "stylized fantasy, no blood".
- **The Bern clerk is seen from behind,** a silhouette at a window, so no real person's face is generated.

---

## 6. Sound and voice plan

| Layer | Plan |
|---|---|
| Narrator | One warm, unhurried older voice, the same for all six parts |
| Enlumin | Bright, childlike, curious; never sad, even when hurt (she doesn't remember being hurt) |
| Santubong | Low, measured, few words |
| Sejinjang | Quick, loud, warm; laughs on her lines in Part 2 |
| Bayang | Close-mic whisper, slightly doubled |
| The King | Very deep, slow, with a slight echo |
| Music | Sape for the sisters; choir for Kayangan; kompang drums for joy; heartbeat drum for conflict |
| Signature | One gong at the open and close of every part |

---

## 7. Workflow

| Step | Tool | Output |
|---|---|---|
| 1. Avatars | Dreamina image generation | Santubong, Sejinjang and Enlumin are locked (`../references/`); make vertical 9:16 versions, then Bayang, Lin, Dayang, Serapi and the King |
| 2. Keyframes | Dreamina image generation, using the avatar as reference | One first-frame image per clip (or per half) |
| 3. Video | Dreamina image-to-video, 9:16, 10 s (or 5 s for halves) | 2 to 4 versions per clip; keep the best |
| 4. Continuity | Last frame of one clip becomes the first frame of the next where the scene continues | Smooth cuts |
| 5. Edit | CapCut | Voice, captions, music, sound effects, on-screen text, end card |
| 6. Check | Watch on a phone with the sound off, then on | The story reads without sound; every line is clear with sound |

### Schedule (one part a day)

| Day | Work |
|---|---|
| 1 | Avatars for all characters; lock the two sisters and Enlumin |
| 2 | Part 1 |
| 3 | Part 2 |
| 4 | Part 3 |
| 5 | Part 4 |
| 6 | Part 5 |
| 7 | Part 6, then watch all six in a row for continuity |

---

## 8. The 18-clip map (30 s version)

| Part | Clip 1 (0–10 s) | Clip 2 (10–20 s) | Clip 3 (20–30 s) |
|---|---|---|---|
| 1 | The King gives the light | The storm and the fall (a: Bayang, b: the wonders) | The river carries it home |
| 2 | The sunrise speaks (a: the sisters at sunrise, b: the blessing arrives) | They remember the Mandate | The warning (a: Enlumin sees, b: the sisters laugh) |
| 3 | The whisper (a: the proposal, b: the wisp between them) | The fight (a: face-off, b: cleft and islands) | Enlumin is distorted |
| 4 | "I believe you." (a: morning after, b: both hold the light) | The cost (a: Dayang, b: the ripples) | The four teacups |
| 5 | The torn cloth (a: loom, b: memory) | Who told you? (a: realisation, b: Bayang on Satang) | Envy becomes admiration (a: Serapi leaves, b: hands joined) |
| 6 | The King descends | "But I can see now." (a: the light sees, b: Dayang speaks) | Nothing was lost (a: relit, b: Kuching) |

Clip scripts: `../prompts/30s/part1_30s.md` to `part6_30s.md`. Each file ends with what was cut from the 40 s version.

## 8b. The 24-clip map (40 s version)

| Part | Clip 1 (0–10 s) | Clip 2 (10–20 s) | Clip 3 (20–30 s) | Clip 4 (30–40 s) |
|---|---|---|---|---|
| 1 | The King gives the light | Bayang's storm | The fall past the wonders (a: wonders, b: the clerk's window) | The river carries it home; the light rises at Santubong |
| 2 | The light is born | Finding Enlumin | They remember the Mandate | The city that could be |
| 3 | "Marry me. Both of you." | The whispers (a: padi field, b: loom) | The fight (a: face-off, b: cleft and islands) | Enlumin is distorted |
| 4 | The morning after | "I don't remember. But I believe you." | The cost (a: Dayang in the dark, b: the stone and ripples) | The four teacups |
| 5 | The torn cloth (a: loom, b: the memory) | "Who told you?" | On Satang (a: Bayang, b: Serapi) | Envy becomes admiration |
| 6 | The King descends | "But I can see now." | Dayang remembers | Nothing was lost (a: relit, b: Kuching) |

Clip scripts: `../prompts/dreamina_part1_4clips.md` to `../prompts/dreamina_part6_4clips.md`.

---

## 9. Quality checklist for each part

- [ ] The two sisters can be told apart in any 2-second frame (build, hair, colours, prop).
- [ ] Enlumin's colour matches her state for this part.
- [ ] The energy moment is the most striking shot.
- [ ] No modern objects, no text generated inside the picture.
- [ ] Spoken words fit: about 22 or fewer per clip.
- [ ] The part opens and closes with the gong and ends on the end card.
- [ ] The caption and hashtags from `../scripts40/part_N.md` are used when posting.

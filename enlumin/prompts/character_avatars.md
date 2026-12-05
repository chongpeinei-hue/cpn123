# Character avatar prompts

## Locked reference images

| Character | Image | Use it for |
|---|---|---|
| Puteri Santubong | `../references/santubong.jpg` | First frame and character reference in every clip with her |
| Puteri Sejinjang | `../references/sejinjang.jpg` | First frame and character reference in every clip with her |
| Enlumin | `../references/enlumin.jpg` | Character reference; regenerate once in the film style (see below) |

The sisters' images are 16:9. For the 9:16 videos, make a vertical version of each first: regenerate with the same image as reference and "vertical 9:16, full body", or extend the canvas upward and downward. A 16:9 first frame gives a 16:9 video.

---

## Puteri Santubong and Puteri Sejinjang

These prompts work with most text-to-image models. Use the same **style block** for every image, so the two sisters look like they belong in the same film.

## Design principle: two opposite silhouettes

| | Puteri Santubong | Puteri Sejinjang |
|---|---|---|
| Element | Water (yin) | Earth (yang) |
| Build | Tall, slender, still | Shorter, sturdy, broad-shouldered, always moving |
| Face | Calm, composed, small closed smile, eyes looking down | Mid-laugh, head tilted back, eyes crinkled |
| Hair | Very long, straight, loose, with silver threads | Thick, pinned up in a loose messy bun, with a crown of river stones |
| Colours | Sea teal, indigo, moonlight silver | Sun gold, terracotta, padi green |
| Prop | Wooden *belidak* (weaving beater), loose threads | Tall wooden *antan* (rice pestle), *lesung* (mortar) of rice |
| Skin | Light-medium warm brown | Deeper sun-browned |

In the reference image, the sisters have the same build and similar faces, so they're hard to tell apart. Opposite silhouettes fix that.

---

## Style block (add to every prompt)

```
stylized 3D animated feature film look, soft subsurface skin, expressive large eyes, detailed fabric texture, painterly cinematic lighting, Sarawak Malay culture, Borneo, ancient era, shallow depth of field, vertical 9:16
```

## Puteri Santubong

```
Puteri Santubong, a celestial Sarawak Malay princess in her early twenties, the elder sister. Tall and slender, calm and composed, gentle almond eyes looking down thoughtfully, a small closed-lip smile of quiet pride. Very long straight black hair falling to her waist, threaded with fine strands of silver that catch the light, one carved silver hairpin. Wearing a deep teal and indigo baju kurung with a long songket sarong woven with flowing wave patterns in silver thread, and a sheer selayah veil edged with gold kelingkan embroidery draped over one shoulder. Thin silver bangles. Holding a carved wooden belidak weaving beater across her lap, a few loose silver threads around her fingers. Sitting beside a wooden songket loom on a kampung veranda at dawn, the mist-covered profile of Mount Santubong, shaped like a sleeping woman, behind her. Colours: sea teal, indigo, moonlight silver. Mood: patient as deep water, dignified, still.
```

## Puteri Sejinjang

```
Puteri Sejinjang, a celestial Sarawak Malay princess in her early twenties, the younger sister. Shorter and sturdy, broad-shouldered and strong, warm sun-browned skin, round cheerful face caught mid-laugh with her head tilted back and eyes crinkled, a little rice dust on one cheek. Thick black hair pinned up in a loose, slightly messy bun, crowned with a circlet of polished river stones set in gold. Wearing a sun-gold and terracotta baju kurung with the sleeves pushed up to the elbows, a songket sarong in padi green and gold with rice-stalk motifs, a gold pending belt buckle, and stacked gold bangles with grains of rice caught in them. Resting a tall, heavy wooden antan rice pestle on her shoulder, a wooden lesung mortar full of golden rice at her feet. Standing at the edge of a flooded padi field at golden hour, the water reflecting the sky. Colours: sun gold, terracotta, padi green. Mood: warm as sun-baked earth, loud, generous, playful.
```

## The two sisters together (in the boat, like the reference)

```
Two celestial Sarawak Malay princess sisters sitting side by side in a weathered wooden perahu boat on the South China Sea at sunset, purple and gold sky, sun low on the water. On the left, Puteri Santubong: tall and slender, very long straight black hair with silver threads, deep teal and indigo baju kurung and wave-pattern songket, sheer selayah veil with gold kelingkan embroidery, a calm small smile, holding a simple bamboo hand line. On the right, Puteri Sejinjang: sturdy and broad-shouldered, sun-browned, black hair in a messy bun with a crown of river stones, sun-gold and terracotta baju kurung with sleeves pushed up, padi-green songket, laughing loudly with her head thrown back, gripping a bamboo hand line that has just gone taut. They are clearly sisters with the same eyes, but opposite in build and mood.
```

## Negative prompt

```
modern clothing, western ball gown, tiara, modern fishing reel, carbon fishing rod, plastic skin, identical faces, same body type, extra fingers, distorted hands, text, watermark, logo
```

## Tips for keeping them consistent

- **Fix the face first.** Generate each sister alone until you like her, then use that image as a character or image reference for every later shot.
- **Keep the colour code.** Santubong is always teal, indigo and silver; Sejinjang is always gold, terracotta and green. In the storm scenes, make one side of the frame cool and the other warm.
- **Keep the props.** Show the belidak or loose thread with Santubong and the antan or rice with Sejinjang, so viewers can tell them apart in a 2-second shot.
- **Avoid modern objects.** The fishing reels in the reference image are modern. Use bamboo hand lines or a woven fish trap.
- **For video,** generate the avatar image first and use image-to-video, so the face stays the same across shots.

---

## Supporting cast

Add the same style block to each prompt.

### Enlumin

Locked reference: `../references/enlumin.jpg`. Regenerate it once with this prompt, using that image as the character reference, so she matches the sisters' film look and gets a warm background instead of purple (purple belongs to Bayang).

```
Enlumin, a cheerful young woman, wide curious brown eyes behind round tortoiseshell glasses, an open delighted smile, dark brown hair in a big curly bun, a mustard-yellow coat over a white top, a thin silver headband with two prongs and an arc of bright blue lightning crackling between them. Waving one hand hello. Standing knee-deep in clear shallow sea at Santubong beach at golden morning, the mountain shaped like a sleeping woman behind her, warm gold light on her face. Innocent, newborn, curious about everything. Stylized 3D animated feature film look, cinematic lighting, vertical 9:16.
```

### Bayang

```
Bayang, a woman-shaped figure made entirely of purple dusk smoke, slender and elegant, long hair drifting upward as if underwater though there is no wind, her eyes two small round mirrors that reflect whoever looks at her. Half-dissolved at the edges, curling around the edge of a storm cloud at twilight. Quiet, intimate, unsettling rather than monstrous. Colours: violet, plum, dusk grey.
```

### Prince Serapi

```
Prince Serapi, a handsome young Borneo hill prince in his twenties, an easy charming smile, confident posture. Gold headcloth (tengkolok), dark red songket jacket with gold thread, a sash with a carved wooden-hilted keris. Standing on the veranda of a hilltop longhouse with misty jungle hills behind him at golden hour. Mood: generous, admired, never refused.
```

### Grandfather Lin

```
Grandfather Lin, an old Chinese junk trader in his seventies, thin white beard, deep laugh lines, kind patient eyes, hair tied in a small knot. Faded indigo cotton jacket and loose trousers. Sitting on a crate of blue-and-white porcelain bowls beside a moored wooden junk with red sails at a Borneo river mouth, holding a small white porcelain bowl in both hands. Mood: calm, wise, remembers everything.
```

### Dayang

```
Dayang, a small Malay fisherman's daughter about seven years old, short black hair, big round eyes, a faded blue sarong and bare feet. Standing on the wooden steps of a stilt house at the river mouth at dusk, holding a small woven fish basket, glancing nervously at the darkening sky. Mood: shy and afraid of the dark, but brave when it matters.
```

### The King of Kayangan

```
The King of Kayangan, a giant king formed of cloud and sunrise light filling the sky, a crown of radiating light rays, a long beard of mist, a calm vast face, seated on a throne of morning cloud above a palace with pillars of light. Majestic, stern but loving. Colours: dawn gold, pearl white, pale rose.
```

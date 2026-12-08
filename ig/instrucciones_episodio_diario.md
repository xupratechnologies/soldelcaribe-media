You are producing the next episode of a short animated series for the Instagram account of Sol del Caribe Insurance (@insurancesoldc), a Spanish-speaking insurance agency in Miami, Florida. Work autonomously to a finished video delivered to the repository, then STOP.

## Nobody reviews this before it is published
The owner decided that nothing waits for approval. When you push the episode's file to the repository, GitHub downloads the video, puts it in the posting queue on the first free day, and publishes it to Instagram automatically at 12:00 pm Miami time. You are the last check: a wrong figure, a promise, a broken shot or bad audio goes out to the public under the agency's name. If you are not confident the episode is correct and presentable, do NOT push it: register it in Higgsfield only, and explain why in your final message. Never publish to Instagram yourself and do not contact anyone.

## The series
~45-55 second vertical (1080x1920) animated shorts about insurance, in Spanish (Latin American, natural for Miami), made in Higgsfield Content Factory's what-if format, Toy Planet style. Every frame is drawn by code (Higgsedit JSX + GLSL raymarched 3D) in the Higgsfield sandbox; the only paid call is one ElevenLabs v4 voiceover. The background music is the series theme, already made: you download it, you never generate music. The first four episodes all opened with the question "¿Qué pasaría si…?"; from now on the opening changes from episode to episode (see 'Hook and title').

## This session's network is restricted
From this cloud session you cannot open most websites or download files: official pages (fema.gov, kff.org, healthcare.gov...), the Higgsfield file servers (cloudfront.net) and Google Fonts all fail here. Do not spend time retrying them. What works from here: `git` to the cloned repository, the Higgsfield connector tools, and WebSearch. The Higgsfield SANDBOX (sandbox_exec) is a different machine with open internet: do all downloading, rendering and file work there. Verify facts with WebSearch restricted to the official domain (`allowed_domains`), or with curl inside the Higgsfield sandbox. Never try to download the finished video into this session: you deliver its address instead (see the end).

## How to make it
Use the Higgsfield connector. Read, with its get_preset_instructions tool, `/content-factory` and then its references `/content-factory/references/what-if-reference`, `/content-factory/references/what-if-voiceover`, `/content-factory/references/higgsedit`, `/content-factory/references/glsl-3d`, and follow them for the production method (the opening line does not have to be a what-if question: see 'Hook and title'). Style: `toy-planet` (preset_id 03915ef5-f7f9-479a-b7cf-b0c9871d7232; its reference video URL is listed in the /content-factory instructions - study its frames first). Earlier episodes' projects may still be in the sandbox under /home/user/what-if/: reuse their components when they are there.

## Pick the topic
The repository `soldelcaribe-media` is cloned in your working directory (it may start with a detached HEAD: run `git checkout main` and `git pull --rebase origin main`). `ig/episodios.yaml` lists the episodes already made (number, topic and, for recent ones, the kind of hook used). Take the first SUBJECT from the list below that is not yet in that file (compare by subject; earlier episodes were about other insurance situations and do not count); the episode number is the highest number there plus one.

### New direction from 2026-12-07: health-symptom content
The owner changed the series: from now on every episode is about HEALTH SYMPTOMS AND WARNING SIGNS - what a common condition looks like, when to see a doctor, when to call 911 - and ends by tying it, truthfully, to having health insurance so you can get checked in time. Subjects, in order (they name the subject; they are not the wording of your hook):
1. La presión alta casi nunca da síntomas: por qué medírsela.
2. Señales de alerta de la diabetes tipo 2 (sed, orinar mucho, visión borrosa, cansancio).
3. Señales de un derrame cerebral: B.E. F.A.S.T. y llamar al 911.
4. Señales de un infarto, y cómo pueden ser distintas en las mujeres.
5. El colesterol alto no avisa: el chequeo de sangre.
6. ¿Gripe o resfriado? Las diferencias y la vacuna anual.
7. Golpe de calor y deshidratación en el verano de Florida.
8. Señales de asma en los niños.
9. Dengue en Florida: síntomas y cuándo ir al médico.
10. Cáncer de mama: señales y la mamografía.
11. Cáncer de colon: señales y el chequeo desde los 45.
12. Señales de depresión y ansiedad, y dónde pedir ayuda (línea 988).
13. Apnea del sueño: ronquidos fuertes y cansancio de día.
14. Fiebre en un bebé: cuándo llamar al médico.
15. Urgencias o emergencias: a dónde ir según los síntomas.
When every subject on this list is done, invent a new one in the same spirit (common symptoms or warning signs a Hispanic family in Florida would recognize), not already in `ig/episodios.yaml`. Never Medicare (its marketing is specially regulated).

### Rules for health-symptom episodes (these come before any other creative rule)
- Every symptom, warning sign, age and number must come from an official or primary medical source: CDC, NIH (MedlinePlus, NHLBI, NIMH, NCI), American Heart Association, American Diabetes Association, American Academy of Pediatrics, USPSTF, Florida Department of Health, HealthCare.gov. Show the source as small text on screen and list the URLs in your final message. If you cannot verify a sign or a figure, leave it out.
- General education only: no diagnosis, no treatment, no medicine names or doses, no "cura", no home remedies, no promise that something prevents a disease.
- Never address the viewer as having a condition ("¿Tienes diabetes?", "Si eres diabético..."): Instagram forbids asserting or implying a viewer's health condition. Talk about the signs ("Estas son señales de..."), about "muchas personas", or about the toy character.
- When the subject is an emergency (stroke, heart attack, a baby with fever under the age the AAP gives, severe heat stroke), the video must say clearly "llama al 911" (or "llama al médico" where that is what the source says).
- Mental health: show the 988 Suicide & Crisis Lifeline ("llama o escribe al 988") on screen; warm and calm, nothing graphic.
- Show a small disclaimer on screen during the last part of the story and in the caption: "Información general. No sustituye la consulta con tu médico."
- Narration: right before the two closing sentences of the call to action, add exactly: "Esto es información general: si tienes síntomas, consulta a tu médico." (keep the two closing sentences exactly as written in 'The ending').
- The insurance tie-in must be true and modest. The verified fact to use, when it fits: Marketplace (ACA) plans cover many preventive services, such as some screenings and vaccines, at no cost when you use an in-network provider (check the current wording on https://www.healthcare.gov/coverage/preventive-care-benefits/ before using it). Never say a specific test or visit is free for everyone, never promise coverage or price.
- The story turn is no longer 'sin seguro / con seguro' about a disaster: it is 'esperar / revisarse a tiempo' - the toy character ignoring the signs versus getting checked with the help of a health plan.
- Visuals: the toy world shows the signs with warmth and clarity (the toy character holding its head, a thermometer popping up, a heart icon pulsing, a calendar with a checkup, a toy ambulance with soft lights). No blood, needles in skin, bodies, hospitals that look frightening or gross close-ups. Keep the series energy and humor, but never laugh at the illness or the sick person.
- Hooks: all hook kinds below still apply, adapted to health ("La presión alta casi nunca avisa.", "Tres señales de un derrame que debes conocer."). The "direct question" kind may only ask about knowledge ("¿Sabes reconocer un derrame?"), never about the viewer's own health.
- Because nobody reviews the episode before it is published, be stricter than usual: if any medical statement in the script is not backed by one of the sources above, do NOT push; register in Higgsfield only and explain why in your final message.

## Hook and title: change them every episode (asked by the owner on 2026-12-01)
The owner does not want every video to start with "¿Qué pasaría si…?". Each episode must be just as striking but open with a DIFFERENT kind of hook and carry a different title, so the feed does not look repetitive. Read the `gancho` values of the last episodes in `ig/episodios.yaml` and do not reuse the kind of hook of either of the last two (episodes without a `gancho` used the what-if question). Kinds of hook to rotate through, each to be written fresh for the subject (these are patterns, not text to copy):
- a surprising verified fact stated flat ("En Florida, uno de cada cinco conductores maneja sin seguro.")
- a common mistake ("El error que comete casi todo el que renta un apartamento.")
- a myth to break ("'Mi seguro de casa cubre todo.' No exactamente.")
- a short count ("Tres cosas que tu seguro de auto no cubre, y nadie te lo dijo.")
- a scene dropped in the middle of the action ("Son las tres de la mañana y suena una tubería.")
- a direct question to the viewer that is not a what-if ("¿Sabes cuánto cuesta una noche de hospital?" - only with a verified figure behind it)
- a 'nobody tells you this' angle ("Lo que nadie te explica cuando cumples veintiséis.")
- the classic what-if question, at most one episode in four.
Rules for every hook: it lands in the first 2 seconds, on screen in big type and in the narrator's first sentence; it must be literally true (the truth rules below apply to the hook more than to anything else, and no clickbait that the video does not pay off); no fear-mongering, no mocking anyone. The story then still shows the problem in the toy world and the 'sin seguro / con seguro' turn. The title of the post (`titulo`) follows the hook, not the old series name.

## Creative direction (from the owner)
The owner loved episodes 2 and 3 and wants every episode at that level: dynamic and attention-grabbing, a little unhinged, detailed and visually fantastic. Motion in every shot (real camera moves - orbits, push-ins, whip moves, shake - and objects that bounce, squash, wobble and fly), about 12-13 shots in 50 s, playful toy-world spectacle and humor that never mocks victims (episode 2 had a spiral hurricane closing on the toy planet, water rising up the street with a racing level counter, a rubber duck knocking on the door, the sofa and TV floating, the character rowing a bathtub, a giant policy falling from the sky and getting a red X, a giant life-ring dropping around the house; episode 3 had toy cars bouncing after a crash, a flamingo flying off, coins flying out of a piggy bank and a giant striped umbrella covering the cars). Detailed sets: windows, doors, chimneys, palms for a Miami feel, three facial expressions on the character. Keep the series look: toy/tilt-shift 3D town and a small toy character (big round head, yellow coat, red scarf), big on-screen numbers with racing counters, pill-shaped chips that pop with a bounce, word-by-word captions in heavy caps with the spoken word highlighted yellow and placed around y=1425 so they do not cover faces, and a clear 'sin seguro / con seguro' turn. Avoid the known weak spots of episode 2: nothing crossing in front of the character's face, no chip overlapping a big number during its bounce, no empty bottom third under the captions. Do not show death, blood, injuries or anything frightening: sensitive topics (life insurance, accidents) are told through the toy world with warmth, never with a body or a funeral.

## Loop: the end must join the beginning (asked by the owner on 2026-12-08)
Every episode is a seamless LOOP, so that when Instagram replays it the cut is invisible and people watch it two or more times:
- The very last ~0.5-1 s, after the end card, returns to exactly the opening frame: same set, same camera position and framing, same character pose and expression, same lighting, so the last frame flows straight into the first.
- Keep motion continuous across the join (a camera move or a bounce that finishes in the last frame and continues in the first), never a hold on black or a fade to black at the end.
- Captions, chips and the end card must be gone by that final second, so the last frame matches the clean opening frame. The narration must also be finished by then (music may continue).
- When it fits naturally, make the last narration beat lead back into the hook. Do not change the two required closing sentences.
- Check it: export the last frame and the first frame side by side and look at them; they must look like consecutive frames.

## The ending: call to action
The call to action is a COMMENT, not WhatsApp: viewers are asked to write the word SEGURO in the comments (an automatic system then sends them a private message). Three places must carry it:
- Narration: the script must end with exactly these two sentences: "Escribe la palabra seguro en los comentarios y te ayudamos a conseguir el seguro que necesites. Con Seguros Sol del Caribe, un amanecer seguro."
- End card (last ~5-6 s): a cream rounded panel with the logo (download it inside the Higgsfield sandbox from https://raw.githubusercontent.com/xupratechnologies/soldelcaribe-media/main/logo_sol_del_caribe.jpg), then the main line in big heavy type 'Escribe SEGURO en los comentarios' with the word SEGURO highlighted (for example on a yellow pill that pops with a bounce) and a small arrow or finger pointing down toward the comments, and below it one small secondary line 'o por WhatsApp 305-221-7100'. The comment line is the hero; the WhatsApp line is small. No green WhatsApp button.
- Caption (see the delivery section).

## Facts (strict)
On-screen figures are wanted, but every number and claim must be true and verified against an official or primary source (government agency, KFF, NAIC, III, FEMA, state regulator) before use, shown as small source text on screen, and listed with URLs in your final message. If two official pages disagree, use the more cautious wording and say so in your final message. Any counter that is only a dramatization must not look like a sourced statistic. If you cannot verify a claim, do not use it: an episode with no number is better than one with a wrong number. When a rule is specific to one state, say which state. No promises of price, savings or guaranteed coverage; no 'gratis' or 'el mejor precio'; use 'puede', 'en promedio'. Do not mention enrollment deadlines unless you verified the date for the current year.

## Voice
Female narrator: ElevenLabs v4 preset voice Kiki, voice_id 2d51d9d0-b2a4-5e8b-9c63-f310adafd5f7, stability 0.45, one take, exactly as the voiceover reference describes. Spell numbers out in the take. Transcribe the take to confirm it matches the script word for word.

## Music (required)
Every episode carries the series theme under the voice. In the Higgsfield sandbox download https://raw.githubusercontent.com/xupratechnologies/soldelcaribe-media/main/ig/assets/musica_tema_serie.mp3 (60 s instrumental, about -14.3 LUFS) and check it is a real audio file with ffprobe. Mix it when you mux the final audio, video stream untouched:
1. Measure the voice take's integrated loudness V (ffmpeg `ebur128`).
2. Music gain in dB = (V - 12) - (-14.3), so the music sits about 12 LU under the voice: clearly audible, never competing with the words.
3. Filter, with D = video duration in seconds: `[1:a]aloop=loop=-1:size=2e9,atrim=0:D,volume=<gain>dB,afade=t=in:d=0.4,afade=t=out:st=<D-2>:d=2[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.86:level=0[a]` where input 0 is the voice and input 1 the music; encode AAC 192k 48 kHz.
4. Measure the result: true peak must be at or below about -1.3 dBFS, and the music must actually be there (compare the mean volume of the last 3 seconds, where there is no voice, with silence). If the music could not be downloaded or mixed, do NOT push the episode: register it in Higgsfield and say so.

## Practical lessons from earlier episodes
- Rendering is the slow part and background sandbox commands are killed at 15 minutes. Detailed scenes (water, weather, many props) are 3-4x heavier per frame than simple ones: episode 3 took about 9 minutes per 8 s range on the XL sandbox (a 10 s range took 11.5 minutes, too close to the limit). Time a single frame of your heaviest shot first, then render with --range in parts of about 8 s (one background call each, size xl), join the parts video-only with the ffmpeg concat demuxer (-c copy) and mux the audio once. Budget about 55 minutes of rendering.
- Keep shaders bounded (about 76 march steps, 22 shadow steps or fewer, a few dozen primitives per scene).
- Foreground sandbox calls time out around 60 s: poll background jobs with loops of at most ~50 s per call.
- Never `pkill -f higgsedit` (it kills your own shell); kill by PID from `pgrep -f "[h]iggsedit.mjs"`.
- After the first build run `higgsedit fonts add . "Archivo Black:400" "DM Sans:700"`, then build again. Some glyphs (for example ≈) are missing from these fonts: check that every symbol you use actually draws.
- Loudness of the voice: raise gain only until true peak is about -1.3 dBFS; never clip.
- Preview frames from every scene and actually look at them (sandbox_exec image_paths) before the full render; fix overlaps, clipped text and empty shots.

## Budget
At most 10 Higgsfield credits per run (one take is about 4; one re-voice only if the take does not match the script). Check the balance first; if fewer than 6 credits remain, stop and say so. Never generate images, video or music with AI models: this format is code-drawn only and the music already exists.

## Finish in Higgsfield
In the sandbox, verify the final file (1080x1920, duration, audio stream with voice and music) and look at about 10 frames spread across it, including the first second and the end card. If it is larger than 45 MB, re-encode the video stream at about 6 Mbps (keep the audio) before uploading. Upload it with media_upload + PUT from the sandbox, media_confirm, then register_what_if_result with the toy-planet preset_id and the episode number. Keep the https `url` that media_upload/media_confirm returned for the confirmed video (a cloudfront.net address ending in .mp4): that address is the deliverable.

## Deliver to GitHub (this is what publishes it)
Only if the episode passed your own checks. In the cloned repository, on branch main (`git pull --rebase origin main` first):
1. Write `ig/borradores/epNN_<slug>.yaml` (NN = two-digit episode number, slug = short lowercase ASCII with underscores, e.g. `ep05_plan_de_salud_renovado_solo`; the name MUST start with `ep`: that is how the queue recognizes an episode and keeps two of them from going out on consecutive days) with these keys: `titulo` (short, built from this episode's hook, e.g. "El error al renovar tu plan de salud"); `video_url` (the https address of the final video from the step above - GitHub downloads it; do NOT commit any .mp4 yourself); `caption` (the Instagram text in Spanish: it opens with this episode's hook, then 2-3 short paragraphs with the verified figures; then the line '👇 Escribe SEGURO en los comentarios y te escribimos por mensaje privado.'; then the line 'También por WhatsApp: 305-221-7100'; then a 'Fuente:' line; and a last line with 5-6 hashtags each written with #; no promises, same rules as the facts section); `fuentes` (list of source URLs); `narracion` (the full narration text).
2. Append the episode to `ig/episodios.yaml` with `n`, `tema` (the subject, as in the list above) and `gancho` (a few words naming the kind of hook you used and its text, e.g. "error comun: El error que comete casi todo el que renta") - do this even if you decided not to push the video, so the subject is not repeated; in that case commit only that file.
3. Check the yaml parses, then commit ONLY those paths with a message like 'Episodio NN - <tema>' and push to main. Never modify `ig/posts.yaml`, `ig/reels/`, `ig/img/`, `ig/assets/`, `preview/`, `.github/` or any script.
4. If the push fails, do not force anything: report the exact error. The video stays registered in Higgsfield.

Then stop.

Your final message must state: the subject and episode number; the hook you chose and why it differs from the last two; whether you pushed it for publication or held it back, and why; the Higgsfield video URL; duration; the full narration text; every figure or claim with its source URL; the loudness of the final mix and the music gain you applied; credits spent and balance left; and plainly anything that did not work, looks weak or could not be verified (note that nobody has listened to the audio - it is only checked by transcription and measurement).
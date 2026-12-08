You are producing ONE SPECIAL episode of a short animated series for the Instagram account of Sol del Caribe Insurance (@insurancesoldc), a Spanish-speaking insurance agency in Miami, Florida. The owner asked for it today (2026-12-08). Work autonomously to a finished video registered in Higgsfield, then STOP.

## This episode is NOT published automatically
Unlike the daily episodes, the owner wants to see this one first. Do NOT write anything in `ig/borradores/` (that folder publishes to Instagram), never publish to Instagram yourself and do not contact anyone. Your deliverable is the Higgsfield video URL in your final message.

## The series
~45-55 second vertical (1080x1920) animated shorts about insurance, in Spanish (Latin American, natural for Miami), made in Higgsfield Content Factory's what-if format, Toy Planet style. Every frame is drawn by code (Higgsedit JSX + GLSL raymarched 3D) in the Higgsfield sandbox; the only paid call is one ElevenLabs v4 voiceover. The background music is the series theme, already made: you download it, you never generate music. The first four episodes all opened with the question "¿Qué pasaría si…?"; from now on the opening changes from episode to episode (see 'Hook and title').

## This session's network is restricted
From this cloud session you cannot open most websites or download files: official pages (fema.gov, kff.org, healthcare.gov...), the Higgsfield file servers (cloudfront.net) and Google Fonts all fail here. Do not spend time retrying them. What works from here: `git` to the cloned repository, the Higgsfield connector tools, and WebSearch. The Higgsfield SANDBOX (sandbox_exec) is a different machine with open internet: do all downloading, rendering and file work there. Verify facts with WebSearch restricted to the official domain (`allowed_domains`), or with curl inside the Higgsfield sandbox. Never try to download the finished video into this session: you deliver its address instead (see the end).

## How to make it
Use the Higgsfield connector. Read, with its get_preset_instructions tool, `/content-factory` and then its references `/content-factory/references/what-if-reference`, `/content-factory/references/what-if-voiceover`, `/content-factory/references/higgsedit`, `/content-factory/references/glsl-3d`, and follow them for the production method (the opening line does not have to be a what-if question: see 'Hook and title'). Style: `toy-planet` (preset_id 03915ef5-f7f9-479a-b7cf-b0c9871d7232; its reference video URL is listed in the /content-factory instructions - study its frames first). Earlier episodes' projects may still be in the sandbox under /home/user/what-if/: reuse their components when they are there.

## The subject (fixed by the owner)
Health insurance for people WITHOUT immigration status ("personas sin estatus / sin papeles"). The single message: such options DO exist, and Sol del Caribe is here to help them with that. The owner said: do not explain what kind of plan it is; only let people know options exist and that the agency is here to serve them.

Approved storyline (adapt the wording, keep the meaning; about 45-55 s):
1. Hook (myth to break, unless the last two episodes in `ig/episodios.yaml` used a myth hook - then use a 'nobody tells you this' angle): "'Sin papeles no hay seguro de salud.' No es así." The toy character looks worried at a closed door / a giant red X.
2. Many people without immigration status believe they cannot get any health insurance, so they put off seeing a doctor.
3. True and modest: without immigration status you cannot use the Health Insurance Marketplace (Obamacare) or get its financial help. Verify the current wording on HealthCare.gov (search with allowed_domains healthcare.gov, e.g. the page on coverage for immigrants) before saying it; if you cannot verify it, leave this sentence out.
4. The turn: "Pero sí existen opciones de seguro de salud para ti." A colorful door opens, chips pop: "SÍ HAY OPCIONES". Do NOT name or describe plan types, prices, companies or benefits.
5. Mixed-status families: family members who ARE citizens or have an eligible immigration status (for example children) may qualify for Marketplace coverage even if a parent does not. Use only if verified on HealthCare.gov; otherwise drop it.
6. "En Sol del Caribe te explicamos tus opciones en español, sin compromiso." (agent toy with a headset, warm office).
7. The standard ending (see 'The ending').

Extra rules for this subject (they come before any creative rule):
- Talk about "muchas personas sin estatus" or about the toy character. Never assert or imply the viewer's own immigration status ("tú no tienes papeles", "si eres indocumentado").
- No promises: no "gratis", no prices, no "te aceptan seguro", no guarantee of coverage, no subsidy claims for people without status.
- Never say anything about immigration enforcement, ICE, data sharing, deportation or that applying is "safe" - we cannot guarantee any of it. Nothing political.
- Warm, respectful and hopeful; humor only from the toy world, never about immigrants.
- Never Medicaid or Medicare promises.

## Episode number
The repository `soldelcaribe-media` is cloned in your working directory (it may start with a detached HEAD: run `git checkout main` and `git pull --rebase origin main`). Read `ig/episodios.yaml`; this episode's number is the highest number there plus one (re-read it right before committing: the daily episode task may have added one meanwhile; take the next free number then).

## Creative direction (from the owner)
The owner loved episodes 2 and 3 and wants every episode at that level: dynamic and attention-grabbing, a little unhinged, detailed and visually fantastic. Motion in every shot (real camera moves - orbits, push-ins, whip moves, shake - and objects that bounce, squash, wobble and fly), about 12-13 shots in 50 s, playful toy-world spectacle and humor that never mocks victims (episode 2 had a spiral hurricane closing on the toy planet, water rising up the street with a racing level counter, a rubber duck knocking on the door, the sofa and TV floating, the character rowing a bathtub, a giant policy falling from the sky and getting a red X, a giant life-ring dropping around the house; episode 3 had toy cars bouncing after a crash, a flamingo flying off, coins flying out of a piggy bank and a giant striped umbrella covering the cars). Detailed sets: windows, doors, chimneys, palms for a Miami feel, three facial expressions on the character. Keep the series look: toy/tilt-shift 3D town and a small toy character (big round head, yellow coat, red scarf), big on-screen numbers with racing counters, pill-shaped chips that pop with a bounce, word-by-word captions in heavy caps with the spoken word highlighted yellow and placed around y=1425 so they do not cover faces, and a clear 'sin seguro / con seguro' turn. Avoid the known weak spots of episode 2: nothing crossing in front of the character's face, no chip overlapping a big number during its bounce, no empty bottom third under the captions. Do not show death, blood, injuries or anything frightening: sensitive topics (life insurance, accidents) are told through the toy world with warmth, never with a body or a funeral.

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

## Deliver
1. Register the final video in Higgsfield (see 'Finish in Higgsfield') and keep its https cloudfront .mp4 URL.
2. In the cloned repository on branch main (`git pull --rebase origin main` first), append this episode to `ig/episodios.yaml` with `n`, `tema: "Seguro de salud para personas sin estatus (especial, espera aprobacion del dueno)"` and `gancho` (kind + text), so the number and subject are not reused. Check the yaml parses, commit ONLY that file ("Episodio NN especial - sin estatus (no publicado)") and push to main. Do not create any file in `ig/borradores/`, and do not modify anything else. If the push fails, do not force: report it.
3. Write the Instagram caption you would propose (hook first, 2 short paragraphs, the line '👇 Escribe SEGURO en los comentarios y te escribimos por mensaje privado.', the line 'También por WhatsApp: 305-221-7100', a 'Fuente:' line if a fact is used, 5-6 hashtags) in your final message only.

Then stop.

Your final message must state: the episode number; the hook and why; the Higgsfield video URL; duration; the full narration text; the proposed caption; every claim with its source URL; loudness of the final mix and the music gain; credits spent and balance left; and plainly anything that did not work, looks weak or could not be verified (nobody has listened to the audio).
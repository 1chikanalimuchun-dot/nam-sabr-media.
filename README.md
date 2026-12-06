# nam.sabr daily reels pipeline

Daily: write a short Uzbek story (Ota / Oila / Sabr), voice it with ElevenLabs (Davronbek, voice_id agoC45V78njTIxYzwmSb, model eleven_v4),
get word timings with ElevenLabs transcription, render the sardoba-style video, push it here, post it to Instagram (Windsor, account 17841458222097809).

## Steps
1. `bash pipeline/setup.sh` (restores code to /home/claude/{b,m,n,h}).
2. Read `stories.md`; write a NEW story (~75-90 words, 9-11 short sentences, different theme/title). VARY THE TOPIC every day (owner's request): do not make every story about the father. Rotate among e.g. sabr (patience, planting a tree), mother/family, grandparents, teacher/school, friendship, honesty/halol mehnat, gratitude/shukr, forgiveness, neighbours/mahalla, hard times/rain, studying, helping a stranger, time, health. Check the last 5 entries of stories.md and pick a topic not used there. Backgrounds MUST match the story setting and must not be the same every day (see scene list).
3. `creative_generate_speech` (generations_count 1) -> `creative_transcribe_audio` with connect_from the speech node -> word list from
   `creative_get_flow_run_status` (`words` start/end). Download audio from `creative_get_generations` full_res_url into /home/claude/work/nar.mp3 (curl).
   Check: ffprobe duration ~ last word end.
4. Write /home/claude/work/story.json (see pipeline/example_story.json):
   - `words`: [[start,end],...] for every word in order; `chunks`: [[text,keyword],...]; the chunk texts, split on spaces, must give exactly the same number of words as `words`.
     Chunks are 2-6 words, cut at natural pauses. keyword = the one word to highlight (exact token incl. punctuation, lowercase).
   - `scenes`: list of {scene, chunk, chars}. `chunk` = index of first chunk of that scene (first scene chunk 0). Scene length 2.5-5 s.
     scene = T1,T3b,T3c,T4,T5,T6,T7,T8,T9,T10,T11 (T1 day house/road, T3b construction frame, T3c evening house, T4 dusk house, T5 interior room with window, T6 night house, T7 warm lamp wall, T8 night window, T9 round clock WITH numbers 1-12, T10 bright window room, T11 house with door) and the new ones in pipeline/h/scenes7.py: T12 classroom/school, T13 bazaar/market, T14 golden wheat field, T15 river and bridge at sunset, T16 mahalla/mosque dusk, T17 kitchen with table/bread/teapot, T18 rainy street, T19 snowy village, T20 mountain path, T21 clinic room. Use at least 4 DIFFERENT scenes per video and choose them to fit the story (school story -> T12, market -> T13, hardship -> T18/T19, patience/journey -> T14/T20 ...). To add a new background, add a function to scenes7.py and register it in SCN7.
   - chars entry: [name,x,fy,scale,flip,{opts}] ; name = stand (father), blue (son), woman, sack, slump, pray, red, bed. x 60..660, fy 1040, scale 1.0 father / .85 son.
     flip=1 -> faces RIGHT, flip=0 faces LEFT. Walking: opts {mode:"walk",vx:+-70,t0:0.4,t1:3.0}; vx>0 needs flip=1, vx<0 needs flip=0 (never moonwalk).
     Characters in a conversation must face each other. Idle opts {amp:0.8}. Only stand/blue/woman have walking legs and arms.
   - `cover`: 2 title lines (UPPERCASE, <=16 chars per line); `audio`: /home/claude/work/nar.mp3; `music`: "/home/claude/nam-sabr-media._/assets/music.mp3" (background track, mixed quietly under the voice).
5. Preview first: `python3 /home/claude/h/build_story.py story.json /home/claude/work/out preview` and LOOK at preview.png and cover.jpg (faces vs direction, text fits, nothing overlapping).
6. Full render: `python3 /home/claude/h/build_story.py story.json /home/claude/work/out` -> out/video.mp4, out/cover.jpg. Check ffprobe duration and that audio exists.
7. Copy to this repo as `YYYY-MM-DD_HHMM.mp4` and `YYYY-MM-DD_HHMM.jpg`, append to stories.md, commit, push to main.
8. Post: Windsor `execute_action` connector instagram, action create_video_post, account 17841458222097809, video_url/cover_url = raw.githubusercontent.com/1chikanalimuchun-dot/nam-sabr-media./main/<file> (note the trailing dot in the repo name),
   caption = story gist + CTA + a last line "Telegram: t.me/nam_sabr" + hashtags (#ota #oila #sabr #hikoya #motivatsiya #uzbekistan #reels). Cover logo always bottom center.
9. Tell the user what was posted (title, time, media id) and any problem.

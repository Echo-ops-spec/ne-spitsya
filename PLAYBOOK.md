# «не спится» — how a daily run works

Channel: YouTube «не спится» (@echo-j8t, channel id UC0M08a5cBGh3MRBWzaeQbWg).
Zapier YouTube connection for this channel: **02f60a59-afb1-82ed-9096-be48afaeb9c9** (always pass it as connection_id — the default connection is a different channel!).
Language: Russian. Voice: Piper "ruslan" (downloaded automatically). Theme: war, coming home, PTSD — told from the inside, quiet, 3am mood.

## Each daily run: make 3 videos
1. **Find material.** Search the web for war / homecoming / PTSD stories in books, films, series and podcasts (memoirs, interviews with veterans, novels, documentaries). Take only the *situation or feeling* (e.g. "a medic who can't sleep in silence", "a soldier who keeps his boots by the door").
2. **Change the setting.** Never retell a source: new character, place, era, details. No real names, no countries, flags, sides or politics. Nothing glorifying violence; no gore; no suicide or self-harm.
3. **Write an original script** (6–8 short Russian lines, 18–25 s of speech), third person «он» — **always from the man's side: the main character is always a man** (user rule 2026-11-29), ending on a line that hits. No quotes from the source.
   **Voice rules (user, 2026-11-29):** every line on screen must also be heard — nobody reads Shorts. Inner thoughts = `"inner": true` (quieter, softer voice, dimmer text), never text-only. Keep pauses short and even (≈0.3–0.55 s, last line ≈1.5 s). Older man (father/grandfather) = `"pitch": 0.87`, `ls` ≈1.35–1.4. After render, check that no phrase ending is clipped (listen / run whisper on the mp4).
4. Save it as `scripts/NNN.json` (format in `pipeline/make_video.py`, example `scripts/001.json`). Scenes: HOME (rainy street), WAR (night field, flashes), ROOM (figure by window), or null (text on black). Use `flash_after_line` for a sudden-sound/flashback beat at most once per video. Add a short title with #shorts and a description that always contains «Если тебе тяжело — поговори с кем-то. Ты не один.»
5. Render: `pip install --break-system-packages piper-tts scipy pillow numpy` (if missing), then `python3 pipeline/make_video.py scripts/NNN.json /tmp/outNNN`. Look at 3–4 frames before publishing.
6. Copy the mp4 to `videos/`, commit, push to main.
7. Upload with Zapier YouTube `upload_video`, connection 02f60a59-afb1-82ed-9096-be48afaeb9c9, video = `https://raw.githubusercontent.com/Echo-ops-spec/ne-spitsya/main/videos/<file>`, **privacy_status private**, notify_subscribers false, made_for_kids false, default_language ru.
8. Message the user (Latvian, short): the 3 titles + links, ask «Publicēt?».
9. **Only after the user says yes**, schedule them with a raw PUT `https://www.googleapis.com/youtube/v3/videos` with querystring `{"part":"status"}` (put part in querystring, NOT in the URL — that fails with "'status'"; use execute_zapier_write_action action _zap_raw_request with connection_id 02f60a59-…, the direct youtube_make_api_mutating_request tool hits the default channel → 403), body `{"id":..., "status":{"privacyStatus":"private","publishAt":"<UTC>","license":"youtube","embeddable":true,"publicStatsViewable":true,"selfDeclaredMadeForKids":false}}` for the next free slots of 20:00, 04:00, 12:00 Europe/Riga (one video per slot). Never make anything public without that yes.

## Log
| # | title | source idea (situation only) | youtube id | status |
|---|-------|------------------------------|-----------|--------|
| 001 | Он вернулся домой. Но ночью он снова там. | original | D01XSGKuiOg | scheduled 2026-11-29 04:00 Riga |
| 002 | Она ждала его год. Он вернулся. Но не весь. | families of returning soldiers also carry PTSD (veteran memoirs) | a22mUkbA9NM | scheduled 2026-11-29 12:00 Riga |
| 003 | ~~Она всегда садится спиной к стене.~~ (female lead — replaced) | — | Njl9jbWfPJA | deleted from YouTube 2026-11-29 |
| 003m | Он всегда садится спиной к стене. | hypervigilance: back to the wall, counting exits (Combat Stress 100 podcast) | ubLfgQauav4 | scheduled 2026-11-29 20:00 Riga |
| 004 | Кровать слишком мягкая. Он спит на полу. | can't sleep in a bed after deployment (Paradise Institute podcast) | AmOEV_f49ZU | scheduled 2026-11-30 04:00 Riga |
| 005 | Каждую ночь он проверяет замок. Три раза. | nightly lock/perimeter checking (veteran stories, Make the Connection) | LUSPWNj45wA | scheduled 2026-11-30 12:00 Riga |
| 006 | «Ну как ты там?» — «Нормально, бать». | user idea: father asks simple questions, son says «нормально», inner voice tells the truth | Pe_9-PUesq8 | scheduled 2026-11-30 20:00 Riga |
| 007 | Салют в полночь. Он вышел на лестницу. | fireworks/celebrations as a trigger (Healing Connection podcast, "After the Fireworks") | LWS8rcbXQYM | scheduled 2026-12-01 04:00 Riga |
| 008 | Он пошёл за хлебом. Вернулся без него. | crowded stores overwhelm after deployment (Military OneSource "Reunion and Reintegration Stories") | PQU_mlStBZg | scheduled 2026-12-01 12:00 Riga |
| 009 | Сын стал ходить тихо. Из-за него. | children learning to be quiet around a returning parent (books on combat PTSD & families) | IyQ8mh31W2M | scheduled 2026-12-01 20:00 Riga |
| 010 | Пакет на обочине. Он резко свернул. | swerving around roadside bags while driving after deployment (Drive On podcast) | x4XF3gMfO_I | scheduled 2026-12-02 04:00 Riga |
| 011 | Он мечтал о тишине. Теперь она его пугает. | missing the adrenaline, emptiness in calm life (Drive On "Fighting the rush after combat") | Bq1M3IPEkPI | scheduled 2026-12-02 12:00 Riga |
| 012 | Второй день рождения. Он ставит три кружки. | "Alive Day" — anniversary of the day he survived (Alive Day memoirs) | rU1vAdWrg78 | scheduled 2026-12-02 20:00 Riga |
| 013 | Хлопок на остановке. Рука ищет ремень. | hand reaching for a weapon no longer there; startle at bangs (NPR "Returned combat veteran: anxiety trumps logic") | 3F4bLIqOCCs | scheduled 2026-12-03 04:00 Riga |
| 014 | Сосед жжёт листья. Он закрывает все окна. | smell of smoke as a trauma trigger (veteran accounts on olfaction & PTSD; Stanford "Returning Home") | 0_OFGt-qPHo | scheduled 2026-12-03 12:00 Riga |
| 015 | Он пишет другу. Два года без ответа. | texting a dead friend's number; remembering fallen friends (Military Times "Remember them") | 968GD25mbkE | scheduled 2026-12-03 20:00 Riga |
| 016 | Он сидит за ужином. Но его там нет. | physically present but mentally absent with family (Veteran Voices SITREP "Why being physically present isn't enough") | r6-cfP7wOLY | scheduled 2026-12-04 04:00 Riga |
| 017 | Коллега злится на принтер. Он молчит. | civilian work complaints feel unreal after war (re-entry memoirs, e.g. "Re-Entry: Surviving Life After War") | r96-4FbOh7w | scheduled 2026-12-04 12:00 Riga |
| 018 | Без двадцати четыре. Его смена. | body keeps the old night-watch schedule, waking at the same hour (Drive On podcast, veteran sleep accounts) | aF1ddGglrgM | scheduled 2026-12-04 20:00 Riga |
| 019 | Пёс будит его в три ночи. Каждый раз. | PTSD service dogs waking veterans from nightmares (K9s For Warriors stories) | Im3d7mcNUuw | scheduled 2026-12-05 04:00 Riga |
| 020 | Отец друга спросил: «Он мучился?» | survivor's guilt, visiting a fallen friend's family (Wounded Warrior Project "The Reality of Survivor's Guilt") | PM3m-p3XfZI | scheduled 2026-12-05 12:00 Riga |
| 021 | В городе он не спит. В лесу — спит. | finding quiet in the wilderness after war (PBS NewsHour "The wilderness after war") | 8pfoiAnpVi0 | scheduled 2026-12-05 20:00 Riga |
| 022 | Ему дали сына. Он боится его держать. | holding a newborn for the first time after deployment (Military OneSource "Reunion and Reintegration Stories") | Gam_-KlvoJs | scheduled 2026-12-09 20:00 Riga |
| 023 | Первый снег. Он идёт только по следам. | winter/snow bringing back deployment memories (Military.com winter & PTSD; SOFREP "Memories from the cold") | 6JMWeOwbBMs | scheduled 2026-12-10 04:00 Riga |
| 024 | Сорок лет он молчал. Внук спросил. | old veteran silent about the war for decades (AP "Vietnam vet carries PTSD in silence") | 69WbNaLKHqk | scheduled 2026-12-10 12:00 Riga |
| 025 | Он не может рассказать. Поэтому играет. | veteran who can't talk about the war but expresses it through music (VA Houston "Where Words Can't: How Music Brought a Veteran Home") | i7T4DByJN9s | scheduled 2026-12-10 20:00 Riga |
| 026 | Жена будит его из дверей. Не касаясь. | partner learns to wake a veteran from a distance, not by touch (2026 book on combat PTSD & families, Fox Carolina) | clPIUdat850 | scheduled 2026-12-11 04:00 Riga |
| 027 | Он засмеялся. Впервые за год. | gradual healing, first small signs of return (WYSO Veterans' Voices "Gradual healing, coming home") | pfH6wpJEWxg | scheduled 2026-12-11 12:00 Riga |
| 028 | Все считают до двенадцати. Он — молчит. | holidays hit veterans harder; celebrations bring back memories (Make the Connection "Help for handling the holidays") | Ja_S__ThI1w | scheduled 2026-12-11 20:00 Riga |
| 029 | Сумка оттуда. Год он её не открывал. | bag/gear from service kept untouched for years (Military Times "23 things veterans may carry for life") | 5u7c8TZFMUQ | scheduled 2026-12-12 04:00 Riga |
| 030 | Он съел суп за две минуты. Как там. | eating very fast long after service (Military Times "23 things veterans may carry for life") | 4YNKfj26zeE | scheduled 2026-12-12 12:00 Riga |
| 031 | «Ну расскажи, как там!» Он вышел на балкон. | people want his war stories or tell him their own (Matt Young, "End of Active Service") | -8wnPFc-0AY | scheduled 2026-12-12 20:00 Riga |
| 032 | Гроза ночью. Дочка пришла к нему. | thunderstorms/flashes as sensory triggers (Wounded Warrior Project "Manage Sensory Overload and Triggers") | DcJbwjfCSLw | scheduled 2026-12-13 04:00 Riga |
| 033 | Утром он бреется. И не узнаёт себя. | not recognizing himself after coming back, learning to accept himself (Make the Connection "learned to love himself again") | r6CrwpI95ss | scheduled 2026-12-13 12:00 Riga |
| 034 | Он не курит. Но носит зажигалку. | carrying a fallen friend's small object in a pocket (Military Times "He lived 3 doors down in the barracks. I carry his ghost in my pocket") | LKO_A11fpQg | scheduled 2026-12-14 20:00 Riga |
| 035 | Три часа ночи. Он берёт трубку с первого гудка. | being "the one who picks up" night calls from buddies (militaryexperience.org "The one who picks up") | n08mX__sXVA | scheduled 2026-12-15 04:00 Riga |
| 036 | «Пап, пусть гирлянда мигает». | holiday lights as a quiet trigger in the first winters home (AARP "Christmas Past: Troops who spent the holiday at war") | tg_dSzvoTC0 | scheduled 2026-12-15 12:00 Riga |
| 037 | Он не спит. Он ходит. До утра. | walking for hours at night to quiet the head after war (PBS NewsHour "Vets walk 2,700 miles to call attention to post-war trauma") | UUTThpZ_8kY | scheduled 2026-12-15 20:00 Riga |
| 038 | Семья за столом. Он считает всех. | former leader still counting "his people" at home (PBS NewsHour "What it means to lead men in war and then return home") | -JOKVRBpcaM | scheduled 2026-12-16 04:00 Riga |
| 039 | Кружки теперь на другой полке. | stranger in his own home; family learned to live without him (PBS "Stranger at Home"; NPR "When We Get Home") | i2bhoVaCwRY | scheduled 2026-12-16 12:00 Riga |
| 040 | Сын спрятался за маму. От него. | veteran comes home estranged from his young son (film "American Solitaire", Military Times 2026) | T5V6oagqwvM | scheduled 2026-12-16 20:00 Riga |
| 041 | Там спали вдесятером. Здесь он один. | missing the closeness of the unit; loneliness in calm civilian life (Sebastian Junger, "Tribe") | NGDcE7rZtDM | scheduled 2026-12-17 04:00 Riga |
| 042 | Там он командовал. Мама говорит: надень шапку. | homecoming feels like becoming a child again after responsibility at war (Junger, Military Times 2023) | d0HaKKMn4ek | scheduled 2026-12-17 12:00 Riga |
| 043 | Дочка шепчет «спокойной ночи». Он не слышит. | tinnitus / damaged hearing after war (WHYY "Off the battlefield, many veterans face a new foe: damaged hearing") | VP6F3exvb_k | scheduled 2026-12-17 20:00 Riga |
| 044 | Он приехал домой. И час сидит в машине. | sitting in the car outside home, unable to go in (films about returning home, "Thank You for Your Service", NPR 2017) | N5ZusZfiKGQ | scheduled 2026-12-18 04:00 Riga |
| 045 | Третья тетрадь. Жена её не читает. | writing at night what he can't say aloud (Stars and Stripes 2026 "Veteran authors tell personal stories") | rjWoTLYQjw4 | scheduled 2026-12-18 12:00 Riga |
| 046 | Не спится. Он идёт в гараж. Строгать. | woodworking shops giving veterans a new mission (NHPR 2026-12-03 "Woodworking shops are giving veterans a new mission") | 4lhRcyE2o1g | scheduled 2026-12-18 20:00 Riga |
| 047 | Медаль лежит в ящике. Под носками. | medals hidden away for decades (NBC "Once hidden in shame, Vietnam medals shine") | G08h0XChiu4 | scheduled 2026-12-19 04:00 Riga |
| 048 | Он вернулся. А города, который он помнил, нет. | returning men found the place they knew had disappeared (David Nasaw, "The Wounded Generation") | 9yhb1iTn-R4 | scheduled 2026-12-19 12:00 Riga |
| 049 | Дома руки дрожат. На реке — нет. | fishing/the river as a quiet remedy after war (film "Mend the Line") | qNrpmbMD-g8 | scheduled 2026-12-19 20:00 Riga |
| 050 | Круг из стульев. Он назвал только имя. | veteran pushed into a support group, slowly opening up (film "Sheepdog", 2026) | STlRouweJ4Y | scheduled 2026-12-20 04:00 Riga |
| 051 | Июль. Жара. Он в длинных рукавах. | hiding combat scars, then telling them as stories (Drive On podcast "Turning Combat Scars Into Stories") | nCjdAQP9ZB0 | scheduled 2026-12-20 12:00 Riga |
| 052 | Пёс узнал его первым. | old dog recognizing the returning man first, when people don't (Argos in Homer's Odyssey; Newcastle University 2026 commentary) | W8S8npHIsOs | scheduled 2026-12-20 20:00 Riga |
| 053 | Мама просит зарубить петуха. Он не может. | returned man who can no longer kill anything alive (film "The Deer Hunter", via Film Threat "10 films about veterans returning home") | XXioTQTv-w4 | scheduled 2026-12-21 04:00 Riga |
| 054 | Сын спит при свете. Отец знает почему. | veteran father recognizing his own war in his returned son (film "In the Valley of Elah", via Film Threat list) | yUQJnO0-_Qs | scheduled 2026-12-21 12:00 Riga |
| 055 | Сын играет в войну. Отец уходит на балкон. | wounded father at home while his young sons grow up around his war (documentary "Father Soldier Son", RogerEbert.com review) | JcWoJp4ipeE | scheduled 2026-12-21 20:00 Riga |
| 056 | Графа «навыки». Он смотрит на неё час. | war skills don't fit a civilian résumé (Coming Home Well podcast "Career Transitions from Military to Civilian Life") | FXHvt0-XR1I | scheduled 2026-12-22 04:00 Riga |
| 057 | Старик на скамейке не задал ни одного вопроса. | returning warriors need elders who listen without judging (Edward Tick, "Warrior's Return") | WCMFAqkCXUA | scheduled 2026-12-22 12:00 Riga |
| 058 | Коробка из-под обуви. Его письма маме. | veteran finds the letters he wrote home, kept by his late mother (Military Times "Veteran reflects on Vietnam through old letters home") | yFIdT3rem6E | scheduled 2026-12-22 20:00 Riga |
| 059 | Ночью в машине он слышит друга. Сзади. | still hearing a fallen friend years later, learning to let go (film "My Dead Friend Zoe", Military Times 2025) | NAMUKfCeGzg | scheduled 2026-12-23 04:00 Riga |
| 060 | Его отпустили домой раньше. На три дня. | guilt of the one who left before his unit was ambushed (NPR 2025, Quil Lawrence on Dave Carlson) | PA3pg-TzgMY | scheduled 2026-12-23 12:00 Riga |
| 061 | Мама опять подарила носки. Он не смеётся. | troops longing for home comforts, getting socks for Christmas (Military Times 2025 "We pined for the comforts of home. We got socks for Christmas instead") | Qt9jND51aB4 | scheduled 2026-12-23 20:00 Riga |
| 062 | Новогодняя ночь. Звонит друг. Оттуда. | holidays apart, holding on through calls (Wounded Warrior Project "The Heartache of Deployment – and the Joy of Connections – During the Holidays") | m080d2JGifo | scheduled 2026-12-24 04:00 Riga |
| 063 | Плакат «С возвращением». Он заперся в ванной. | welcome-home celebration vs. how the returning man feels (Library of Congress Folklife "Making It Home: Welcome Home") | JPQGqYz22NI | scheduled 2026-12-24 12:00 Riga |
| 064 | Три работы. И ни минуты тишины. | overworking to outrun depression and sleeplessness after service (Mission Roll Call "The man who finally came home") | JqnQil-OYnM | scheduled 2026-12-24 20:00 Riga |
| 065 | Все говорят ему: «Забудь». | everyone urges the returned man to suppress his memories and move on (Terri Lewis, "When They Came Home", Kirkus 2026) | mv02DuhnI20 | scheduled 2026-12-25 04:00 Riga |
| 066 | Он спасал всех. Кроме себя. | the one who helps everyone learns vulnerability is strength (VA News, former combat medic on PTSD) | oW7kLEM59RU | scheduled 2026-12-25 12:00 Riga |
| 067 | Ночной каток. Он снова в команде. | army medic healing through playing on a team again (Emory Healthcare "From Battlefield to Baseball Field") | sUKAdD8146M | scheduled 2026-12-25 20:00 Riga |
| 068 | Три часа ночи. Он считает хорошее. | gratitude practice as a path to peace (VA Live Whole Health #344 "Gratitude and the path to peace") | 5vpz4dJTWSI | scheduled 2026-12-26 04:00 Riga |
| 069 | Сказка про лося, который вернулся. | veteran explains PTSD to kids through a picture book (HeraldNet "Welcome Home, Sgt. Bear") | PDZ8z4OVnzw | scheduled 2026-12-26 12:00 Riga |
| 070 | Через тридцать лет он вернулся на то поле. | veteran returns decades later to where he fought, meets former enemies (documentary "Home From the Vietnam War", Film Threat review) | VSy_9I9zBzU | scheduled 2026-12-26 20:00 Riga |
| 071 | Сын нарисовал семью. Отца — за дверью. | son of a veteran with PTSD retreats into his sketchbook (YA novel "For Now", Brandy Woods Snow, We Are The Mighty 2026) | nCX1FEF5g8g | scheduled 2026-12-27 04:00 Riga |
| 072 | Он пошёл в хор. И встал в последний ряд. | returned soldier afraid of being seen as a monster, finds acceptance in a creative community (Psychology Today "A Soldier's Perspective") | Llo9s6VYTqM | scheduled 2026-12-27 12:00 Riga |
| 073 | Он спит по двадцать минут. Три года. | combat-conditioned sleep, tactical napping long after service (American Legion Tango Alpha Lima, Dr. Sara Alger, "favorite episodes of 2026") | FuKRVFPCHJU | scheduled 2026-12-27 20:00 Riga |
| 074 | Человек в военной куртке. Все проходят мимо. | unseen veteran on the street, a stranger stops to help (film "The Veteran", Film Threat 2026 review) | 9IIfaghD22w | scheduled 2026-12-28 04:00 Riga |
| 075 | Пятнадцать лет всё было нормально. | PTSD surfacing many years late (Scott Artal, "Fifteen Years Late: A Soldier's Guide to Surviving PTSD") | 2NuNMmBCKd0 | scheduled 2026-12-28 12:00 Riga |
| 076 | Дочка на сцене. Он хлопает. И ничего не чувствует. | moral injury, feeling like "an actor in some show" at happy moments (American Legion Tango Alpha Lima, May 2026, "The invisible wound that 17 years of treatment couldn't heal") | SGNPHC7KoCA | scheduled 2026-12-28 20:00 Riga |
| 077 | Ночью он вынес форму к мусорным бакам. | shame after service, throwing uniforms away, later forgiving himself (American Legion, Oct 2026, "My mental health success story: Dave Dvorak") | G85gqQeaHH0 | scheduled 2026-12-29 04:00 Riga |
| 078 | Брат не берёт трубку. Уже полгода. | veteran cut off by his family after returning (film "Ashes", Film Threat 2026 review) | 7s33H49Jh9g | scheduled 2026-12-29 12:00 Riga |
| 079 | Пискнула микроволновка. Он вскочил. | combat physician whose PTSD surfaces at home as poor sleep and hypervigilance (J. Scott Henning, "Skin Deep", Kirkus 2026) | 7-KUrAlubCE | scheduled 2026-12-29 20:00 Riga |
| 080 | «Не годен». Жене он сказал: всё хорошо. | forced early medical retirement, loss of purpose hidden from his wife, finally asks for help (film "At Ease", Rinzy Reviews) | MZ_E9tmplEE | scheduled 2026-12-30 04:00 Riga |
| 081 | Даже кофе он варит по команде. | returned sniper at his veteran father's rural place, everyday tasks still done like drills (film "Canadian Sniper", Film Threat review) | brKkD1gia-Y | scheduled 2026-12-30 12:00 Riga |
| 082 | Пятую неделю он говорит о погоде. | veteran emotionally closed off even to his psychologist (film "Between Wars", Film Threat 2026 review) | B8V6xHF5mPE | scheduled 2026-12-30 20:00 Riga |
| 083 | Мама приходит каждый день. Он не открывает. | mother refuses to give up on her withdrawn returned son (film "Lonesome Soldier", Film Threat review) | hXqnMrzyY84 | scheduled 2026-12-31 04:00 Riga |
| 084 | Отец сказал: «Соберись». Брат просто сел рядом. | father dismisses his depression, a cousin becomes his support (short film "Worst Enemy", Film Threat 2026 review) | P5AZQrgr2FY | scheduled 2026-12-31 12:00 Riga |
| 085 | Врачу двадцать шесть. Как его младшему. | veteran in therapy with a young psychiatry resident, missing the bond with his crew (novel "Passages: A Voyage from War to Peace", The DO book club 2026) | WtaPf4dA2dY | scheduled 2026-12-31 20:00 Riga |
| 086 | «Ни царапины. Повезло», — говорят все. | came back unharmed but with "a nagging sense of unrecoverable loss" (Michael O'Meara, "The Long Return", Kirkus) | wMshkmzzp30 | scheduled 2027-01-01 04:00 Riga |
| 087 | Тридцать лет война жила у него дома. | decades lost to war trauma, at 60 decides to fight for his life, now helps young men (At Home with Emily, "Haunted by War: A 50-Year Struggle with PTSD") | vA0ZdbiBvy4 | scheduled 2027-01-01 12:00 Riga |
| 088 | Старые ботинки. Ноги всё помнят. | worn combat boots kept in a footlocker, "my feet remember them" (Michael Ramos, "The After", Heavy Feather Review) | TODC5nDpzzM | scheduled 2027-01-01 20:00 Riga |
| 089 | Семь пуговиц. Одной рукой. | relearning everyday tasks like buttoning a shirt after losing an arm (film "Home of the Brave", WeekendNotes review) | jeM7FLcQMYY | scheduled 2027-01-02 04:00 Riga |
| 090 | Сорок лет после войны. Сегодня у него свой ключ. | old veteran homeless, a stranger lets him sleep in his woodshed, then his own apartment (VA White River Junction "Coming Home: A Story of Gratitude and Connection") | cOoaxHdh9eA | scheduled 2027-01-02 12:00 Riga |
| 091 | В витрине их двое. Один дома. Другой — ещё там. | feeling split in two after war, one at home, one still there, "one alive, the other a ghost" (Brian Turner, "My Life as a Foreign Country", Connecticut Public) | qIP9GwXPWyU | scheduled 2027-01-02 20:00 Riga |
| 092 | Он шутил весь вечер. Чтобы никто не спросил. | cheerful easygoing manner as an act hiding fear (K.G. Mach, "Present Still Missing", Kirkus) | vQioNaS3nk8 | scheduled 2027-01-03 04:00 Riga |
| 093 | Иголка и нитка. Так его научил тесть. | cross-stitch taught by a veteran father-in-law calms the mind (Wounded Warrior Project "Healing PTSD One Stitch at a Time") | FjS4qZydsOg | scheduled 2027-01-03 12:00 Riga |

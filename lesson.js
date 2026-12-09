/* Guided lessons share their scripts, recordings and quiz IDs with the desktop. */
const GuidedLesson = (() => {
    let catalog;
    let stopCurrent = () => {};
    async function files() {
        if (!catalog) catalog = Promise.all(["pilot", "audio"].map(async name => {
            const response = await fetch("lessons/" + name + ".json?v=1");
            if (!response.ok) throw Error(response.statusText);
            return response.json();
        })).catch(error => { catalog = null; throw error; });
        return catalog;
    }

    async function find(slug, day) {
        if (!["tiếng_anh", "tiếng_nhật"].includes(slug) || day < 1 || day > 30) return null;
        const [lessons, audio] = await files();
        const lesson = lessons[slug]?.[day];
        const clips = lesson && audio[lesson.id];
        if (!lesson?.turns?.length || !Array.isArray(clips) || clips.length !== lesson.turns.length) return null;
        const ready = lesson.turns.every((turn, i) => ["line_target","line_vi"].every(field => {
            const clip = clips[i]?.[field];
            return clip?.file && clip.text === turn[field] && clip.speaker === turn.speaker;
        }));
        return ready ? {lesson, clips} : null;
    }

    function mount(root, slug, data, openOriginal, courseDay) {
        stopCurrent();
        const {lesson, clips} = data;
        const progress = () => getCourseProgress();
        const key = lesson.id;
        const progressKey = lesson.quiz_revision || key;
        let state = progress().guided?.[progressKey] || {};
        let step = Number(state.step) || 0;
        let answers = {...state.answers};
        let role = "";
        let playing = null;
        let stopSequence = 0;
        let speed = 1;
        let waiting = null;
        function stop() {
            stopSequence++;
            waiting = null;
            const model = root.querySelector(".guide-model");
            if (model) model.hidden = true;
            if (playing) { playing.onended = null; playing.onerror = null; playing.pause(); playing = null; }
            root.querySelectorAll(".turn-active").forEach(node => node.classList.remove("turn-active"));
        }
        stopCurrent = stop;
        function save(extra = {}) {
            const p = progress();
            p.guided ||= {};
            state = {...state, step, answers, ...extra};
            p.guided[progressKey] = state;
            saveCourseProgress(p);
        }
        function say(message) { root.querySelector(".guide-status").textContent = message; }
        function button(label, action, parent, primary = false) {
            const b = document.createElement("button");
            b.type = "button";
            b.textContent = label;
            if (primary) b.className = "guide-primary";
            b.onclick = action;
            parent.appendChild(b);
            return b;
        }
        function audio(i, field, next) {
            const clip = clips[i]?.[field], turn = lesson.turns[i];
            if (!clip || clip.text !== turn[field] || clip.speaker !== turn.speaker) {
                say("Lượt này đang chờ cập nhật âm thanh."); return;
            }
            const player = new Audio("lessons/" + clip.file);
            playing = player;
            player.playbackRate = speed;
            const failed = () => {
                if (playing === player) {stop(); say("Chưa tải được âm thanh. Bạn có thể nghe lại hoặc mở Hội thoại gốc của ngày.");}
            };
            player.onerror = failed;
            player.onended = () => { if (playing === player) { playing = null; next(); } };
            player.play().catch(failed);
        }
        function play(i, seq) {
            if (seq !== stopSequence) return;
            root.querySelectorAll(".turn-active").forEach(n => n.classList.remove("turn-active"));
            if (i >= lesson.turns.length) { say("Đã nghe hết hội thoại."); return; }
            root.querySelector('[data-turn="' + i + '"]')?.classList.add("turn-active");
            const turn = lesson.turns[i];
            if (role && role === turn.speaker) {
                waiting = () => { waiting = null; audio(i, "line_target", () => play(i + 1, seq)); };
                say("Đến lượt bạn. Trả lời rồi chọn Nghe câu mẫu.");
                root.querySelector(".guide-model").hidden = false;
            } else {
                say(turn.speaker + " · " + (i + 1) + "/" + lesson.turns.length);
                audio(i, "line_target", () => play(i + 1, seq));
            }
        }
        function go(n) { stop(); step = n; save(); render(); }
        function listen(body, scene) {
            const bar = document.createElement("div"); bar.className = "guide-controls"; body.appendChild(bar);
            button("Nghe cả đoạn", () => { stop(); play(0, stopSequence); }, bar, true);
            button("Dừng", () => { stop(); say("Đã dừng."); }, bar);
            if (window.caches && navigator.serviceWorker) button("Tải bài để học offline", async event => {
                const b = event.currentTarget; b.disabled = true;
                try {
                    const cache = await caches.open("vocab-guided-v1");
                    const courseBase = VOCAB_DATA_CFG.dataBase + "/" + encodeURIComponent(slug);
                    const urls = ["lessons/pilot.json?v=1","lessons/audio.json?v=1","lessons/media/"+key+".webp",
                        VOCAB_DATA_CFG.dataBase+"/index.json", courseBase+"/index.json?v="+COURSE_DATA_VERSION,
                        courseBase+"/day/"+String(lesson.day).padStart(4,"0")+".json?v="+COURSE_DATA_VERSION];
                    for (const clip of clips) for (const file of Object.values(clip)) urls.push("lessons/"+file.file);
                    for (const word of courseDay?.vocab || []) {
                        urls.push(...[word.audio_ref, word.meaning_audio_ref].filter(isCourseRecording).map(ref => courseAudioUrl(ref, slug)));
                    }
                    for (const dialogue of courseDay?.dialogue || []) for (const turn of dialogue.turns || []) {
                        urls.push(...[turn.audio_ref, turn.vi_audio_ref].filter(isCourseRecording).map(ref => courseAudioUrl(ref, slug)));
                    }
                    await cache.addAll([...new Set(urls)]);
                    say("Đã tải bài để học ngoại tuyến.");
                } catch {say("Tải bài chưa xong. Hãy thử lại khi có mạng.");}
                finally {b.disabled=false;}
            }, bar);
            const rate = document.createElement("select"); rate.ariaLabel = "Tốc độ phát";
            for (const s of [0.75, 1, 1.25]) rate.add(new Option(s + "×", s, false, s === speed));
            rate.onchange = () => { speed = Number(rate.value); if (playing) playing.playbackRate = speed; }; bar.appendChild(rate);
            const select = document.createElement("select"); select.ariaLabel = "Vai luyện nói";
            select.add(new Option("Nghe hai vai", ""));
            for (const r of lesson.roles) select.add(new Option("Đóng vai " + r, r));
            select.value = role; select.onchange = () => { stop(); role = select.value; play(0, stopSequence); }; bar.appendChild(select);
            const model = button("Nghe câu mẫu", () => { model.hidden = true; if (waiting) waiting(); }, bar);
            model.className = "guide-model"; model.hidden = true;
            body.appendChild(scene);
            const details = document.createElement("details");
            details.innerHTML = "<summary>Lời thoại và bản dịch</summary>"; body.appendChild(details);
            lesson.turns.forEach((t,i) => {
                const row = document.createElement("div"); row.dataset.turn = i; row.className = "guide-turn";
                row.innerHTML = "<b>" + escapeHtml(t.speaker) + "</b><p lang='" + (slug === "tiếng_nhật" ? "ja" : "en") + "'>" + escapeHtml(t.line_target) + "</p><p>" + escapeHtml(t.line_vi) + "</p>";
                for (const [field,label] of [["line_target","Nghe câu"],["line_vi","Nghe bản dịch"]])
                    button(label, () => {stop();audio(i,field,()=>say("Đã phát xong."));}, row);
                details.appendChild(row);
            });
        }
        function finish() {
            if (lesson.quiz.some(q => answers[q.item_id] === undefined)) { say("Hãy trả lời đủ 5 câu trước khi nộp."); return; }
            if (state.submitted) return;
            const wrong = lesson.quiz.filter(q => answers[q.item_id] !== q.answer_index);
            const score = (5 - wrong.length) * 20;
            const p = progress();
            p.completed_days ||= []; p.quiz_scores ||= {}; p.guided ||= {};
            if (score >= 80 && !p.completed_days.includes(lesson.day)) p.completed_days.push(lesson.day);
            if (score > (p.quiz_scores[lesson.day]?.score ?? -1)) p.quiz_scores[lesson.day] = {score, at:new Date().toISOString()};
            state = {...state, step, answers, submitted:true, score, attempts:[...(state.attempts || []), {at:new Date().toISOString(), score, wrong:wrong.map(q=>q.item_id)}]};
            const srs = _srsLoad(slug);
            for (const q of wrong) {
                const id = "quiz:" + q.item_id;
                srs.cards[id] ||= {due:0, reps:0, interval:0, ef:2.5};
                srs.cards[id].due = Math.min(Date.now(),srs.cards[id].due);
                srs.cards[id].prompt = q.question;
                if (q.listen_turn != null) srs.cards[id].clip = clips[q.listen_turn]?.line_target?.file;
                srs.cards[id].meaning_vi = q.options[q.answer_index];
                srs.cards[id].day = lesson.day;
            }
            _srsSave(slug,srs);
            p.guided[progressKey] = state; saveCourseProgress(p);
            progressBadge.textContent = "Hoàn thành " + p.completed_days.length + "/" + courseTotalDays + " ngày";
            updateDayPicker(lesson.day, lesson);
            render();
        }
        function quiz(body) {
            lesson.quiz.forEach((q,i) => {
                const f = document.createElement("fieldset"); f.className = "guide-question";
                const legend = document.createElement("legend"); legend.textContent = (i+1) + ". " + q.question; f.appendChild(legend);
                if (q.listen_turn != null) button("Nghe câu hỏi", () => { stop(); audio(q.listen_turn,"line_target",()=>{}); }, f);
                q.options.forEach((o,oi) => {
                    const l = document.createElement("label"), radio = document.createElement("input");
                    radio.type = "radio"; radio.name = q.item_id; radio.checked = answers[q.item_id] === oi; radio.disabled = !!state.submitted;
                    radio.onchange = () => { answers[q.item_id] = oi; save(); };
                    l.append(radio, " " + o); f.appendChild(l);
                });
                if (state.submitted && answers[q.item_id] !== q.answer_index) {
                    const note=document.createElement("p"); note.textContent="Đáp án đúng · " + q.options[q.answer_index]; f.appendChild(note);
                }
                body.appendChild(f);
            });
            if (!state.submitted) button("Nộp bài", finish, body, true);
            else {
                say((state.score >= 80 ? "Đã hoàn thành" : "Cần luyện lại") + " · " + state.score/20 + "/5");
                button("Làm lại", () => { answers = {}; save({submitted:false}); go(2); }, body);
            }
        }
        function render() {
            root.innerHTML = '<article class="guide"><h2></h2><p class="guide-goal"></p><nav aria-label="Các bước của bài"></nav><p class="guide-status" role="status"></p><section class="guide-body"></section><div class="guide-reference"></div></article>';
            root.querySelector("h2").textContent = lesson.title;
            root.querySelector(".guide-goal").textContent = lesson.learning_goal;
            const nav = root.querySelector("nav"), body = root.querySelector(".guide-body");
            ["Nghe và nói","Cụm từ","Tự kiểm tra"].forEach((s,i) => {const b=button(s,()=>go(i),nav); if(i===step)b.setAttribute("aria-current","step");});
            if (step === 0) {
                const img = document.createElement("img"); img.src="lessons/media/"+key+".webp"; img.alt=lesson.scene_alt; img.className="guide-scene";
                listen(body, img);
            } else if (step === 1) {
                for (const f of lesson.focus) {
                    const p=document.createElement("p"); p.className="guide-focus"; p.innerHTML="<b>"+escapeHtml(f.word)+"</b> · "+escapeHtml(f.reading)+"<br>"+escapeHtml(f.meaning); body.appendChild(p);
                }
                button("Luyện trả lời",()=>go(2),body,true);
            } else quiz(body);
            button("Hội thoại gốc của ngày", openOriginal, root.querySelector(".guide-reference"));
        }
        render();
    }
    return {find, mount, stop:() => stopCurrent()};
})();

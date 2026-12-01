let username = "";
let ws = null;
let currentRoomCode = "";
let soundEnabled = true;
let turnWarningTimeout = null;
let lastKnownTurn = null;
let currentLang = localStorage.getItem("mc_lang") || "id";

// === KAMUS BILINGUAL (INDONESIA & INGGRIS) ===
const I18N = {
    id: {
        app_subtitle: "Real-Time Multiplayer 2–6 Pemain",
        login_title: "Siap Uji Ingatanmu?",
        login_subtitle: "Main bareng 2 hingga 6 teman secara real-time, kumpulkan poin & rebut podium juara!",
        nick_placeholder: "Masukkan nickname kamu...",
        btn_enter: "Masuk Arena",
        create_room_title: "Buat Room Baru",
        room_name_label: "Nama Room",
        room_name_placeholder: "Contoh: Mabar Seru",
        select_cat_label: "Pilih Kategori Kartu",
        cat_hewan: "Hewan",
        cat_bangun_datar: "Bangun Datar",
        cat_coding: "Bahasa Pemrograman",
        cat_provinsi: "Provinsi",
        cat_buah: "Buah",
        cat_bunga: "Bunga",
        cat_alat_musik: "Alat Musik",
        cat_kendaraan: "Kendaraan",
        cat_makanan: "Makanan",
        cat_anatomi: "Anatomi Tubuh",
        rounds_label: "Jumlah Ronde",
        opt_3_rounds: "3 Ronde (Level 1–3)",
        opt_5_rounds: "5 Ronde (Level 1–5)",
        max_players_label: "Maksimal Player",
        privacy_label: "Privasi Room",
        public_room: "Public Room",
        private_room: "Private Room",
        btn_create_room: "Buat & Masuk Room",
        join_private_title: "Gabung Room Private",
        code_placeholder: "KODE 6 DIGIT",
        btn_join: "Join",
        public_rooms_title: "Room Public Aktif",
        btn_refresh: "🔄 Refresh",
        scoreboard_title: "Global Scoreboard",
        btn_update: "🔄 Update",
        th_rank: "Rank",
        th_player: "Pemain",
        th_points: "Total Poin",
        th_wins: "Juara 1",
        th_games: "Total Main",
        round_word: "Ronde",
        copy_code_hint: "KODE ROOM (Klik Salin)",
        joined_players: "Pemain Bergabung",
        btn_start_game: "🎮 Mulai Permainan Sekarang!",
        wait_host_msg: "⏳ Menunggu minimal 2 pemain & host memulai game...",
        btn_leave_room: "Keluar Room",
        btn_leave_match: "Keluar Permainan",
        hud_level: "LEVEL / RONDE",
        hud_turn: "Giliran",
        hud_pairs: "SISA PASANGAN",
        podium_title: "Podium Juara Pertandingan",
        podium_subtitle: "Skor telah ditambahkan ke Global Scoreboard!",
        btn_back_lobby: "Kembali ke Lobby 🏠",
        sound_on: "Efek suara aktif",
        sound_off: "Efek suara dimatikan",
        err_nick: "⚠️ Masukkan nickname terlebih dahulu!",
        no_public_rooms: "Belum ada room public tersedia. Buat room baru yuk!",
        no_leaderboard: "Belum ada riwayat pertandingan.",
        err_code: "⚠️ Masukkan kode room 6 digit!",
        copied_code: "📋 Kode room {code} berhasil disalin!",
        err_ws: "⚠️ Server Python WebSocket belum dijalankan (python server.py)",
        you_tag: "(Kamu)",
        next_round_toast: "🔥 Naik ke Ronde {round}!",
        match_toast: "✨ {scorer} mendapat poin (+1 Poin)!",
        your_turn: "GILIRANMU SEKARANG!",
        pairs_unit: "Pasang",
        choosing_status: "Sedang memilih...",
        waiting_status: "Menunggu",
        confirm_leave_match: "Yakin ingin keluar dari pertandingan yang sedang berlangsung?",
        left_match_toast: "Kamu keluar dari pertandingan.",
        player_left_toast: "⚠️ {name} keluar dari permainan."
    },
    en: {
        app_subtitle: "Real-Time Multiplayer 2–6 Players",
        login_title: "Ready to Test Your Memory?",
        login_subtitle: "Play with 2 to 6 friends in real-time, collect points & claim the podium!",
        nick_placeholder: "Enter your nickname...",
        btn_enter: "Enter Arena",
        create_room_title: "Create New Room",
        room_name_label: "Room Name",
        room_name_placeholder: "Example: Fun Match",
        select_cat_label: "Select Card Category",
        cat_hewan: "Animals",
        cat_bangun_datar: "2D Shapes",
        cat_coding: "Programming Language",
        cat_provinsi: "Provinces",
        cat_buah: "Fruits",
        cat_bunga: "Flowers",
        cat_alat_musik: "Musical Instruments",
        cat_kendaraan: "Vehicles",
        cat_makanan: "Food",
        cat_anatomi: "Human Anatomy",
        rounds_label: "Number of Rounds",
        opt_3_rounds: "3 Rounds (Level 1–3)",
        opt_5_rounds: "5 Rounds (Level 1–5)",
        max_players_label: "Max Players",
        privacy_label: "Room Privacy",
        public_room: "Public Room",
        private_room: "Private Room",
        btn_create_room: "Create & Enter Room",
        join_private_title: "Join Private Room",
        code_placeholder: "6-DIGIT CODE",
        btn_join: "Join",
        public_rooms_title: "Active Public Rooms",
        btn_refresh: "🔄 Refresh",
        scoreboard_title: "Global Scoreboard",
        btn_update: "🔄 Update",
        th_rank: "Rank",
        th_player: "Player",
        th_points: "Total Points",
        th_wins: "1st Place",
        th_games: "Games Played",
        round_word: "Round",
        copy_code_hint: "ROOM CODE (Click to Copy)",
        joined_players: "Joined Players",
        btn_start_game: "🎮 Start Game Now!",
        wait_host_msg: "⏳ Waiting for at least 2 players & host to start...",
        btn_leave_room: "Leave Room",
        btn_leave_match: "Leave Match",
        hud_level: "LEVEL / ROUND",
        hud_turn: "Turn",
        hud_pairs: "PAIRS LEFT",
        podium_title: "Match Champions Podium",
        podium_subtitle: "Scores have been added to the Global Scoreboard!",
        btn_back_lobby: "Back to Lobby 🏠",
        sound_on: "Sound effects enabled",
        sound_off: "Sound effects muted",
        err_nick: "⚠️ Please enter a nickname first!",
        no_public_rooms: "No public rooms available yet. Create a new room!",
        no_leaderboard: "No match history yet.",
        err_code: "⚠️ Please enter a 6-digit room code!",
        copied_code: "📋 Room code {code} copied to clipboard!",
        err_ws: "⚠️ Python WebSocket server is not running (python server.py)",
        you_tag: "(You)",
        next_round_toast: "🔥 Advancing to Round {round}!",
        match_toast: "✨ {scorer} get a point (+1 Point)!",
        your_turn: "IT'S YOUR TURN!",
        pairs_unit: "Pairs",
        choosing_status: "Choosing...",
        waiting_status: "Waiting",
        confirm_leave_match: "Are you sure you want to leave the ongoing match?",
        left_match_toast: "You left the match.",
        player_left_toast: "⚠️ {name} left the game."
    }
};

function t(key, vars = {}) {
    const dict = I18N[currentLang] || I18N.id;
    let str = dict[key] || I18N.id[key] || key;
    Object.keys(vars).forEach(k => {
        str = str.replace(`{${k}}`, vars[k]);
    });
    return str;
}

function leaveToLogin() {
    if (ws && ws.readyState === WebSocket.OPEN) {
        ws.close();
    }
    ws = null;
    currentRoomCode = "";
    username = "";
    sessionStorage.removeItem("mc_session_user");

    const displayUser = document.getElementById("display-username");
    if (displayUser) displayUser.textContent = "Nickname";

    const nickInput = document.getElementById("username-input");
    if (nickInput) nickInput.value = "";

    document.getElementById("confetti-canvas")?.classList.add("hidden");
    showSection("login-section");
}

const btnLeaveLobby = document.getElementById("btn-leave-lobby");
if (btnLeaveLobby) {
    btnLeaveLobby.addEventListener("click", leaveToLogin);
}

const btnLang = document.getElementById("btn-lang");
if (btnLang) {
    btnLang.addEventListener("click", toggleLanguage);
}

const btnSound = document.getElementById("btn-sound");
if (btnSound) {
    btnSound.addEventListener("click", toggleSound);
}

function applyLanguage() {
    const langLabel = document.getElementById("lang-label");
    if (langLabel) langLabel.textContent = currentLang.toUpperCase();

    document.querySelectorAll("[data-i18n]").forEach(el => {
        const key = el.getAttribute("data-i18n");
        el.textContent = t(key);
    });
    document.querySelectorAll("[data-i18n-placeholder]").forEach(el => {
        const key = el.getAttribute("data-i18n-placeholder");
        el.placeholder = t(key);
    });
}

function toggleLanguage() {
    currentLang = currentLang === "id" ? "en" : "id";
    localStorage.setItem("mc_lang", currentLang);
    applyLanguage();
    if (!document.getElementById("lobby-section").classList.contains("hidden")) {
        loadPublicRooms();
        loadLeaderboard();
    }
}

document.addEventListener("DOMContentLoaded", () => {
    applyLanguage();
    const activeUser = sessionStorage.getItem("mc_session_user");
    if (activeUser) {
        username = activeUser;
        const displayUser = document.getElementById("display-username");
        if (displayUser) displayUser.textContent = username;
        document.querySelector(".user-badge")?.classList.remove("hidden");
        showSection("lobby-section");
        loadPublicRooms();
        loadLeaderboard();
    }
    const playerSelect = document.getElementById("room-max-players");

if (playerSelect) {
    playerSelect.addEventListener("change", updateRoundOptions);
    updateRoundOptions();
}
});

// Web Audio API Sound Synthesizer
const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
function playTone(freq, type = "sine", duration = 0.15, delay = 0, volume = 0.12) {
    if (!soundEnabled) return;

    const play = () => {
        const osc = audioCtx.createOscillator();
        const gain = audioCtx.createGain();

        const startTime = audioCtx.currentTime + delay;

        osc.type = type;
        osc.frequency.setValueAtTime(freq, startTime);

        gain.gain.setValueAtTime(volume, startTime);
        gain.gain.exponentialRampToValueAtTime(0.001, startTime + duration);

        osc.connect(gain);
        gain.connect(audioCtx.destination);

        osc.start(startTime);
        osc.stop(startTime + duration);
    };

    if (audioCtx.state === "suspended") {
        audioCtx.resume().then(play).catch(() => {});
    } else {
        play();
    }
}

const SFX = {
    flip: () => playTone(520, "triangle", 0.08),
    match: () => { playTone(587.33, "sine", 0.15, 0); playTone(880, "sine", 0.25, 0.1); },
    miss: () => { playTone(240, "sawtooth", 0.15, 0); playTone(190, "sawtooth", 0.2, 0.12); },
    win: () => { [523, 659, 784, 1046].forEach((f, i) => playTone(f, "triangle", 0.25, i * 0.12)); },
    warning: () => {
        playTone(1000, "square", 0.15, 0, 0.2);
    },

    timeout: () => {
        playTone(440, "sawtooth", 0.65, 0, 0.25);
        }
    };

function toggleSound() {
    soundEnabled = !soundEnabled;
    const soundBtn = document.getElementById("btn-sound") || document.getElementById("sound-toggle");
    if (soundBtn) soundBtn.textContent = soundEnabled ? "🔊" : "🔇";
    showToast(soundEnabled ? t("sound_on") : t("sound_off"));
}

function showToast(msg) {
    const container = document.getElementById("toast-container");
    const el = document.createElement("div");
    el.className = "toast";
    el.textContent = msg;
    container.appendChild(el);
    setTimeout(() => el.remove(), 3000);
}

function showTurnPopup() {
    const popup = document.createElement("div");

    popup.textContent = t("your_turn") + " — " +
        (currentLang === "id" ? "Silakan buka kartu!" : "Choose your cards!");

    Object.assign(popup.style, {
        position: "fixed",
        top: "50%",
        left: "50%",
        transform: "translate(-50%, -50%)",
        zIndex: "99999",
        background: "linear-gradient(135deg, #2563eb, #7c3aed)",
        color: "#ffffff",
        padding: "20px 28px",
        borderRadius: "16px",
        boxShadow: "0 8px 30px rgba(0,0,0,0.3)",
        fontSize: "17px",
        fontWeight: "800",
        textAlign: "center",
        width: "max-content",
        maxWidth: "85vw"
    });

    document.body.appendChild(popup);

    setTimeout(() => popup.remove(), 2200);
}

function syncTurnNotifications(activeTurn, forcePopup = false) {
    const isMyTurn = activeTurn === username;
    const isNewTurn = lastKnownTurn !== activeTurn;

    if (isMyTurn && (forcePopup || isNewTurn)) {
        showTurnPopup();
    }

    lastKnownTurn = activeTurn;
}

function showSection(id) {
    ["login-section", "lobby-section", "waiting-section", "game-section", "result-section"].forEach(sec => {
        document.getElementById(sec).classList.add("hidden");
    });
    document.getElementById(id).classList.remove("hidden");

    const userBadge = document.querySelector(".user-badge");
    if (userBadge) {
        if (id === "login-section" || !username) {
            userBadge.classList.add("hidden");
        } else {
            userBadge.classList.remove("hidden");
        }
    }
}

function selectCategory(el) {
    document.querySelectorAll(".cat-pill").forEach(p => p.classList.remove("active"));
    el.classList.add("active");
    document.getElementById("room-category").value = el.dataset.val;
}

function selectPrivacy(el) {
    document.querySelectorAll(".priv-btn").forEach(b => b.classList.remove("active"));
    el.classList.add("active");
    document.getElementById("room-privacy").value = el.dataset.val;
}

function enterLobby() {
    const input = document.getElementById("username-input").value.trim();
    if (!input) return showToast(t("err_nick"));
    username = input;
    sessionStorage.setItem("mc_session_user", username); // Ingat selama tab masih terbuka
    const displayUser = document.getElementById("display-username");
    if (displayUser) displayUser.textContent = username;
    document.querySelector(".user-badge")?.classList.remove("hidden");

    showSection("lobby-section");
    loadPublicRooms();
    loadLeaderboard();
}

function updateRoundOptions() {
    const playerSelect = document.getElementById("room-max-players");
    const roundSelect = document.getElementById("room-rounds");

    if (!playerSelect || !roundSelect) return;

    const maxPlayers = Number(playerSelect.value);
    const threeRoundOption = roundSelect.querySelector('option[value="3"]');

    if (maxPlayers >= 5) {
        threeRoundOption.disabled = true;
        threeRoundOption.hidden = true;

        // Otomatis pilih 5 ronde jika sebelumnya memilih 3 ronde
        if (roundSelect.value === "3") {
            roundSelect.value = "5";
        }
    } else {
        threeRoundOption.disabled = false;
        threeRoundOption.hidden = false;
    }
}

async function loadPublicRooms() {
    try {
        const res = await fetch("api.php?action=get_rooms");
        const rooms = await res.json();
        const container = document.getElementById("public-rooms-list");
        container.innerHTML = rooms.length ? "" : `<p style='color:#94a3b8;font-size:13px;'>${t("no_public_rooms")}</p>`;

        rooms.forEach(r => {
            container.innerHTML += `
                <div class="room-card">
                    <div>
                        <strong>${r.room_name}</strong>
                        <div class="room-meta">${r.category.replace(/_/g, " ").toUpperCase()} • ${r.total_rounds} ${t("round_word")} • Max ${r.max_players}P</div>
                    </div>
                    <button class="btn-primary btn-sm" onclick="connectToRoom('${r.room_code}')">${t("btn_join")}</button>
                </div>
            `;
        });
    } catch (e) {
        showToast("Gagal memuat daftar room.");
    }
}

async function loadLeaderboard() {
    try {
        const res = await fetch("api.php?action=get_leaderboard");
        const rows = await res.json();
        const tbody = document.getElementById("global-leaderboard-body");
        tbody.innerHTML = rows.length ? "" : `<tr><td colspan='5' style='text-align:center;color:#94a3b8;'>${t("no_leaderboard")}</td></tr>`;
        rows.forEach((row, idx) => {
            const medal = idx === 0 ? "🥇" : idx === 1 ? "🥈" : idx === 2 ? "🥉" : `#${idx + 1}`;
            tbody.innerHTML += `
                <tr>
                    <td><strong>${medal}</strong></td>
                    <td><strong>${row.username}</strong></td>
                    <td><span style="color:#38bdf8;font-weight:bold;">${row.total_points}</span> Pts</td>
                    <td>${row.total_wins}x</td>
                    <td>${row.games_played}</td>
                </tr>
            `;
        });
    } catch (e) {}
}

async function createRoom() {
    const payload = {
        room_name: document.getElementById("room-name").value.trim() || `Room ${username}`,
        host_name: username,
        category: document.getElementById("room-category").value,
        total_rounds: document.getElementById("room-rounds").value,
        max_players: document.getElementById("room-max-players").value,
        is_private: document.getElementById("room-privacy").value
    };

    const res = await fetch("api.php?action=create_room", {
        method: "POST",
        body: JSON.stringify(payload)
    });
    const data = await res.json();
    if (data.status === "ok") {
        connectToRoom(data.room_code);
    } else {
        showToast(data.message || "Gagal membuat room");
    }
}

async function joinPrivateRoom() {
    const code = document.getElementById("private-code").value.trim().toUpperCase();
    if (!code) return showToast(t("err_code"));
    const res = await fetch(`api.php?action=check_room&code=${code}`);
    const data = await res.json();
    if (data.status === "ok") {
        connectToRoom(code);
    } else {
        showToast("❌ " + data.message);
    }
}

function copyRoomCode() {
    navigator.clipboard.writeText(currentRoomCode);
    showToast(t("copied_code", { code: currentRoomCode }));
}

function connectToRoom(roomCode) {
    currentRoomCode = roomCode;
    ws = new WebSocket("wss://memory-card-production-b28e1491.up.railway.app");

    ws.onopen = () => {
        ws.send(JSON.stringify({
            action: "join_room",
            room_code: roomCode,
            username: username
        }));
    };

    ws.onerror = () => {
        showToast(t("err_ws"));
    };

    ws.onmessage = (event) => {
        const msg = JSON.parse(event.data);

        if (msg.type === "error") {
            showToast("❌ " + msg.msg);
            showSection("lobby-section");
        } 
        else if (msg.type === "room_update") {
            showSection("waiting-section");
            document.getElementById("wait-room-name").textContent = msg.room.name;
            document.getElementById("wait-room-code").textContent = msg.room.code;
            document.getElementById("wait-category").textContent = msg.room.category.replace(/_/g, " ").toUpperCase();
            document.getElementById("wait-rounds").textContent = msg.room.total_rounds;
            document.getElementById("wait-player-count").textContent = msg.room.players.length;
            document.getElementById("wait-max-players").textContent = msg.room.max_players;

            const grid = document.getElementById("wait-players-grid");
            grid.innerHTML = msg.room.players.map((p, i) => `
                <div class="wait-player-card">
                    <div style="font-size:26px;">${i === 0 ? "👑" : "🎮"}</div>
                    <div>${p.name} ${p.name === username ? t("you_tag") : ""}</div>
                </div>
            `).join("");

            if (msg.room.host === username && msg.room.players.length >= 2) {
                document.getElementById("btn-start-game").classList.remove("hidden");
                document.getElementById("wait-host-msg").classList.add("hidden");
            } else {
                document.getElementById("btn-start-game").classList.add("hidden");
                document.getElementById("wait-host-msg").classList.remove("hidden");
            }
        }
        else if (msg.type === "game_started" || msg.type === "next_round") {
            if (msg.type === "next_round") {
                showToast(t("next_round_toast", { round: msg.round }));
            }

            showSection("game-section");

            document.getElementById("game-round").textContent = msg.round;
            document.getElementById("game-total-rounds").textContent = msg.total_rounds;

            syncTurnNotifications(
                msg.turn,
                msg.type === "game_started"
            );

            updateHUD(msg.players, msg.turn, msg.cards);
            preloadRoundImages(msg.cards);
            renderBoard(msg.cards);
        }
        
        else if (msg.type === "turn_warning") {
            if (msg.turn === username) {
                SFX.warning();
            }
        }

        else if (msg.type === "card_flipped") {
            SFX.flip();
            const cardEl = document.getElementById(`card-${msg.index}`);
            if (cardEl) cardEl.classList.add("flipped");
        }
        else if (msg.type === "board_sync") {
            if (msg.event === "match") {
                SFX.match();
                showToast(t("match_toast", { scorer: msg.scorer }));
            } else if (msg.event === "miss") {
                SFX.miss();
            } else if (msg.event === "player_left") {
                showToast(t("player_left_toast", { name: msg.leaver }));
            }
            if (msg.event === "turn_timeout" && lastKnownTurn === username) {
                SFX.timeout();
            }

            syncTurnNotifications(msg.turn);

            updateHUD(msg.players, msg.turn, msg.cards);
            renderBoard(msg.cards);
        }
        else if (msg.type === "game_over") {
            lastKnownTurn = null;
            SFX.win();
            launchConfetti();
            showSection("result-section");
            const podium = document.getElementById("podium-list");
            const medals = ["🥇 #1", "🥈 #2", "🥉 #3", "🏅 #4"];
            podium.innerHTML = msg.ranking.map((p, idx) => `
                <div class="podium-row rank-${idx + 1}">
                    <span><strong>${medals[idx] || `#${idx+1}`}</strong> — ${p.name}</span>
                    <span style="color:#38bdf8;font-weight:bold;">${p.score} Pts</span>
                </div>
            `).join("");
        }
    };
}

function startGame() {
    ws.send(JSON.stringify({ action: "start_game" }));
}

function leaveMatch() {
    if (!confirm(t("confirm_leave_match"))) return;
    if (ws && ws.readyState === WebSocket.OPEN) {
        ws.send(JSON.stringify({ action: "leave_match" }));
        ws.close();
    }
    currentRoomCode = "";
    showToast(t("left_match_toast"));
    showSection("lobby-section");
    loadPublicRooms();
    loadLeaderboard();
}

function updateHUD(players, activeTurn, cards) {
    const turnPill = document.getElementById("turn-indicator");
    const isMyTurn = activeTurn === username;
    turnPill.className = isMyTurn ? "turn-pill my-turn" : "turn-pill";
    document.getElementById("game-turn").textContent = isMyTurn ? t("your_turn") : activeTurn;

    const unmatched = cards.filter(c => !c.matched).length / 2;
    document.getElementById("pairs-remaining").textContent = `${unmatched} ${t("pairs_unit")}`;

    const bar = document.getElementById("scoreboard-bar");
    bar.innerHTML = players.map(p => `
        <div class="player-score-card ${p.name === activeTurn ? 'active' : ''}">
            <div>
                <div style="font-weight:600;">${p.name}</div>
                <small style="color:#94a3b8;">${p.name === activeTurn ? t("choosing_status") : t("waiting_status")}</small>
            </div>
            <div class="pts">${p.score}</div>
        </div>
    `).join("");
}

function preloadRoundImages(cards) {
    if (!Array.isArray(cards)) return;
    const uniqueImgs = [...new Set(cards.map(c => c.img).filter(Boolean))];
    uniqueImgs.forEach(src => {
        const img = new Image();
        img.decoding = "async";
        img.src = src;
    });
}

function renderBoard(cards) {
    const grid = document.getElementById("card-grid");
    if (!grid) return;

    const existingCards = grid.querySelectorAll(".memory-card");
    if (existingCards.length !== cards.length) {
        grid.innerHTML = cards.map(c => `
            <div id="card-${c.index}" class="memory-card ${c.flipped ? 'flipped' : ''} ${c.matched ? 'matched' : ''}" onclick="flipCard(${c.index})">
                <div class="card-inner">
                    <div class="card-front">?</div>
                    <div class="card-back">
                        <img src="${c.img}" alt="${c.label}" decoding="async">
                    </div>
                </div>
            </div>
        `).join("");
        return;
    }

    cards.forEach(c => {
        const el = document.getElementById(`card-${c.index}`);
        if (!el) return;
        el.classList.toggle("flipped", Boolean(c.flipped));
        el.classList.toggle("matched", Boolean(c.matched));
        const img = el.querySelector(".card-back img");
        if (img && img.getAttribute("src") !== c.img) {
            img.src = c.img;
            img.alt = c.label;
        }
    });
}

function flipCard(index) {
    const cardEl = document.getElementById(`card-${index}`);
    if (cardEl && (cardEl.classList.contains("flipped") || cardEl.classList.contains("matched"))) {
        return;
    }
    if (ws && ws.readyState === WebSocket.OPEN) {
        ws.send(JSON.stringify({ action: "flip_card", index: index }));
    }
}

function backToLobby() {
    document.getElementById("confetti-canvas").classList.add("hidden");
    if (ws) ws.close();
    showSection("lobby-section");
    loadPublicRooms();
    loadLeaderboard();
}

function launchConfetti() {
    const canvas = document.getElementById("confetti-canvas");
    canvas.classList.remove("hidden");
    const ctx = canvas.getContext("2d");
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    const pieces = Array.from({ length: 120 }, () => ({
        x: Math.random() * canvas.width,
        y: Math.random() * canvas.height - canvas.height,
        r: Math.random() * 6 + 4,
        c: ["#38bdf8", "#fbbf24", "#22c55e", "#f472b6", "#818cf8"][Math.floor(Math.random() * 5)],
        s: Math.random() * 3 + 2
    }));
    let frame = 0;
    function draw() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        pieces.forEach(p => {
            p.y += p.s;
            ctx.fillStyle = p.c;
            ctx.beginPath();
            ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
            ctx.fill();
        });
        if (++frame < 180) requestAnimationFrame(draw);
        else canvas.classList.add("hidden");
    }
    draw();
}

import asyncio
import json
import random
import time
import os
import websockets
import mysql.connector

def get_db():
    return mysql.connector.connect(
        host=os.environ["MYSQLHOST"],
        port=int(os.environ["MYSQLPORT"]),
        user=os.environ["MYSQLUSER"],
        password=os.environ["MYSQLPASSWORD"],
        database=os.environ["MYSQLDATABASE"]
    )

# Setiap kategori berisi 12 gambar (cukup untuk Ronde 1 s/d Ronde 5 = 12 pasang / 24 kartu)
CARD_DECKS = {
    "hewan": [
        ("h1", "assets/img/kucing.jpg", "assets/img/kucing.jpg", "Kucing"),
        ("h2", "assets/img/anjing.jpg", "assets/img/anjing.jpg", "Anjing"),
        ("h3", "assets/img/monyet.jpg", "assets/img/monyet.jpg", "Monyet"),
        ("h4", "assets/img/singa.jpg", "assets/img/singa.jpg", "Singa"),
        ("h5", "assets/img/berangberang.jpg", "assets/img/berangberang.jpg", "Berang-berang"),
        ("h6", "assets/img/koala.jpg", "assets/img/koala.jpg", "Koala"),
        ("h7", "assets/img/babi.jpg", "assets/img/babi.jpg", "Babi"),
        ("h8", "assets/img/jerapah.jpg", "assets/img/jerapah.jpg", "Jerapah"),
        ("h9", "assets/img/penguin.jpg", "assets/img/penguin.jpg", "Penguin"),
        ("h10", "assets/img/bebek.jpg", "assets/img/bebek.jpg", "Bebek"),
        ("h11", "assets/img/kelinci.jpg", "assets/img/kelinci.jpg", "Kelinci"),
        ("h12", "assets/img/rubah.jpg", "assets/img/rubah.jpg", "Rubah"),
        ("h13", "assets/img/sapi.jpg", "assets/img/sapi.jpg", "Sapi"),
        ("h14", "assets/img/domba.jpg", "assets/img/domba.jpg", "Domba"),
        ("h15", "assets/img/ayam.jpg", "assets/img/ayam.jpg", "Ayam"),
    ],
    "bangun_datar": [
        ("b1", "assets/img/persegi.png", "assets/img/persegi.png", "Persegi"),
        ("b2", "assets/img/lingkaran.png", "assets/img/lingkaran.png", "Lingkaran"),
        ("b3", "assets/img/segitiga.png", "assets/img/segitiga.png", "Segitiga"),
        ("b4", "assets/img/trapesium.png", "assets/img/trapesium.png", "Trapesium"),
        ("b5", "assets/img/belah_ketupat.png", "assets/img/belah_ketupat.png", "Belah Ketupat"),
        ("b6", "assets/img/jajar_genjang.png", "assets/img/jajar_genjang.png", "Jajar Genjang"),
        ("b7", "assets/img/segi_lima.png", "assets/img/segi_lima.png", "Segi Lima"),
        ("b8", "assets/img/segi_enam.png", "assets/img/segi_enam.png", "Segi Enam"),
        ("b9", "assets/img/oval.png", "assets/img/oval.png", "Oval"),
        ("b10", "assets/img/bintang.png", "assets/img/bintang.png", "Bintang"),
        ("b11", "assets/img/layang_layang.png", "assets/img/layang_layang.png", "Layang-layang"),
        ("b12", "assets/img/segi_tujuh.png", "assets/img/segi_tujuh.png", "Segi Tujuh"),
        ("b13", "assets/img/segi_delapan.png", "assets/img/segi_delapan.png", "Segi Delapan"),
        ("b14", "assets/img/segi_sembilan.png", "assets/img/segi_sembilan.png", "Segi Sembilan"),
        ("b15", "assets/img/persegi_panjang.png", "assets/img/persegi_panjang.png", "Persegi Panjang"),
    ],
    "bahasa_pemrograman": [
        ("p1", "assets/img/python.jpg", "assets/img/teks_python.png", "Python"),
        ("p2", "assets/img/php.jpg", "assets/img/teks_php.png", "PHP"),
        ("p3", "assets/img/js.jpg", "assets/img/teks_js.png", "JavaScript"),
        ("p4", "assets/img/java.jpg", "assets/img/teks_java.png", "Java"),
        ("p5", "assets/img/cpp.jpg", "assets/img/teks_cpp.png", "C++"),
        ("p6", "assets/img/html.jpg", "assets/img/teks_html.png", "HTML"),
        ("p7", "assets/img/css.jpg", "assets/img/teks_css.png", "CSS"),
        ("p8", "assets/img/rust.jpg", "assets/img/teks_rust.png", "Rust"),
        ("p9", "assets/img/c.jpg", "assets/img/teks_c.png", "C"),
        ("p10", "assets/img/sql.jpg", "assets/img/teks_sql.png", "MySQL"),
        ("p11", "assets/img/typescript.jpg", "assets/img/teks_ts.png", "TypeScript"),
        ("p12", "assets/img/kotlin.jpg", "assets/img/teks_kotlin.png", "Kotlin"),
        ("p13", "assets/img/swift.jpg", "assets/img/teks_swift.png", "Swift"),
        ("p14", "assets/img/dart.jpg", "assets/img/teks_dart.png", "Dart"),
        ("p15", "assets/img/ruby.jpg", "assets/img/teks_ruby.png", "Ruby"),
    ],
    "provinsi": [
        ("k1", "assets/img/khatulistiwa.jpeg", "assets/img/teks_kalbar.png", "Kalimantan Barat"),
        ("k2", "assets/img/monas.jpeg", "assets/img/teks_jakarta.png", "D.K.I Jakarta"),
        ("k3", "assets/img/tugu_jogja.jpeg", "assets/img/teks_jogja.png", "D.I Yogyakarta"),
        ("k4", "assets/img/gedung_sate.jpeg", "assets/img/teks_jabar.png", "Jawa Barat"),
        ("k5", "assets/img/tugu_surabaya.jpeg", "assets/img/teks_jatim.png", "Jawa Timur"),
        ("k6", "assets/img/candi_borobudur.jpeg", "assets/img/teks_jateng.png", "Jawa Tengah"),
        ("k7", "assets/img/jam_gadang.jpeg", "assets/img/teks_sumbar.png", "Sumatera Barat"),
        ("k8", "assets/img/ampera.jpg", "assets/img/teks_sumsel.png", "Sumatra Selatan"),
        ("k9", "assets/img/danau_toba.jpg", "assets/img/teks_sumut.png", "Sumatera Utara"),
        ("k10", "assets/img/tugu_raflesia.jpg", "assets/img/teks_bengkulu.png", "Bengkulu"),
        ("k11", "assets/img/menara_siger.jpg", "assets/img/teks_lampung.png", "Lampung"),
        ("k12", "assets/img/raja_ampat.jpg", "assets/img/teks_papua.png", "Papua"),
        ("k13", "assets/img/gwk_bali.jpg", "assets/img/teks_bali.png", "Bali"),
        ("k14", "assets/img/labuan_bajo.jpg", "assets/img/teks_ntt.png", "Nusa Tenggara Timur"),
        ("k15", "assets/img/toraja.jpg", "assets/img/teks_sulsel.png", "Sulawesi Selatan"),
    ],
    "buah": [
        ("f1", "assets/img/apel.jpg", "assets/img/apel.jpg", "Apel"),
        ("f2", "assets/img/pisang.jpg", "assets/img/pisang.jpg", "Pisang"),
        ("f3", "assets/img/jeruk.jpg", "assets/img/jeruk.jpg", "Jeruk"),
        ("f4", "assets/img/semangka.jpg", "assets/img/semangka.jpg", "Semangka"),
        ("f5", "assets/img/stroberi.jpg", "assets/img/stroberi.jpg", "Stroberi"),
        ("f6", "assets/img/nanas.jpg", "assets/img/nanas.jpg", "Nanas"),
        ("f7", "assets/img/anggur.jpg", "assets/img/anggur.jpg", "Anggur"),
        ("f8", "assets/img/mangga.jpg", "assets/img/mangga.jpg", "Mangga"),
        ("f9", "assets/img/pir.jpg", "assets/img/pir.jpg", "Pir"),
        ("f10", "assets/img/ceri.jpg", "assets/img/ceri.jpg", "Ceri"),
        ("f11", "assets/img/kiwi.jpg", "assets/img/kiwi.jpg", "Kiwi"),
        ("f12", "assets/img/durian.jpg", "assets/img/durian.jpg", "Durian"),
        ("f13", "assets/img/markisa.jpg", "assets/img/markisa.jpg", "Markisa"),
        ("f14", "assets/img/naga.jpg", "assets/img/naga.jpg", "Buah Naga"),
        ("f15", "assets/img/rambutan.jpg", "assets/img/rambutan.jpg", "Rambutan"),
    ],
    "bunga": [
        ("t1", "assets/img/mawar.jpg", "assets/img/teks_mawar.png", "Mawar"),
        ("t2", "assets/img/matahari.jpg", "assets/img/teks_matahari.png", "Bunga Matahari"),
        ("t3", "assets/img/melati.jpg", "assets/img/teks_melati.png", "Melati"),
        ("t4", "assets/img/anggrek.jpg", "assets/img/teks_anggrek.png", "Anggrek"),
        ("t5", "assets/img/tulip.jpg", "assets/img/teks_tulip.png", "Tulip"),
        ("t6", "assets/img/sakura.jpg", "assets/img/teks_sakura.png", "Sakura"),
        ("t7", "assets/img/teratai.jpg", "assets/img/teks_teratai.png", "Teratai"),
        ("t8", "assets/img/lavender.jpg", "assets/img/teks_lavender.png", "Lavender"),
        ("t9", "assets/img/lili.jpg", "assets/img/teks_lili.png", "Lili"),
        ("t10", "assets/img/raflesia.jpg", "assets/img/teks_raflesia.png", "Rafflesia"),
        ("t11", "assets/img/dandelion.jpg", "assets/img/teks_dandelion.png", "Dandelion"),
        ("t12", "assets/img/daisy.jpg", "assets/img/teks_daisy.png", "Daisy"),
        ("t13", "assets/img/edelweiss.jpg", "assets/img/teks_edelweiss.png", "Edelweiss"),
        ("t14", "assets/img/bugenvil.jpg", "assets/img/teks_bugenvil.png", "Bugenvil"),
        ("t15", "assets/img/kamboja.jpg", "assets/img/teks_kamboja.png", "Kamboja"),
    ],
    "alat_musik": [
        ("m1", "assets/img/gitar.jpg", "assets/img/gitar.jpg", "Gitar"),
        ("m2", "assets/img/piano.jpg", "assets/img/piano.jpg", "Piano"),
        ("m3", "assets/img/drum.jpg", "assets/img/drum.jpg", "Drum"),
        ("m4", "assets/img/biola.jpg", "assets/img/biola.jpg", "Biola"),
        ("m5", "assets/img/saksofon.jpg", "assets/img/saksofon.jpg", "Saksofon"),
        ("m6", "assets/img/terompet.jpg", "assets/img/terompet.jpg", "Terompet"),
        ("m7", "assets/img/seruling.jpg", "assets/img/seruling.jpg", "Seruling"),
        ("m8", "assets/img/angklung.jpg", "assets/img/angklung.jpg", "Angklung"),
        ("m9", "assets/img/harpa.jpg", "assets/img/harpa.jpg", "Harpa"),
        ("m10", "assets/img/kecapi.jpg", "assets/img/kecapi.jpg", "Kecapi"),
        ("m11", "assets/img/kolintang.jpg", "assets/img/kolintang.jpg", "Kolintang"),
        ("m12", "assets/img/harmonika.jpg", "assets/img/harmonika.jpg", "Harmonika"),
        ("m13", "assets/img/tifa.jpg", "assets/img/tifa.jpg", "Tifa"),
        ("m14", "assets/img/gendang.jpg", "assets/img/gendang.jpg", "Gendang"),
        ("m15", "assets/img/sasando.jpg", "assets/img/sasando.jpg", "Sasando"),
    ],
    "kendaraan": [
        ("v1", "assets/img/mobil.jpg", "assets/img/mobil.jpg", "Mobil"),
        ("v2", "assets/img/motor.jpg", "assets/img/motor.jpg", "Motor"),
        ("v3", "assets/img/sepeda.jpg", "assets/img/sepeda.jpg", "Sepeda"),
        ("v4", "assets/img/bus.jpg", "assets/img/bus.jpg", "Bus"),
        ("v5", "assets/img/truk.jpg", "assets/img/truk.jpg", "Truk"),
        ("v6", "assets/img/kereta.jpg", "assets/img/kereta.jpg", "Kereta Api"),
        ("v7", "assets/img/pesawat.jpg", "assets/img/pesawat.jpg", "Pesawat"),
        ("v8", "assets/img/helikopter.jpg", "assets/img/helikopter.jpg", "Helikopter"),
        ("v9", "assets/img/kapal.jpg", "assets/img/kapal.jpg", "Kapal Laut"),
        ("v10", "assets/img/ambulans.jpg", "assets/img/ambulans.jpg", "Ambulans"),
        ("v11", "assets/img/angkot.jpg", "assets/img/angkot.jpg", "Pemadam"),
        ("v12", "assets/img/delman.jpg", "assets/img/delman.jpg", "Delman"),
        ("v13", "assets/img/sampan.jpg", "assets/img/sampan.jpg", "Sampan"),
        ("v14", "assets/img/bajaj.jpg", "assets/img/bajaj.jpg", "Bajaj"),
        ("v15", "assets/img/becak.jpg", "assets/img/becak.jpg", "Becak"),
    ],
    "makanan": [
        ("fd1", "assets/img/burger.jpg", "assets/img/burger.jpg", "Burger"),
        ("fd2", "assets/img/pizza.jpg", "assets/img/pizza.jpg", "Pizza"),
        ("fd3", "assets/img/sushi.jpg", "assets/img/sushi.jpg", "Sushi"),
        ("fd4", "assets/img/mie.jpg", "assets/img/mie.jpg", "Mie"),
        ("fd5", "assets/img/nasgor.jpg", "assets/img/nasgor.jpg", "Nasi Goreng"),
        ("fd6", "assets/img/sate.jpg", "assets/img/sate.jpg", "Sate"),
        ("fd7", "assets/img/salad.jpg", "assets/img/salad.jpg", "Salad"),
        ("fd8", "assets/img/donat.jpg", "assets/img/donat.jpg", "Donat"),
        ("fd9", "assets/img/eskrim.jpg", "assets/img/eskrim.jpg", "Es Krim"),
        ("fd10", "assets/img/amgor.jpg", "assets/img/amgor.jpg", "Ayam Goreng"),
        ("fd11", "assets/img/keripik.jpg", "assets/img/keripik.jpg", "Keripik"),
        ("fd12", "assets/img/cookies.jpg", "assets/img/cookies.jpg", "Cookies"),
        ("fd13", "assets/img/coklat.jpg", "assets/img/coklat.jpg", "Coklat"),
        ("fd14", "assets/img/popcorn.jpg", "assets/img/popcorn.jpg", "Popcorn"),
        ("fd15", "assets/img/pancake.jpg", "assets/img/pancake.jpg", "Pancake"),
    ],
    "anatomi": [
        ("a1", "assets/img/otak.jpg", "assets/img/teks_otak.png", "Otak"),
        ("a2", "assets/img/jantung.jpg", "assets/img/teks_jantung.png", "Jantung"),
        ("a3", "assets/img/paruparu.jpg", "assets/img/teks_paruparu.png", "Paru-paru"),
        ("a4", "assets/img/lambung.jpg", "assets/img/teks_lambung.png", "Lambung"),
        ("a5", "assets/img/pankreas.jpg", "assets/img/teks_pankreas.png", "Pankreas"),
        ("a6", "assets/img/ginjal.jpg", "assets/img/teks_ginjal.png", "Ginjal"),
        ("a7", "assets/img/mata.jpg", "assets/img/teks_mata.png", "Mata"),
        ("a8", "assets/img/telinga.jpg", "assets/img/teks_telinga.png", "Telinga"),
        ("a9", "assets/img/rusuk.jpg", "assets/img/teks_rusuk.png", "Tulang Rusuk"),
        ("a10", "assets/img/mulut.jpg", "assets/img/teks_mulut.png", "Mulut"),
        ("a11", "assets/img/jari.jpg", "assets/img/teks_jari.png", "Tulang Jari"),
        ("a12", "assets/img/usus.jpg", "assets/img/teks_usus.png", "Usus"),
        ("a13", "assets/img/kulit.jpg", "assets/img/teks_kulit.png", "Kulit"),
        ("a14", "assets/img/hati.jpg", "assets/img/teks_hati.png", "Hati"),
        ("a15", "assets/img/tengkorak.jpg", "assets/img/teks_tengkorak.png", "Tengkorak"),
    ]
}

ROOMS = {}
TURN_TIMEOUT_SECONDS = 15.0
TURN_WARNING_SECONDS = 10.0
TURN_TIMERS = {}
TURN_WARNING_TIMERS = {}

def cancel_turn_timer(room_code):
    current_task = asyncio.current_task()

    for timers in (TURN_TIMERS, TURN_WARNING_TIMERS):
        task = timers.pop(room_code, None)

        if task and not task.done() and task != current_task:
            task.cancel()


async def run_turn_timer(room_code):
    try:
        loop = asyncio.get_running_loop()
        deadline = loop.time() + TURN_TIMEOUT_SECONDS

        # Beep pada sisa waktu 5, 4, 3, 2, dan 1 detik
        for remaining in range(5, 0, -1):
            target = deadline - remaining
            await asyncio.sleep(max(0, target - loop.time()))

            room = ROOMS.get(room_code)

            if not room or room["status"] != "playing" or not room["players"]:
                return

            await broadcast(room_code, {
                "type": "turn_warning",
                "turn": room["players"][room["turn_idx"]]["name"]
            })

        # Tunggu tepat sampai batas 15 detik
        await asyncio.sleep(max(0, deadline - loop.time()))

        room = ROOMS.get(room_code)

        if not room or room["status"] != "playing" or not room["players"]:
            return

        for idx in room["flipped_indices"]:
            if 0 <= idx < len(room["cards"]) and not room["cards"][idx]["matched"]:
                room["cards"][idx]["flipped"] = False

        room["flipped_indices"] = []
        room["lock_board"] = False
        room["turn_idx"] = (room["turn_idx"] + 1) % len(room["players"])

        TURN_TIMERS.pop(room_code, None)

        schedule_turn_timer(room_code)

        await broadcast(room_code, {
            "type": "board_sync",
            "cards": room["cards"],
            "turn": room["players"][room["turn_idx"]]["name"],
            "players": [{"name": p["name"], "score": p["score"]} for p in room["players"]],
            "event": "turn_timeout",
            "turn_started_at": room["turn_started_at"]
        })

    except asyncio.CancelledError:
        pass

def schedule_turn_timer(room_code):
    cancel_turn_timer(room_code)

    room = ROOMS.get(room_code)

    if room and room["status"] == "playing" and len(room["players"]) >= 2:
        room["turn_started_at"] = int(time.time() * 1000)

        TURN_TIMERS[room_code] = asyncio.create_task(
            run_turn_timer(room_code)
        )

def generate_board(category, round_num):
    deck = CARD_DECKS.get(category, CARD_DECKS["hewan"])
    num_pairs = min(2 + (round_num * 2), len(deck))
    pool = random.sample(deck, num_pairs)
    cards = []
    for pair_id, img_a, img_b, label in pool:
        cards.append({"pair_id": pair_id, "img": img_a, "label": label, "matched": False, "flipped": False})
        cards.append({"pair_id": pair_id, "img": img_b, "label": label, "matched": False, "flipped": False})
    random.shuffle(cards)
    for idx, c in enumerate(cards):
        c["index"] = idx
    return cards

async def broadcast(room_code, message):
    if room_code not in ROOMS:
        return
    room = ROOMS[room_code]
    for p in room["players"]:
        try:
            await p["ws"].send(json.dumps(message))
        except:
            pass

def save_final_scores(players_sorted):
    db = get_db()
    cursor = db.cursor()
    for rank, p in enumerate(players_sorted):
        is_win = 1 if rank == 0 else 0
        sql = """
            INSERT INTO leaderboard (username, total_points, total_wins, games_played)
            VALUES (%s, %s, %s, 1)
            ON DUPLICATE KEY UPDATE
                total_points = total_points + VALUES(total_points),
                total_wins = total_wins + VALUES(total_wins),
                games_played = games_played + 1
        """
        cursor.execute(sql, (p["name"], p["score"], is_win))
    db.commit()
    cursor.close()
    db.close()

async def finish_game_and_cleanup(room_code, room):
    cancel_turn_timer(room_code)
    room["status"] = "finished"
    ranking = sorted(
        [{"name": p["name"], "score": p["score"]} for p in room["players"]],
        key=lambda x: x["score"],
        reverse=True
    )
    save_final_scores(ranking)

    db = get_db()
    cur = db.cursor()
    cur.execute("DELETE FROM rooms WHERE room_code = %s", (room_code,))
    db.commit()
    cur.close()
    db.close()

    await broadcast(room_code, {
        "type": "game_over",
        "ranking": ranking
    })

async def handle_client(websocket):
    current_room = None
    player_name = None

    try:
        async for raw_msg in websocket:
            data = json.loads(raw_msg)
            action = data.get("action")

            if action == "join_room":
                room_code = data["room_code"]
                player_name = data["username"]
                current_room = room_code

                if room_code not in ROOMS:
                    db = get_db()
                    cur = db.cursor(dictionary=True)
                    cur.execute("SELECT * FROM rooms WHERE room_code = %s", (room_code,))
                    r_db = cur.fetchone()
                    cur.close()
                    db.close()

                    if not r_db:
                        await websocket.send(json.dumps({"type": "error", "msg": "Room tidak ditemukan"}))
                        continue

                    ROOMS[room_code] = {
                        "code": room_code,
                        "name": r_db["room_name"],
                        "host": r_db["host_name"],
                        "category": r_db["category"],
                        "total_rounds": r_db["total_rounds"],
                        "max_players": r_db["max_players"],
                        "current_round": 1,
                        "status": "waiting",
                        "players": [],
                        "turn_idx": 0,
                        "cards": [],
                        "flipped_indices": [],
                        "lock_board": False
                    }

                room = ROOMS[room_code]
                if len(room["players"]) >= room["max_players"]:
                    await websocket.send(json.dumps({"type": "error", "msg": "Room sudah penuh!"}))
                    continue

                room["players"].append({"name": player_name, "score": 0, "ws": websocket})
                
                db = get_db()
                cur = db.cursor()
                cur.execute(
                    "UPDATE rooms SET current_players = %s WHERE room_code = %s",
                    (len(room["players"]), room_code)
                )
                db.commit()
                cur.close()
                db.close()
                
                await broadcast(room_code, {
                    "type": "room_update",
                    "room": {
                        "code": room["code"],
                        "name": room["name"],
                        "host": room["host"],
                        "category": room["category"],
                        "total_rounds": room["total_rounds"],
                        "max_players": room["max_players"],
                        "status": room["status"],
                        "players": [{"name": p["name"], "score": p["score"]} for p in room["players"]]
                    }
                })

            elif action == "start_game":
                room = ROOMS.get(current_room)
                if room and len(room["players"]) >= 2:

                    # Validasi jumlah ronde untuk room 5–6 player
                    if room["max_players"] >= 5 and room["total_rounds"] != 5:
                        await websocket.send(json.dumps({
                            "type": "error",
                            "msg": "Room dengan 5 atau 6 player harus menggunakan 5 ronde."
                        }))
                        continue

                    room["status"] = "playing"
                    room["current_round"] = 1
                    room["cards"] = generate_board(room["category"], 1)
                    
                    db = get_db()
                    cur = db.cursor()
                    cur.execute("UPDATE rooms SET status = 'playing' WHERE room_code = %s", (current_room,))
                    db.commit()
                    cur.close()
                    db.close()

                    schedule_turn_timer(current_room)

                    await broadcast(current_room, {
                        "type": "game_started",
                        "round": room["current_round"],
                        "total_rounds": room["total_rounds"],
                        "cards": room["cards"],
                        "turn": room["players"][room["turn_idx"]]["name"],
                        "players": [{"name": p["name"], "score": p["score"]} for p in room["players"]],
                        "turn_started_at": room["turn_started_at"]
                    })

            elif action == "leave_match":
                await websocket.close()
                break

            elif action == "flip_card":
                room = ROOMS.get(current_room)
                if not room or room["lock_board"] or room["status"] != "playing":
                    continue

                if room["players"][room["turn_idx"]]["name"] != player_name:
                    continue

                if (time.time() * 1000 - room["turn_started_at"]) >= TURN_TIMEOUT_SECONDS * 1000:
                    continue

                idx = data["index"]
                card = room["cards"][idx]
                if card["flipped"] or card["matched"]:
                    continue

                card["flipped"] = True
                room["flipped_indices"].append(idx)

                await broadcast(current_room, {
                    "type": "card_flipped",
                    "index": idx,
                    "img": card["img"],
                    "label": card["label"]
                })

                if len(room["flipped_indices"]) == 2:
                    cancel_turn_timer(current_room)
                    room["lock_board"] = True
                    await asyncio.sleep(0.95)

                    i1, i2 = room["flipped_indices"]
                    c1, c2 = room["cards"][i1], room["cards"][i2]
                    is_match = False

                    if c1["pair_id"] == c2["pair_id"]:
                        c1["matched"] = True
                        c2["matched"] = True
                        room["players"][room["turn_idx"]]["score"] += 1
                        is_match = True
                    else:
                        c1["flipped"] = False
                        c2["flipped"] = False
                        room["turn_idx"] = (room["turn_idx"] + 1) % len(room["players"])

                    room["flipped_indices"] = []
                    room["lock_board"] = False

                    if all(c["matched"] for c in room["cards"]):
                        if room["current_round"] < room["total_rounds"]:
                            room["current_round"] += 1
                            room["cards"] = generate_board(room["category"], room["current_round"])
                            schedule_turn_timer(current_room)
                            await broadcast(current_room, {
                                "type": "next_round",
                                "round": room["current_round"],
                                "total_rounds": room["total_rounds"],
                                "cards": room["cards"],
                                "turn": room["players"][room["turn_idx"]]["name"],
                                "players": [{"name": p["name"], "score": p["score"]} for p in room["players"]],
                                "turn_started_at": room["turn_started_at"]
                            })
                        else:
                            await finish_game_and_cleanup(current_room, room)
                    else:
                        schedule_turn_timer(current_room)
                        await broadcast(current_room, {
                            "type": "board_sync",
                            "cards": room["cards"],
                            "turn": room["players"][room["turn_idx"]]["name"],
                            "players": [{"name": p["name"], "score": p["score"]} for p in room["players"]],
                            "event": "match" if is_match else "miss",
                            "pair_indices": [i1, i2],
                            "scorer": player_name if is_match else None,
                            "turn_started_at": room["turn_started_at"]
                        })

    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        if current_room and current_room in ROOMS:
            room = ROOMS[current_room]
            leaver_name = player_name or "Pemain"
            room["players"] = [p for p in room["players"] if p["ws"] != websocket]

            db = get_db()
            cur = db.cursor()
            cur.execute(
                "UPDATE rooms SET current_players = %s WHERE room_code = %s",
                (len(room["players"]), current_room)
            )
            db.commit()
            cur.close()
            db.close()
            
            if not room["players"]:
                cancel_turn_timer(current_room)
                db = get_db()
                cur = db.cursor()
                cur.execute("DELETE FROM rooms WHERE room_code = %s", (current_room,))
                db.commit()
                cur.close()
                db.close()
                del ROOMS[current_room]
            elif room["status"] == "playing":
                if len(room["players"]) < 2:
                    await finish_game_and_cleanup(current_room, room)
                else:
                    room["turn_idx"] = room["turn_idx"] % len(room["players"])
                    for i in room["flipped_indices"]:
                        if not room["cards"][i]["matched"]:
                            room["cards"][i]["flipped"] = False
                    room["flipped_indices"] = []
                    room["lock_board"] = False
                    await broadcast(current_room, {
                        "type": "board_sync",
                        "cards": room["cards"],
                        "turn": room["players"][room["turn_idx"]]["name"],
                        "players": [{"name": p["name"], "score": p["score"]} for p in room["players"]],
                        "event": "player_left",
                        "leaver": leaver_name
                    })
                    schedule_turn_timer(current_room)
            else:
                room["host"] = room["players"][0]["name"]
                await broadcast(current_room, {
                    "type": "room_update",
                    "room": {
                        "code": room["code"],
                        "name": room["name"],
                        "host": room["host"],
                        "category": room["category"],
                        "total_rounds": room["total_rounds"],
                        "max_players": room["max_players"],
                        "status": room["status"],
                        "players": [{"name": p["name"], "score": p["score"]} for p in room["players"]]
                    }
                })

async def main():
    print("WebSocket Memory Game Server berjalan di ws://0.0.0.0:8765")
    async with websockets.serve(handle_client, "0.0.0.0", 8765):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())

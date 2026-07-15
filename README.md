# DCBot - Discord Economy Bot

Bot Discord Python dengan sistem ekonomi, jabatan kerja, toko, casino, dan admin tools.
Mendukung **slash commands** (`/`) dan **prefix** (`!`).

## Fitur

- **Ekonomi**: saldo, kerja (30 detik cooldown), profile, rob, daily, transfer, leaderboard
- **Jabatan**: promosi berdasarkan **jumlah kerja** (bukan EXP)
- **Toko**: boost kerja, cooldown reduce, lucky charm, tiket kerja
- **Casino**: Slot, Coinflip, Roulette, Blackjack
- **Admin**: add/remove/set uang, set jabatan, add kerja, reset cooldown, give item

## Setup

1. Buat bot di https://discord.com/developers/applications
2. Aktifkan **Message Content Intent**
3. Install & jalankan:

```bash
pip install -r requirements.txt
copy .env.example .env
```

Edit `.env`:
```
DISCORD_TOKEN=token_bot_kamu
ADMIN_IDS=discord_user_id_kamu
```

```bash
python bot.py
```

Slash commands bisa butuh beberapa menit sampai muncul di Discord.

## Perintah Utama

| Slash | Prefix | Deskripsi |
|-------|--------|-----------|
| `/profile` | `!profile` | Profil lengkap + total kerja |
| `/kerja` | `!kerja` | Kerja (cooldown 30 detik) |
| `/rob @user` | `!rob @user` | Rampok player lain |
| `/roulette` | `!roulette` | Roulette merah/hitam/hijau/angka |
| `/addduit` | `!addduit` | [Admin] tambah uang |

## Promosi Jabatan (berdasarkan kerja)

| Jabatan | Gaji | Kerja dibutuhkan |
|---------|------|------------------|
| 😴 Pengangguran | 50-100 | 0 |
| 🗑️ Mulung | 120-250 | 100 |
| ⛏️ Nambang | 250-500 | 500 |
| 💎 Mining | 500-1.000 | 1.000 |
| 👷 Supervisor | 1.000-2.000 | 2.500 |
| 📋 Manager | 2.000-4.000 | 5.000 |
| 👔 CEO | 4.000-8.000 | 10.000 |

## Admin Commands

Butuh `ADMIN_IDS` di `.env` atau role Administrator di server.

- `/addduit @user jumlah` — tambah uang
- `/removeduit @user jumlah` — kurangi uang
- `/setduit @user jumlah` — set saldo
- `/setjabatan @user level` — set jabatan (0-6)
- `/addkerja @user jumlah` — tambah hitungan kerja
- `/resetcooldown @user [kerja/rob/daily/semua]`
- `/giveitem @user item_id jumlah`
- `/resetuser @user` — reset data player

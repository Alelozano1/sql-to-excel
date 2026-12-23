# SQL to Excel: self-service data extraction app

A small desktop app that lets non-technical colleagues pull data from a SQL database into Excel by themselves. They paste a list of IDs, click **Export**, and the spreadsheet opens on their Desktop.

> **Context:** I built the original version at a previous job, where colleagues used to ask me for every SQL extract. With the app, they ran the extracts themselves, and I was no longer a bottleneck. This repository is a clean re-implementation for my portfolio. It uses a fake demo database and no company code or data.

## The problem
Every request followed the same routine: someone sent a list of order IDs, I ran the query, exported the result and sent the file back. It was repetitive work for me and a wait for them.

## The solution
- A simple window: choose the lookup type, paste the IDs, then click Export
- The query runs with **bound parameters**, so pasted input can never change the SQL
- The `.xlsx` is saved with a timestamp to the Desktop and opens automatically
- Database credentials come from an environment variable (`.env`), never from the code
- Any SQLAlchemy-supported database works: MySQL, PostgreSQL, SQL Server, SQLite

## Run it
```bash
pip install -r requirements.txt
python create_demo_db.py   # creates demo.db with fake data
python app.py              # try IDs 1001 to 1100, or coupons PROMO001 to PROMO010
```

To use a real database, copy `.env.example` to `.env` and set `DATABASE_URL`.

To share the app with people who don't have Python, package it as a single Windows `.exe`:
```bash
pip install pyinstaller
pyinstaller --onefile --windowed app.py
```

## Project structure
| File | Purpose |
|---|---|
| `app.py` | Desktop interface (Tkinter) |
| `exporter.py` | Query, parameter binding and Excel export |
| `create_demo_db.py` | Builds a demo SQLite database with fake data |

## Stack
Python · SQL · SQLAlchemy · pandas · Tkinter

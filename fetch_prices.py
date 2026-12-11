#!/usr/bin/env python3
"""Scarica i prezzi di chiusura degli ETF da Yahoo Finance e scrive prices.json.

Uso:
    pip install yfinance
    python fetch_prices.py

Yahoo Finance non ha un'API ufficiale: se smette di funzionare, lo script
segnala l'errore nel campo "errors" e l'app permette di inserire il prezzo a mano.
"""
import datetime
import json
import pathlib

import yfinance as yf

HERE = pathlib.Path(__file__).resolve().parent
etfs = json.loads((HERE / "etfs.json").read_text(encoding="utf-8"))

out = {
    "updated": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes"),
    "prices": {},
    "errors": [],
}

for e in etfs:
    if not e.get("yahoo") or not e.get("isin"):
        continue
    try:
        hist = yf.Ticker(e["yahoo"]).history(period="5d")
        closes = hist["Close"].dropna()
        if closes.empty:
            raise ValueError("nessun dato restituito")
        out["prices"][e["isin"]] = {
            "price": round(float(closes.iloc[-1]), 4),
            "source": e["yahoo"],
            "date": str(closes.index[-1].date()),
        }
    except Exception as exc:  # rete, ticker errato, Yahoo non risponde
        out["errors"].append({"isin": e["isin"], "ticker": e["yahoo"], "error": str(exc)})

(HERE / "prices.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"Prezzi aggiornati: {len(out['prices'])}, errori: {len(out['errors'])}")

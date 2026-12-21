import sqlite3, json, datetime
import pandas as pd

def _run(sql, args=()):
    con = sqlite3.connect("history.db", timeout=10)
    try:
        with con:
            con.execute("CREATE TABLE IF NOT EXISTS history(id INTEGER PRIMARY KEY, date TEXT, crop TEXT, soil TEXT, fertilizer TEXT)")
            return con.execute(sql, args).fetchall()
    finally:
        con.close()

def save(crop, soil, fertilizer):
    _run("INSERT INTO history(date,crop,soil,fertilizer) VALUES(?,?,?,?)",
         (datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), crop, json.dumps(soil), fertilizer))

def history():
    rows = _run("SELECT date,crop,fertilizer,soil FROM history ORDER BY id DESC")
    return pd.DataFrame([{"Date": d, "Crop": c, "Fertilizer": f, **json.loads(s)} for d, c, f, s in rows])

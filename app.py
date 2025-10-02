from fastapi import FastAPI, HTTPException
import sqlite3

app = FastAPI()
DB_PATH = "data.db"  # make sure data.db is in same folder

@app.get("/gateway=num_info/key={key}")
def get_data(key: str, num: str):
    # API Key check
    if key != "rockysoon":
        raise HTTPException(status_code=403, detail="Invalid API key")

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT * FROM records WHERE mobile_number = ?", (num,))
    row = cur.fetchone()
    conn.close()

    if row:
        return {"status": "success", "data": dict(row)}
    else:
        raise HTTPException(status_code=404, detail="Not found")

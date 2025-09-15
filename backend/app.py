from fastapi import FastAPI, Request, HTTPException
from datetime import datetime
import sqlite3, os, json

DB_PATH = os.getenv('DB_PATH', 'events.db')
app = FastAPI()

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS events (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 match_id TEXT,
                 timestamp TEXT,
                 event_type TEXT,
                 player_id TEXT,
                 team_id TEXT,
                 x REAL,
                 y REAL,
                 meta TEXT
                 )''')
    conn.commit()
    conn.close()

init_db()

@app.get('/health')
def health():
    return {"status":"ok"}

@app.post('/api/events')
async def receive_event(request: Request):
    payload = await request.json()
    required = ['match_id','timestamp','event_type']
    for r in required:
        if r not in payload:
            raise HTTPException(status_code=400, detail=f'missing {r}')
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''INSERT INTO events (match_id,timestamp,event_type,player_id,team_id,x,y,meta)
                 VALUES (?,?,?,?,?,?,?,?)''', (
        payload.get('match_id'),
        payload.get('timestamp'),
        payload.get('event_type'),
        payload.get('player_id'),
        payload.get('team_id'),
        payload.get('x'),
        payload.get('y'),
        json.dumps(payload.get('meta'))
    ))
    conn.commit()
    conn.close()
    return {'status':'ok'}

@app.get('/api/events/latest')
def latest_events(limit: int = 10):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT id,match_id,timestamp,event_type,player_id,team_id,x,y,meta FROM events ORDER BY id DESC LIMIT ?', (limit,))
    rows = c.fetchall()
    conn.close()
    return [{'id':r[0],'match_id':r[1],'timestamp':r[2],'event_type':r[3],'player_id':r[4],'team_id':r[5],'x':r[6],'y':r[7],'meta':json.loads(r[8]) if r[8] else None} for r in rows]
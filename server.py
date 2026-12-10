from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
import uvicorn, json, datetime

app = FastAPI()

html_page = """
<!doctype html>
<html><head><meta charset="utf-8"><title>NFT Drop</title></head>
<body style="background:#111;color:#fff;text-align:center;padding:50px;font-family:sans-serif">
<h1>Claim your NFT</h1>
<p>Ссылка работает. Сервер запущен.</p>
</body></html>
"""

@app.get("/claim", response_class=HTMLResponse)
async def claim():
    return html_page

@app.post("/log")
async def log(req: Request):
    data = await req.json()
    with open("hits.log", "a") as f:
        f.write(json.dumps({**data, "time": datetime.datetime.now().isoformat()}) + "\n")
    return {"ok": True}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

from datetime import UTC, datetime

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {
        "message": "Hello, World!",
        "now": datetime.now(UTC).isoformat(),
        "counter": 1,
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=5000)

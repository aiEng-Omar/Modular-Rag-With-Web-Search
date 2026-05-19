from fastapi import FastAPI

app = FastAPI(name="langgraph-ai-agent")

@app.get("/helath")

async def helath_check():
    return {"status": "ok"}


def main():
    print("Hello from rag-project!")


if __name__ == "__main__":
    main()



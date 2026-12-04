from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/calculate")
def calculate():
    result = 0

    for i in range(1, 100001):
        result += i

    return {"result": result}

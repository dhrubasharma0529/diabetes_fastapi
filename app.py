from fastapi import FastAPI
from fastapi import Request
app = FastAPI()
from prediction_pipeline import predict_diabetes

@app.get('/')
async def read_root():
    return {"result":"hello dhruba"}

@ app.post("/predict")
async def predict_fun(request : Request):
    data = await request.json()
    input_data = data.get("input_data")
    result = predict_diabetes(input_data)
    return {"result":result}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app,host="127.0.0.1",port=8000)


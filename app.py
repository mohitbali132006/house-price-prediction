from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import HousePriceInput 
from model.predict import predict_output,model

app = FastAPI()

#human readable
@app.get('/')
def home():
    return {"message":"house price prediction API!"}

#machine readable  aws,cloud readable
@app.get("/houseprice")
def house_price():
    return {
        'version':"model_version",
        'status':"ok",
        'model_loaded':model is not None
    }


@app.post("/predict")
def predict_price(data: HousePriceInput):
    # 1. Convert Pydantic model to a dict 
    user_input = data.model_dump()

    try:
    
     prediction = predict_output(user_input)
    
     # 3. Convert NumPy float to native Python float
     return {"predicted_median_house_value": float(prediction)}

    except Exception as e :
       return JSONResponse(status_code=500,content=str(e))       
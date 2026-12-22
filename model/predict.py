import pandas as pd
import joblib

model = joblib.load("model/model.pkl")
pipeline = joblib.load("model/pipeline.pkl")

# mlflow se extract krte ha ,pr yha manually bnaliya
model_version='1.0.0'

def predict_output(user_input:dict):
    input_df=pd.DataFrame([user_input])
# 2. Transform and predict
    transformed_input = pipeline.transform(input_df)
    output = model.predict(transformed_input)[0]
    return output        

from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def read_root():
    return {"message": "welcome to FastAPI!"}
@app.get("/products")
def read_products():
    return [{"product_name": "laptop",
             "price": 1000,
             "brand": "dell"}]
@app.get("/products")
def get_products():
    return read_products()
@app.get("/weather")
def read_weather(city: str):
    return {"city": city,
            "temperature": 25,
            "condition": "sunny"}

#  uv run uvicorn main:app --reload
#! main represent file name, app is the object name of FastAPI and uvicorn represent the server
#! --reload is use to restart the server when you save code 


from fastapi import FastAPI  # FastAPI is a class and it has different methods

app = FastAPI()

# first end point
@app.get('/')    # the slash '/' represent the homepage like if the url is  http://127.0.0.1:8000  and after 8000 we use / like 8000/ so it represen homepage
def greet():
    return {"Hello and Welcome to FastAPI Course"}

#? Endpoint: It shows where the message or response will appear in the URL.
#! Let make another endpoint 👇👇
@app.get('/intro')
def info():
    return {"Hi I am Syed Talha Ali Shah "}  # now we see this information on http://127.0.0.1:8000/intro  so intro is the homepage 


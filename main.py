from fastapi import FastAPI
import json

app=FastAPI()

"""
HTTP Methods :
1.GET --> TO just show or display any messages on the website or the page or the application just like read in file handling and print function

"""
@app.get('/')
def greet():
    return {
        "Hello Everyone This is my First API"
    }

@app.get('/name')
def myname():
    return{
        "My name is Rohan"
    }

def get_data():
    with open ("student.json","r") as file:
        return json.load(file)

@app.get('/student')
def Student_data():
    return get_data()

@app.get("/student/{student_id}")
def student(student_id:str):
    data=get_data()
    return data[student_id]
    
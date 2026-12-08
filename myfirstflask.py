from flask import Flask,  flash, redirect, request, render_template, make_response, url_for
import json
import sys 
#import pandas as pd

app = Flask(_name_)

@app.route("/") 
def helloworld():
    return "Hello, World! Krittaya"

if _name_ == "_main_":   # run code 
    app.run(host='0.0.0.0',debug=True,port=5002) #host='0.0.0.0' = run on internet ,port=5001 (port บน server เหมือนประตู) / localhost รันบนเครื่องเรายังไม่ใช่ internet

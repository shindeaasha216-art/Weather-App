from flask import Flask ,render_template ,request 
import requests 
app=Flask(__name__)
API_KEY = "6f9fa91f9afc0db825739e83664f16a6"
@app.route("/",methods=["GET","POST"])
def home():
    weather=None 
    error=None
    if request.method=="POST":
        city=request.form["city"]
        url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response=requests.get(url,timeout=20)
        data=response.json()
        if str(data["cod"])=="200":
            weather={
                "city":city,
                "temp":data["main"]["temp"],
                "feels_like":data["main"]["feels_like"],
                "temp_min":data["main"]["temp_min"],
                "temp_max":data["main"]["temp_max"],
                "humidity":data["main"]["humidity"],
                "wind":data["wind"]["speed"],
                "condition":data["weather"][0]["description"],
                "icon":data["weather"][0]["icon"]
            }
        else:
            error="City Not Found !"
    from datetime import datetime
    current_time=datetime.now().strftime("%d-%m-%Y %I:%M %p")       
    return render_template("index.html",weather=weather,current_time=current_time,error=error)
if __name__ =="__main__":
    app.run(debug=True)        
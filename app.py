from flask import Flask,render_template,request
app=Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/calculate",methods=["POST"])
def calculate():
    units=int(request.form["units"])
    bill=units*5
    if units<=100:
        message="great you are an energy saver"
    elif units<=200:
        message="not bad try saving a little more"
    else:
        message="wow time to switch off some light now!"
    return render_template("index.html",units=units,bill=bill,message="your electricity bill has been calculated")
if __name__=="__main__":
    app.run(debug=True)
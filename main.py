from flask import Flask
import random
app = Flask(__name__)
facts_list = [
   "Isagi Yoichi is the main protagonist of the manga and anime series Blue Lock.",
   "Isagi Yoichi is known for his exceptional dribbling skills.",
   "Isagi Yoichi is a member of the Japanese national team."
]
ships_list = [
   "Rin Itochi X Hiori Yo",
   "Isagi Yoichi X Rin Itochi",
   "Isagi Yoichi X Meguru Bachira"
]
@app.route("/")
def home():
   return "<h1>Welcome to the Isagi Yoichi Facts Page!</h1><a href='/facts'>Ver dato aleatorio</a>"
@app.route("/facts")
def isagi_yoichi_is_the_egoist():
   return f"p>{random.choice(facts_list)}</p><a href='/Ship'>Ver ship aleatorio</a>"

@app.route("/Ship")
def FUNCTION_NAME():
 
   return f"<p>{random.choice(ships_list)}"
if __name__ == "__main__":
   app.run(debug=True)

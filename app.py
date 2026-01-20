from flask import Flask, render_template, request, flash

app = Flask(__name__)
app.secret_key = "cle-secrete"

platforms_list = ["pc", "ps", "xbox", "nintendo"]

@app.route("/", methods=["GET"])
def add_entry():
    return render_template("index.html")

@app.route("/", methods=["POST"])
def add_entry_post():

    has_error = False

    title = request.form.get("name", "").strip()
    if not title: 
        has_error = True
        flash("Veuillez saisir un titre de jeu", "error")

    genre = request.form.get("genre", "").strip()
    if not genre: 
        has_error = True
        flash("Veuillez saisir un genre", "error")

    try :
        year = int(request.form.get("year", "").strip())
    except:
        has_error = True
        flash("Veuillez saisir une année valide", "error")

    isOnPC = True if request.form.get("pc", "").strip()=='on' else False
    isOnPS = True if request.form.get("ps", "").strip()=='on' else False
    isOnXbox = True if request.form.get("xbox", "").strip()=='on' else False
    isOnNintendo = True if request.form.get("nintendo", "").strip()=='on' else False
    isOnPlatforms = [isOnPC,
                    isOnPS,
                    isOnXbox,
                    isOnNintendo]
    if True not in isOnPlatforms: 
      has_error = True
      flash("Veuillez saisir au moins une plateforme", "error")

    isPlayed = True if request.form.get("played", "").strip()=='on' else False

    # AJOUT DE L'ENTREE A LA BDD
    if not has_error:
        return "Game added"

    return render_template("index.html")


@app.route("/list", methods=["GET"])
def questioning():
    return render_template("chat.html")

@app.route("/list", methods=["POST"])
def questioning_post():
    return "Handle Questioning POST Requests"


if __name__=="__main__":
    app.run(debug=True)
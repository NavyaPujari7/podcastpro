from flask import Flask, render_template, request, redirect, url_for, session, flash
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"

# ---------------- USER SYSTEM ----------------
users = {}

# ---------------- HOME ----------------
@app.route("/", methods=["GET"])
def index():
    # Get search query
    search_query = request.args.get("search", "").lower()

    # Audio folder path
    audio_folder = os.path.join(app.static_folder, "audio")
    audio_files = [f for f in os.listdir(audio_folder) if f.endswith(".mp3")]

    # Song metadata mapping
    song_metadata = {
        "sundari.mp3": {
            "artist": "S.P.Balasubrahmanya & K.S.Chitra",
            "composer": "Ilaiyaraaja"
        },
        "nelimeghamulalo.mp3": {
            "artist": "Prithvi Harish",
            "composer": "Vivek Sagar"
        },
        "des.mp3": {
            "artist": "G.V.Prakash Kumar",
            "composer": "G.V.Prakash Kumar"
        }
    }

    # Build songs list
    songs = []
    for file in audio_files:
        meta = song_metadata.get(file, {"artist": "Unknown", "composer": "Unknown"})
        song_name = os.path.splitext(file)[0].replace("_", " ").title()
        song_dict = {
            "title": song_name,
            "artist": meta["artist"],
            "composer": meta["composer"],
            "audio": f"audio/{file}"
        }
        # Apply search filter
        if search_query in song_dict["title"].lower() or search_query == "":
            songs.append(song_dict)

    return render_template("index.html", songs=songs)

# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username in users and users[username] == password:
            session['user'] = username
            flash("Login successful!", "success")
            return redirect(url_for("index"))
        else:
            flash("Invalid username or password", "error")
            return redirect(url_for("login"))

    return render_template("login.html")

# ---------------- SIGNUP ----------------
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username in users:
            flash("Username already exists", "error")
            return redirect(url_for("signup"))

        users[username] = password
        flash("Signup successful! Please login.", "success")
        return redirect(url_for("login"))

    return render_template("signup.html")

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop('user', None)
    flash("Logged out successfully.", "success")
    return redirect(url_for("index"))

# ---------------- ADD SONG ----------------
@app.route("/add")
def add():
    return "<h2 style='text-align:center;'>➕ Add Song Page (Coming Soon)</h2>"

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)

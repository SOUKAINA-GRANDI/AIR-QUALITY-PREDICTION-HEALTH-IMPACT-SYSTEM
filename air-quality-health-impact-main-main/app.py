from flask import Flask, render_template, redirect, url_for, request, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import os
import joblib
import pandas as pd

# ============================================
# CONFIGURATION FLASK
# ============================================

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get("SECRET_KEY", "dev-secret-key")

# ✅ BASE DE DONNÉES SIMPLE (dans le dossier principal)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'app.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

# ============================================
# MODELES DATABASE
# ============================================

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100))
    email = db.Column(db.String(150), unique=True)
    phone = db.Column(db.String(20))
    password = db.Column(db.String(200))

class Prediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    result = db.Column(db.String(50))

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ============================================
# CHARGEMENT MODELE ML
# ============================================

model = joblib.load("models/best_model_xgb.pkl")
feature_columns = joblib.load("models/feature_columns.pkl")
class_mapping = joblib.load("models/class_mapping.pkl")


@app.route("/")
def guest():
    return render_template("guest.html")


@app.route("/home")
@login_required
def home():
    return render_template("home.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        hashed_password = generate_password_hash(request.form["password"])

        user = User(
            first_name=request.form["first_name"],
            last_name=request.form["last_name"],
            email=request.form["email"],
            phone=request.form["phone"],
            password=hashed_password
        )

        db.session.add(user)
        db.session.commit()

        flash("Compte créé ✅")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = User.query.filter_by(email=request.form["email"]).first()

        if user and check_password_hash(user.password, request.form["password"]):
            login_user(user)
            return redirect(url_for("home"))   # ✅ ici

        flash("Email ou mot de passe incorrect ❌")

    return render_template("login.html")


@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("guest"))



# PAGE PREDICT (AFFICHAGE)
@app.route("/predict")
@login_required
def predict_page():
    return render_template("predict.html")

from datetime import datetime

@app.route("/predict-action", methods=["POST"])
@login_required
def predict_action():

    form_data = request.form.to_dict()

    # Extraire date
    date_value = form_data.get("date")
    if date_value:
        dt = datetime.strptime(date_value, "%Y-%m-%d")
        form_data["Year"] = dt.year
        form_data["Month"] = dt.month
        form_data["Day"] = dt.day
        form_data["DayOfWeek"] = dt.weekday()

        # Calcul saison simple
        if dt.month in [12,1,2]:
            form_data["Season"] = 0
        elif dt.month in [3,4,5]:
            form_data["Season"] = 1
        elif dt.month in [6,7,8]:
            form_data["Season"] = 2
        else:
            form_data["Season"] = 3

    input_df = pd.DataFrame([form_data])
    input_df = input_df.reindex(columns=feature_columns)

    prediction = int(model.predict(input_df)[0])
    probabilities = model.predict_proba(input_df)[0]

    result_label = class_mapping[prediction]

    prob_dict = {
        class_mapping[i]: float(probabilities[i])
        for i in range(len(probabilities))
    }

    return jsonify({
        "prediction": result_label,
        "probabilities": prob_dict,
        "city": form_data.get("City"),
        "date": date_value
    })

@app.route("/features")
def features():
    return render_template("features.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")



import matplotlib
matplotlib.use('Agg')  # ✅ IMPORTANT POUR FLASK
import matplotlib.pyplot as plt
import seaborn as sns
import io
import base64


# --- Fonction Helper pour convertir les graphiques en image ---
def fig_to_base64(fig):
    img = io.BytesIO()
    fig.savefig(img, format='png', bbox_inches='tight')
    img.seek(0)
    return base64.b64encode(img.getvalue()).decode()

@app.route("/dashboard")
@login_required
def dashboard():
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    DATA_PATH = os.path.join(BASE_DIR, "data", "processed", "air_quality_clean_no_leakage.csv")

    df = pd.read_csv(DATA_PATH)

    # 1️⃣ Graphique : Distribution AQI
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    sns.countplot(x="AQI_Bucket", data=df, palette="viridis", ax=ax1)
    ax1.set_title("Distribution des catégories AQI")
    graph1 = fig_to_base64(fig1)
    plt.close(fig1)

    # 2️⃣ Graphique : Distribution PM2.5
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    sns.histplot(df["PM2.5"], kde=True, color="#2563EB", ax=ax2)
    ax2.set_title("Distribution du PM2.5")
    graph2 = fig_to_base64(fig2)
    plt.close(fig2)

    # 3️⃣ Graphique : Heatmap de Corrélation
    cols_corr = ['PM2.5', 'PM10', 'NO2', 'CO', 'SO2', 'O3']
    fig3, ax3 = plt.subplots(figsize=(8, 6))
    sns.heatmap(df[cols_corr].corr(), annot=True, cmap="coolwarm", fmt=".2f", ax=ax3)
    ax3.set_title("Heatmap des Corrélations (Polluants)")
    graph3 = fig_to_base64(fig3)
    plt.close(fig3)

    # 4️⃣ Graphique : Boxplots (Outliers)
    cols_box = ['PM2.5', 'PM10', 'NO2', 'SO2', 'O3']
    fig4, ax4 = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=df[cols_box], palette="Set2", ax=ax4)
    ax4.set_title("Boxplots des polluants (Valeurs extrêmes)")
    graph4 = fig_to_base64(fig4)
    plt.close(fig4)

    # 5️⃣ Graphique : Impact de la saison sur PM2.5
    fig5, ax5 = plt.subplots(figsize=(6, 4))
    sns.barplot(x="Season", y="PM2.5", data=df, palette="autumn", ax=ax5)
    ax5.set_title("Moyenne PM2.5 par Saison")
    graph5 = fig_to_base64(fig5)
    plt.close(fig5)

    # 6️⃣ Graphique : Risque Santé (Pie Chart)
    fig6, ax6 = plt.subplots(figsize=(6, 4))
    df['Health_Risk'].value_counts().plot.pie(autopct='%1.1f%%', colors=['#10B981', '#EF4444'], ax=ax6)
    ax6.set_ylabel('')
    ax6.set_title("Proportion du Risque Santé")
    graph6 = fig_to_base64(fig6)
    plt.close(fig6)

    return render_template("dashboard.html",
                           graph1=graph1, graph2=graph2, 
                           graph3=graph3, graph4=graph4,
                           graph5=graph5, graph6=graph6)

# ============================================
# LANCEMENT
# ============================================

if __name__ == "__main__":
    with app.app_context():
        db.create_all()   # ✅ crée automatiquement app.db
    app.run(host="0.0.0.0", port=7860)
import streamlit as st
import pandas as pd
from datetime import datetime
import os
import base64

# ================= CONFIG =================
st.set_page_config(
    page_title="Yoff avec Cherif",
    page_icon="🇸🇳",
    layout="wide"
)

DATA_FILE = "inscriptions.xlsx"
COVER_IMAGE = "couverture.jpg"
FOOTER_IMAGE = "avecsonkodiokhogn.jpg"

# ================= IMAGE BASE64 =================
def get_base64_image(image_path):
    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    return ""

cover_base64 = get_base64_image(COVER_IMAGE)
footer_base64 = get_base64_image(FOOTER_IMAGE)

# ================= STYLE =================
st.markdown(f"""
<style>
.stApp {{
    background: #ffffff;
    color: #111111;
}}

.block-container {{
    padding-top: 2rem;
    padding-left: 4rem;
    padding-right: 4rem;
}}

[data-testid="stHeader"] {{
    background: transparent;
}}

html, body, [class*="css"] {{
    font-size: 18px !important;
}}

h1 {{
    font-size: 52px !important;
    font-weight: 900 !important;
    color: #00843D !important;
}}

h2 {{
    font-size: 38px !important;
    font-weight: 800 !important;
    color: #00843D !important;
}}

h3 {{
    font-size: 30px !important;
    font-weight: 700 !important;
}}

p, label {{
    font-size: 20px !important;
    color: #111111 !important;
}}

/* MENU */
div[data-baseweb="tab-list"] button {{
    font-size: 22px !important;
    font-weight: 700 !important;
    color: #00843D !important;
    padding: 12px 25px !important;
}}

div[data-baseweb="tab-list"] button[aria-selected="true"] {{
    color: #E31B23 !important;
    border-bottom: 4px solid #E31B23 !important;
}}

/* COUVERTURE HAUT */
.cover {{
    height: 500px;
    border-radius: 0 0 30px 30px;
    background-image: url("data:image/jpeg;base64,{cover_base64}");
    background-size: contain;
    background-repeat: no-repeat;
    background-position: center;
    background-color: #ffffff;
    margin-bottom: 30px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.15);
    border: 4px solid white;
}}

/* TITRE PRINCIPAL */
.main-title {{
    background: #ffffff;
    padding: 35px;
    border-radius: 18px;
    border-left: 10px solid #E31B23;
    border-right: 10px solid #00843D;
    box-shadow: 0 8px 24px rgba(0,0,0,0.08);
    text-align: center;
    margin-bottom: 25px;
}}

.main-title h1 {{
    color: #00843D !important;
    font-size: 52px !important;
    font-weight: 900 !important;
}}

.main-title h3 {{
    color: #E31B23 !important;
    font-size: 32px !important;
    font-weight: 800 !important;
}}

.main-title p {{
    font-size: 20px !important;
}}

.notice {{
    background: #00843D;
    color: white !important;
    padding: 20px;
    border-radius: 14px;
    text-align: center;
    font-size: 22px !important;
    font-weight: 800;
    margin-bottom: 25px;
}}

/* CARTES */
.card {{
    background: #ffffff;
    padding: 35px;
    border-radius: 18px;
    border: 1px solid #e6e6e6;
    box-shadow: 0 8px 24px rgba(0,0,0,0.08);
}}

.card h2, .card h3 {{
    color: #00843D !important;
}}

.form-card {{
    background: #ffffff;
    padding: 35px;
    border-radius: 18px;
    border-top: 6px solid #00843D;
    box-shadow: 0 8px 24px rgba(0,0,0,0.08);
}}

.red-line {{
    height: 5px;
    background: linear-gradient(90deg, #E31B23, #00843D);
    border-radius: 10px;
    margin: 20px 0;
}}

/* INPUTS */
input {{
    font-size: 20px !important;
    padding: 14px !important;
    border-radius: 12px !important;
}}

.stTextInput input {{
    background-color: #ffffff !important;
    color: #111111 !important;
    border: 1px solid #222222 !important;
    border-radius: 12px !important;
}}

.stTextInput input:focus {{
    border: 2px solid #00843D !important;
}}

/* BOUTONS */
.stButton > button,
.stFormSubmitButton > button {{
    background: linear-gradient(90deg, #00843D, #00A651) !important;
    color: white !important;
    font-size: 22px !important;
    font-weight: 800 !important;
    border-radius: 14px !important;
    border: none !important;
    padding: 14px 28px !important;
    box-shadow: 0 8px 20px rgba(0,132,61,0.25) !important;
    transition: 0.3s ease;
}}

.stButton > button:hover,
.stFormSubmitButton > button:hover {{
    background: linear-gradient(90deg, #E31B23, #00843D) !important;
    color: white !important;
    transform: translateY(-2px);
}}

/* FOOTER COVER */
.footer-cover {{
    margin-top: 60px;
    height: 520px;
    background-image:
        linear-gradient(rgba(0,0,0,0.35), rgba(0,0,0,0.35)),
        url("data:image/jpeg;base64,{footer_base64}");
    background-size: cover;
    background-position: center top;
    border-radius: 24px;
    overflow: hidden;
    box-shadow: 0 12px 30px rgba(0,0,0,0.15);
    position: relative;
}}

.footer-overlay {{
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 40px;
}}

.footer-text h1 {{
    color: white !important;
    font-size: 56px !important;
    font-weight: 900 !important;
    max-width: 1000px;
    line-height: 1.1;
}}

.footer-text p {{
    color: white !important;
    font-size: 26px !important;
    margin-top: 20px;
    font-weight: 500;
}}

/* MOBILE */
@media (max-width: 768px) {{
    .block-container {{
        padding-left: 1rem;
        padding-right: 1rem;
    }}

    .cover {{
        height: 240px;
    }}

    h1 {{
        font-size: 36px !important;
    }}

    h2 {{
        font-size: 28px !important;
    }}

    p, label {{
        font-size: 17px !important;
    }}

    div[data-baseweb="tab-list"] button {{
        font-size: 17px !important;
        padding: 8px 12px !important;
    }}

    .footer-cover {{
        height: 380px;
        margin-top: 40px;
    }}

    .footer-text h1 {{
        font-size: 32px !important;
        line-height: 1.2;
    }}

    .footer-text p {{
        font-size: 18px !important;
    }}
}}
</style>
""", unsafe_allow_html=True)

# ================= MENU =================
menu = st.tabs(["🏠 Accueil", "🏘️ Par quartier"])

# ================= SAUVEGARDE =================
def save_member(prenom, nom, telephone, quartier, cni):
    if os.path.exists(DATA_FILE):
        df = pd.read_excel(DATA_FILE)
        next_id = int(df["ID"].max()) + 1 if "ID" in df.columns and not df.empty else 1
    else:
        df = pd.DataFrame()
        next_id = 1

    new_data = {
        "ID": next_id,
        "Date inscription": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Prénom": prenom,
        "Nom": nom,
        "Téléphone": telephone,
        "Quartier": quartier,
        "CNI": cni
    }

    df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
    df.to_excel(DATA_FILE, index=False)

# ================= ACCUEIL =================
with menu[0]:

    st.markdown('<div class="cover"></div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="main-title">
        <h1>Yoff avec Cherif</h1>
        <h3>Engagement • Proximité • Action</h3>
        <p>Plateforme citoyenne d’adhésion et de mobilisation</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="notice">Rejoignez une dynamique citoyenne au service de Yoff</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown('<div class="form-card">', unsafe_allow_html=True)

        st.subheader("📝 Rejoindre la dynamique")

        with st.form("form_inscription"):
            prenom = st.text_input("Prénom *")
            nom = st.text_input("Nom *")
            telephone = st.text_input("Numéro de téléphone *")
            quartier = st.text_input("Quartier / Adresse *")
            cni = st.text_input("Numéro de CNI (optionnel)")

            submitted = st.form_submit_button("Valider mon inscription")

            if submitted:
                if prenom and nom and telephone and quartier:
                    save_member(prenom, nom, telephone, quartier, cni)
                    st.success("✅ Inscription enregistrée avec succès.")
                else:
                    st.error("Veuillez remplir tous les champs obligatoires.")

        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <h2>Bienvenue</h2>
            <div class="red-line"></div>
            <p>
            Cette plateforme permet aux habitants de Yoff de rejoindre une dynamique locale
            fondée sur l’écoute, l’engagement et l’action.
            </p>
            <p>
            En vous inscrivant, vous pourrez rester informé de nos initiatives,
            recevoir nos communications et participer à la mobilisation citoyenne.
            </p>
            <p>
            Les informations collectées seront utilisées uniquement dans le cadre de nos activités
            citoyennes, de communication et de mobilisation locale.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="footer-cover">
        <div class="footer-overlay">
            <div class="footer-text">
                <h1>Un des gardiens du gardien de la révolution</h1>
                <p>Engagement • Loyauté • Discipline</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ================= SESSION ADMIN =================
if "admin_logged" not in st.session_state:
    st.session_state.admin_logged = False

# ================= PAR QUARTIER =================
with menu[1]:

    st.markdown('<div class="cover"></div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="main-title">
        <h1>Répartition par quartier</h1>
        <p>Accès réservé aux administrateurs</p>
    </div>
    """, unsafe_allow_html=True)

    # ================= LOGIN =================
    if not st.session_state.admin_logged:

        identifiant = st.text_input("Identifiant administrateur")
        mot_de_passe = st.text_input("Mot de passe", type="password")

        if st.button("Se connecter"):
            if identifiant == "admin" and mot_de_passe == "cherif2027":
                st.session_state.admin_logged = True
                st.rerun()
            else:
                st.error("Accès refusé.")

    # ================= DASHBOARD =================
    else:

        if st.button("Se déconnecter"):
            st.session_state.admin_logged = False
            st.rerun()

        if os.path.exists(DATA_FILE):

            df = pd.read_excel(DATA_FILE)

            # Assurer ID
            if "ID" not in df.columns:
                df.insert(0, "ID", range(1, len(df) + 1))
                df.to_excel(DATA_FILE, index=False)

            st.success("Connexion réussie ✅")

            # ===== STATS =====
            st.subheader("📊 Nombre total d’inscrits")
            st.metric("Total", len(df))

            # ===== PAR QUARTIER =====
            st.subheader("🏘️ Inscriptions par quartier")
            quartier_count = df["Quartier"].value_counts().reset_index()
            quartier_count.columns = ["Quartier", "Nombre"]
            st.dataframe(quartier_count, use_container_width=True)

            # ===== LISTE =====
            st.subheader("📋 Liste complète")
            st.dataframe(df, use_container_width=True)

            # ===== SUPPRESSION =====
            st.subheader("🗑️ Supprimer un membre")

            id_to_delete = st.number_input(
                "Entrez l’ID du membre à supprimer",
                min_value=1,
                step=1,
                key="delete_id"
            )

            if st.button("Supprimer ce membre", key="delete_btn"):
                if id_to_delete in df["ID"].values:
                    df = df[df["ID"] != id_to_delete]
                    df.to_excel(DATA_FILE, index=False)
                    st.success(f"✅ Membre ID {id_to_delete} supprimé avec succès.")
                    st.rerun()
                else:
                    st.error("ID introuvable.")

            # ===== EXPORT =====
            st.download_button(
                "📥 Télécharger la base en CSV",
                data=df.to_csv(index=False).encode("utf-8"),
                file_name="inscriptions_yoff_cherif.csv",
                mime="text/csv"
            )

        else:
            st.warning("Aucune inscription pour le moment.")
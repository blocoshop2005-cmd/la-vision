import streamlit as st

# 1. Configuration de la page
st.set_page_config(
    page_title="La Vision - Plateforme Globale de Gestion & Financement",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Style CSS personnalisé pour un design moderne et épuré
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    }
    .project-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border-left: 5px solid #ff4b4b;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Barre latérale de navigation
st.sidebar.title("🌍 LA VISION")
st.sidebar.markdown("---")
menu = st.sidebar.radio(
    "Navigation", 
    ["Accueil & Présentation", "Tableau de Bord Personnel", "Soumettre / Créer un Projet", "Paiement & Financement"]
)

# ==========================================
# PAGE 1 : ACCUEIL
# ==========================================
if menu == "Accueil & Présentation":
    st.title("🌍 Projet La Vision : Plateforme Mondiale de Réalisation de Projets à Distance")
    st.markdown("### *Pilotez, suivez et financez tous vos projets physiques (immobilier, commerce, agriculture, services) en toute transparence depuis l'étranger.*")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Projets Financés", value="1 420+", delta="+12 ce mois")
    with col2:
        st.metric(label="Fonds Sécurisés", value="4.8 Milliards FCFA", delta="+15%")
    with col3:
        st.metric(label="Pays Connectés", value="18 pays", delta="Expansion globale")

    st.markdown("---")
    st.subheader("💡 Pourquoi choisir La Vision ?")
    
    c1, c2 = st.columns(2)
    with c1:
        st.info("🔒 **Sécurité et Transparence Totale**\n\nSuivi en temps réel des chantiers et des fonds grâce à des jalons validés et des rapports visuels certifiés.")
    with c2:
        st.success("💳 **Paiements的多-canaux**\n\nTransactions fluides via Mobile Money (Orange Money, Moov) et Cartes Bancaires internationales (Visa, Mastercard).")

# ==========================================
# PAGE 2 : TABLEAU DE BORD PERSONNEL
# ==========================================
elif menu == "Tableau de Bord Personnel":
    st.title("📊 Votre Tableau de Bord Personnalisé")
    
    # Simulation d'un utilisateur connecté
    user_name = st.text_input("Entrez votre nom d'utilisateur pour voir vos données :", "Kaboré Abdoul")
    st.markdown(f"Bienvenue sur votre espace sécurisé, **{user_name}**.")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Mes Projets Actifs", value="2")
    with col2:
        st.metric(label="Montant Total Investi", value="12 500 000 FCFA")
    with col3:
        st.metric(label="Rendement Estimé", value="+14.2 % / an")

    st.markdown("---")
    st.subheader("📁 Suivi détaillé de vos investissements")
    
    # Projet 1
    st.markdown("""
        <div class="project-card">
            <h4>🏗️ Construction d'un Duplex R+1 (Immobilier)</h4>
            <p><b>Localisation :</b> Ouagadougou (Quartier résidentiel)</p>
            <p><b>État d'avancement :</b> Gros œuvre en cours (65%)</p>
        </div>
    """, unsafe_allow_html=True)
    st.progress(0.65)
    
    # Projet 2
    st.markdown("""
        <div class="project-card">
            <h4>🐔 Ferme Avicole Moderne - 1000 Pondeuses</h4>
            <p><b>Localisation :</b> Périphérie (15 km)</p>
            <p><b>État d'avancement :</b> Installation des équipements & arrivée des sujets (30%)</p>
        </div>
    """, unsafe_allow_html=True)
    st.progress(0.30)

# ==========================================
# PAGE 3 : SOUMETTRE / CRÉER UN PROJET
# ==========================================
elif menu == "Soumettre / Créer un Projet":
    st.title("🚀 Soumettre un Nouveau Projet")
    st.markdown("Remplissez le formulaire ci-dessous pour soumettre votre projet à l'étude de faisabilité par nos experts.")

    with st.form("form_projet"):
        nom_promoteur = st.text_input("Nom complet du promoteur / porteur")
        contact_promoteur = st.text_input("Téléphone / WhatsApp")
        titre_projet = st.text_input("Intitulé du projet")
        secteur_projet = st.selectbox("Secteur d'activité", ["Immobilier", "Agriculture & Aviculture", "Commerce & E-commerce", "Services & Numérique"])
        budget_requis = st.number_input("Budget estimé (en FCFA)", min_value=100000, step=50000)
        desc_projet = st.text_area("Description détaillée de vos attentes et du cahier des charges")
        
        submitted = st.form_submit_button("Envoyer le projet pour étude")
        if submitted:
            if nom_promoteur and titre_projet and desc_projet:
                st.success(f"Félicitations {nom_promoteur} ! Votre projet '{titre_projet}' dans le secteur de '{secteur_projet}' a bien été enregistré. Notre équipe vous contactera sous 48h.")
            else:
                st.warning("Veuillez remplir les champs obligatoires pour valider la soumission.")

# ==========================================
# PAGE 4 : PAIEMENT & FINANCEMENT
# ==========================================
elif menu == "Paiement & Financement":
    st.title("💳 Centre de Paiement & Financement Sécurisé")
    st.markdown("Effectuez vos investissements ou financez vos projets en toute sécurité à l'aide de nos passerelles partenaires.")

    choix_paiement = st.selectbox("Choisissez votre méthode de paiement :", ["Orange Money", "Moov Money", "Carte Bancaire (Visa / Mastercard)", "Virement International"])
    
    montant_a_payer = st.number_input("Montant de la transaction (en FCFA)", min_value=1000, value=50000, step=5000)

    if choix_paiement in ["Orange Money", "Moov Money"]:
        numero_telephone = st.text_input("Numéro de téléphone du compte (avec indicatif, ex: +226...)")
        code_otp = st.text_input("Code de validation / PIN (Simulation)", type="password")
        if st.button("Valider le paiement Mobile Money"):
            if numero_telephone:
                st.success(f"Paiement de {montant_a_payer} FCFA initié avec succès via {choix_paiement} sur le numéro {numero_telephone}. Veuillez valider la transaction sur votre téléphone.")
            else:
                st.error("Veuillez entrer un numéro de téléphone valide.")

    elif choix_paiement == "Carte Bancaire (Visa / Mastercard)":
        nom_carte = st.text_input("Nom sur la carte")
        num_carte = st.text_input("Numéro de carte (16 chiffres)", type="password")
        col_exp, col_cvv = st.columns(2)
        with col_exp:
            exp_carte = st.text_input("Date d'expiration (MM/AA)")
        with col_cvv:
            cvv_carte = st.text_input("CVV (3 chiffres)", type="password")
            
        if st.button("Payer par Carte Bancaire"):
            if nom_carte and num_carte:
                st.success(f"Paiement sécurisé de {montant_a_payer} FCFA traité avec succès par Visa/Mastercard.")
            else:
                st.error("Veuillez remplir les informations de votre carte bancaire.")

    else:
        st.info("Instructions de virement bancaire international :\n\n- **Banque :** Ecobank / Coris Bank\n- **IBAN / Compte :** XOF 4500 1200 3400 5600 78\n- **Motif :** Investissement La Vision")
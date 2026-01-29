import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# Configuration de la page
st.set_page_config(
    page_title="DataPulse | Dashboard Interactif",
    page_icon="⚡",
    layout="wide",
)

# Style CSS personnalisé pour une esthétique "Premium"
st.markdown("""
    <style>
    /* Gradient background for the sidebar */
    [data-testid="stSidebar"] {
        background-image: linear-gradient(#2e3440, #4c566a);
        color: white;
    }
    
    /* Customizing buttons */
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        border: 1px solid #4CAF50;
        background-color: transparent;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background-color: #4CAF50;
        color: white;
    }

    /* Cards for metrics */
    .metric-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        border-left: 5px solid #4CAF50;
        margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

def load_data(uploaded_file):
    """Charge les données depuis un fichier CSV avec gestion robuste de l'encodage et du délimiteur."""
    encodings = ['utf-8', 'latin-1', 'cp1252']
    
    for encoding in encodings:
        try:
            uploaded_file.seek(0)
            # On tente d'abord de lire le fichier normalement
            # sep=None avec engine='python' permet la détection automatique du délimiteur (, ou ;)
            df = pd.read_csv(uploaded_file, encoding=encoding, sep=None, engine='python')
            return df
        except UnicodeDecodeError:
            continue
        except Exception:
            # Si l'erreur vient du nombre de colonnes (C error: Expected X fields, saw Y)
            # On tente une lecture plus permissive en ignorant les lignes problématiques
            try:
                uploaded_file.seek(0)
                df = pd.read_csv(uploaded_file, encoding=encoding, sep=None, engine='python', on_bad_lines='warn')
                st.warning("⚠️ Certaines lignes mal formées ont été ignorées pour permettre le chargement.")
                return df
            except Exception:
                continue
                
    st.error("❌ Impossible de lire le fichier. Vérifiez le format (CSV attendu) et le séparateur.")
    return None

def main():
    st.sidebar.title("🔍 Configuration")
    st.sidebar.markdown("---")
    
    # Upload du fichier
    uploaded_file = st.sidebar.file_uploader("Choisissez un fichier CSV", type=['csv'])
    
    st.title("📊 Tableau de Bord de Visualisation")
    st.markdown("---")

    if uploaded_file is not None:
        df = load_data(uploaded_file)
        
        if df is not None:
            # Onglets principaux
            tab1, tab2, tab3 = st.tabs(["📋 Exploration", "📈 Statistiques", "🎨 Visualisation"])
            
            with tab1:
                st.subheader("Aperçu des Données")
                st.dataframe(df, use_container_width=True)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.write("**Dimensions :**", df.shape)
                with col2:
                    st.write("**Colonnes :**", ", ".join(df.columns))

            with tab2:
                st.subheader("Statistiques Automatiques")
                
                # Métriques rapides
                numeric_cols = df.select_dtypes(include=[np.number]).columns
                if len(numeric_cols) > 0:
                    selected_col = st.selectbox("Sélectionnez une colonne pour les détails", numeric_cols)
                    
                    m1, m2, m3, m4 = st.columns(4)
                    m1.metric("Moyenne", f"{df[selected_col].mean():.2f}")
                    m2.metric("Médiane", f"{df[selected_col].median():.2f}")
                    m3.metric("Écart-type", f"{df[selected_col].std():.2f}")
                    m4.metric("Valeurs Uniques", df[selected_col].nunique())

                st.markdown("---")
                
                col_stats1, col_stats2 = st.columns(2)
                
                with col_stats1:
                    st.write("**Valeurs Manquantes**")
                    missing = df.isnull().sum()
                    st.write(missing[missing > 0] if missing.sum() > 0 else "Aucune valeur manquante")
                
                with col_stats2:
                    if len(numeric_cols) > 1:
                        st.write("**Matrice de Corrélation**")
                        corr = df[numeric_cols].corr()
                        fig_corr = px.imshow(corr, text_auto=True, aspect="auto", color_continuous_scale='RdBu_r')
                        st.plotly_chart(fig_corr, use_container_width=True)

                st.subheader("📊 Générateur de Graphiques")
                
                with st.expander("⚙️ Options de Configuration", expanded=True):
                    c_type, c_x, c_y, c_col = st.columns(4)
                    with c_type:
                        chart_type = st.selectbox(
                            "Type de graphique",
                            ["📈 Courbe (Line)", "📊 Histogramme", "📶 Barres", "✨ Nuage de points (Scatter)"]
                        )
                    with c_x:
                        x_axis = st.selectbox("Axe X (Abscisses)", df.columns)
                    with c_y:
                        # For histogram, we only strictly need X, but Plotly allows Y for weights/aggregations
                        y_axis = st.selectbox("Axe Y (Ordonnées)", numeric_cols if "Histogramme" not in chart_type else [None] + list(numeric_cols))
                    with c_col:
                        color_by = st.selectbox("Segmentation (Couleur)", [None] + list(df.columns))

                st.markdown("---")
                
                fig = None
                if "Courbe" in chart_type:
                    fig = px.line(df, x=x_axis, y=y_axis, color=color_by, template="plotly_white", title=f"Évolution de {y_axis} par {x_axis}")
                elif "Histogramme" in chart_type:
                    fig = px.histogram(df, x=x_axis, y=y_axis, color=color_by, marginal="box", template="plotly_white", title=f"Distribution de {x_axis}")
                elif "Barres" in chart_type:
                    fig = px.bar(df, x=x_axis, y=y_axis, color=color_by, template="plotly_white", title=f"Comparaison de {y_axis} par {x_axis}")
                elif "Scatter" in chart_type:
                    fig = px.scatter(df, x=x_axis, y=y_axis, color=color_by, size=numeric_cols[0] if len(numeric_cols)>0 else None, template="plotly_white", title=f"Corrélation : {y_axis} vs {x_axis}")

                if fig:
                    fig.update_layout(hovermode="x unified")
                    st.plotly_chart(fig, use_container_width=True)

    else:
        # Message d'accueil quand aucun fichier n'est chargé
        st.info("👋 Bienvenue ! Veuillez uploader un fichier CSV dans la barre latérale pour commencer l'analyse.")
        
        # Exemple de données pour guider l'utilisateur
        st.markdown("""
        ### Comment utiliser cette application :
        1. **Upload** : Importez votre jeu de données au format `.csv`.
        2. **Explorez** : Utilisez l'onglet Exploration pour voir vos données brut.
        3. **Analysez** : Consultez les statistiques automatiques et corrélations.
        4. **Visualisez** : Créez des graphiques interactifs personnalisés.
        """)

if __name__ == "__main__":
    main()

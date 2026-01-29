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

# Icônes SVG (Lucide-like)
ICONS = {
    "config": '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#00FF41" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 8px;"><path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/></svg>',
    "upload": '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#00FF41" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 8px;"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>',
    "data": '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#00FF41" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 8px;"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/><path d="M3 12c0 1.66 4 3 9 3s9-1.34 9-3"/></svg>',
    "stats": '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#00FF41" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 8px;"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>',
    "viz": '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#00FF41" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 8px;"><path d="M3 3v18h18"/><path d="m19 9-5 5-4-4-3 3"/></svg>',
    "dashboard": '<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#00FF41" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 12px;"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18"/><path d="M9 21V9"/></svg>',
    "tab_data": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M3 9h18"/><path d="M9 21V9"/></svg>',
    "tab_stats": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><path d="M7 16v-4"/><path d="M11 16V8"/><path d="M15 16v-2"/><path d="M19 16V6"/></svg>',
    "tab_viz": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M8 12h8"/><path d="M12 8v8"/></svg>',
    "welcome": '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#00FF41" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 8px;"><path d="m12 19 7-7 3 3-7 7-3-3Z"/><path d="m18 13-1.5-7.5L2 2l3.5 14.5L13 18l5-5Z"/><path d="m2 2 5 22 5-22"/></svg>'
}

# Style CSS personnalisé pour une esthétique "Cyberpunk Dark/Green"
st.markdown(f"""
    <style>
    /* Global theme overrides */
    .stApp {{
        background-color: #000000;
        color: #ffffff;
    }}
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {{
        background-color: #0a0a0a;
        border-right: 1px solid #1a1a1a;
    }}
    
    /* Input/Upload styling */
    [data-testid="stFileUploader"] {{
        background-color: #111;
        border: 1px dashed #00FF41;
        border-radius: 10px;
    }}

    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 24px;
        background-color: transparent;
    }}
    .stTabs [data-baseweb="tab"] {{
        height: 50px;
        white-space: pre-wrap;
        background-color: #111;
        border-radius: 8px 8px 0 0;
        color: #888;
        border: 1px solid #1a1a1a;
    }}
    .stTabs [data-baseweb="tab"]:hover {{
        color: #00FF41;
    }}
    .stTabs [aria-selected="true"] {{
        background-color: #00FF41 !important;
        color: #000 !important;
        font-weight: bold;
    }}

    /* Customizing buttons */
    .stButton>button {{
        width: 100%;
        border-radius: 4px;
        border: 1px solid #00FF41;
        background-color: transparent;
        color: #00FF41;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
        transition: all 0.3s;
    }}
    .stButton>button:hover {{
        background-color: #00FF41;
        color: #000;
        box-shadow: 0 0 15px rgba(0, 255, 65, 0.4);
    }}

    /* Title Styling */
    .main-title {{
        display: flex;
        align-items: center;
        font-size: 2.5rem;
        font-weight: 800;
        color: #00FF41;
        text-shadow: 0 0 10px rgba(0,255,65,0.3);
        margin-bottom: 2rem;
    }}

    /* Section Headers */
    .section-header {{
        display: flex;
        align-items: center;
        font-size: 1.25rem;
        font-weight: 600;
        color: #00FF41;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }}

    /* DataFrame/Table styling */
    .stDataFrame {{
        background-color: #0a0a0a;
        border: 1px solid #1a1a1a;
    }}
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
    st.sidebar.markdown(f'<div class="section-header">{ICONS["config"]} Configuration</div>', unsafe_allow_html=True)
    st.sidebar.markdown("---")
    
    # Upload du fichier
    st.sidebar.markdown(f'<div style="font-size: 0.9rem; margin-bottom: 5px;">{ICONS["upload"]} Importer CSV</div>', unsafe_allow_html=True)
    uploaded_file = st.sidebar.file_uploader("", type=['csv'], label_visibility="collapsed")
    
    st.markdown(f'<div class="main-title">{ICONS["dashboard"]} DataPulse Analytics</div>', unsafe_allow_html=True)

    if uploaded_file is not None:
        df = load_data(uploaded_file)
        
        if df is not None:
            # Onglets principaux avec SVG incorporés dans les labels (hack via emojis -> CSS)
            tab1, tab2, tab3 = st.tabs([
                "Exploration", 
                "Statistiques", 
                "Visualisation"
            ])
            
            with tab1:
                st.markdown(f'<div class="section-header">{ICONS["data"]} Flux de Données Brut</div>', unsafe_allow_html=True)
                st.dataframe(df, use_container_width=True)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.write("**Entrées :**", df.shape[0])
                with col2:
                    st.write("**Attributs :**", df.shape[1])

            with tab2:
                st.markdown(f'<div class="section-header">{ICONS["stats"]} Analyse Statistique</div>', unsafe_allow_html=True)
                
                numeric_cols = df.select_dtypes(include=[np.number]).columns
                if len(numeric_cols) > 0:
                    selected_col = st.selectbox("Cible d'analyse", numeric_cols)
                    
                    m1, m2, m3, m4 = st.columns(4)
                    m1.metric("Moyenne", f"{df[selected_col].mean():.2f}")
                    m2.metric("Médiane", f"{df[selected_col].median():.2f}")
                    m3.metric("Écart-type", f"{df[selected_col].std():.2f}")
                    m4.metric("Uniques", df[selected_col].nunique())

                st.markdown("---")
                
                col_stats1, col_stats2 = st.columns(2)
                with col_stats1:
                    st.write("**Anomalies (NA)**")
                    missing = df.isnull().sum()
                    st.write(missing[missing > 0] if missing.sum() > 0 else "Flux intègre (0 manquants)")
                
                with col_stats2:
                    if len(numeric_cols) > 1:
                        st.write("**Inter-Corrélations**")
                        corr = df[numeric_cols].corr()
                        fig_corr = px.imshow(corr, text_auto=True, aspect="auto", color_continuous_scale='Greens')
                        fig_corr.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color="#00FF41"))
                        st.plotly_chart(fig_corr, use_container_width=True)

            with tab3:
                st.markdown(f'<div class="section-header">{ICONS["viz"]} Génération de Vision</div>', unsafe_allow_html=True)
                
                num_cols_list = df.select_dtypes(include=[np.number]).columns.tolist()
                all_cols_list = df.columns.tolist()

                with st.expander("Paramètres du Noyau Tactique", expanded=True):
                    c_type, c_x, c_y, c_col = st.columns(4)
                    with c_type:
                        chart_type = st.selectbox("Type de Rendu", ["Lignes", "Distribution", "Histogramme", "Nuage"])
                    with c_x:
                        x_axis = st.selectbox("Vecteur X", all_cols_list)
                    with c_y:
                        y_options = [None] + num_cols_list if chart_type == "Histogramme" else num_cols_list
                        y_axis = st.selectbox("Vecteur Y", y_options)
                    with c_col:
                        color_by = st.selectbox("Segmentation", [None] + all_cols_list)

                st.markdown("---")
                
                try:
                    p_theme = "plotly_dark"
                    p_green = ["#00FF41", "#008F11", "#003B00", "#00F5FF"]
                    
                    fig = None
                    if chart_type == "Lignes":
                        fig = px.line(df, x=x_axis, y=y_axis, color=color_by, template=p_theme, color_discrete_sequence=p_green)
                    elif chart_type == "Distribution":
                        fig = px.box(df, x=x_axis, y=y_axis, color=color_by, template=p_theme, color_discrete_sequence=p_green)
                    elif chart_type == "Histogramme":
                        fig = px.histogram(df, x=x_axis, y=y_axis, color=color_by, template=p_theme, color_discrete_sequence=p_green)
                    elif chart_type == "Nuage":
                        fig = px.scatter(df, x=x_axis, y=y_axis, color=color_by, template=p_theme, color_discrete_sequence=p_green)

                    if fig:
                        fig.update_layout(
                            paper_bgcolor='rgba(0,0,0,0)',
                            plot_bgcolor='rgba(0,0,0,0)',
                            font=dict(color="#00FF41"),
                            xaxis=dict(gridcolor="#111"),
                            yaxis=dict(gridcolor="#111")
                        )
                        st.plotly_chart(fig, use_container_width=True)
                except Exception as e:
                    st.error(f"Erreur de rendu système : {e}")

    else:
        # Écran de veille Matrix
        st.markdown(f"""
        <div style="background-color: #050505; padding: 40px; border-radius: 10px; border: 1px solid #00FF41; text-align: center; box-shadow: 0 0 20px rgba(0,255,65,0.1);">
            <h2 style="color: #00FF41; margin-top: 0; font-family: 'Courier New', Courier, monospace;">{ICONS["dashboard"]} DATA_PULSE_OS v2.0</h2>
            <p style="color: #888; font-family: 'Courier New', Courier, monospace;">> SYSTEM_STATUS: ONLINE</p>
            <p style="color: #888; font-family: 'Courier New', Courier, monospace;">> WAITING_FOR_DATA_STREAM...</p>
            <div style="display: flex; justify-content: center; gap: 40px; margin-top: 30px;">
                <div style="color: #00FF41; text-align: center;">{ICONS["upload"]}<br><span style="font-size: 0.7rem;">INJECT</span></div>
                <div style="color: #00FF41; text-align: center;">{ICONS["stats"]}<br><span style="font-size: 0.7rem;">SCAN</span></div>
                <div style="color: #00FF41; text-align: center;">{ICONS["viz"]}<br><span style="font-size: 0.7rem;">VIEW</span></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()

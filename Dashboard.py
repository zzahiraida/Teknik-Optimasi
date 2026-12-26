
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.io as pio

# ==========================================
# 1. KONFIGURASI DASHBOARD
# ==========================================

st.set_page_config(
    page_title="Urutan Kerja yang Tepat, Produksi Lebih Cepat | Research Dashboard",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. TEMA DAN STYLE
# ==========================================

# Warna utama dashboard
COLORS = {
    "CEGA": "#8DBCE3",
    "MFO": "#D77FA8",
    "Seri": "#BFC5CC",
    "Text": "#202124",
    "Grid": "#E5E7EB",
    "Background": "#FFFFFF"
}

# Tema khusus Plotly agar semua grafik konsisten
pio.templates["teknik_optimasi"] = {
    "layout": {
        "paper_bgcolor": "#FFFFFF",
        "plot_bgcolor": "#FFFFFF",

        "font": {
            "family": "Arial, sans-serif",
            "color": "#202124",
            "size": 13
        },

        "title": {
            "font": {
                "color": "#202124",
                "size": 19
            }
        },

        "legend": {
            "font": {
                "color": "#202124",
                "size": 12
            }
        },

        "xaxis": {
            "color": "#202124",
            "tickfont": {
                "color": "#202124",
                "size": 11
            },
            "title": {
                "font": {"color": "#202124"}
            },
            "gridcolor": "#E5E7EB",
            "linecolor": "#B8C0CC",
            "zerolinecolor": "#D1D5DB"
        },

        "yaxis": {
            "color": "#202124",
            "tickfont": {
                "color": "#202124",
                "size": 11
            },
            "title": {
                "font": {"color": "#202124"}
            },
            "gridcolor": "#E5E7EB",
            "linecolor": "#B8C0CC",
            "zerolinecolor": "#D1D5DB"
        },

        "margin": {
            "l": 50,
            "r": 30,
            "t": 65,
            "b": 55
        }
    }
}

pio.templates.default = "teknik_optimasi"

st.markdown("""
<style>
    .stApp {
        background-color: #F8FBFF;
        color: #202124;
    }

    [data-testid="stSidebar"] {
        background-color: #D9EEFF;
    }

    h1, h2, h3, p, label {
        color: #202124 !important;
    }

    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #D9E8F5;
        padding: 18px;
        border-radius: 12px;
    }

    div[data-testid="stMetricValue"] {
        color: #202124;
    }

    .main-title {
        background: linear-gradient(
            110deg, #D9EEFF, #FADCEB
        );
        padding: 28px;
        border-radius: 16px;
        margin-bottom: 25px;
    }

    .section-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #E5EDF5;
    }

    /* Memperjelas teks pada tabel */
    [data-testid="stDataFrame"] {
        color: #202124;
    }

    /* Memperjelas teks pada metric */
    [data-testid="stMetricLabel"] {
        color: #4B5563;
    }

    /* Memperhalus garis pemisah */
    hr {
        border-color: #DCE6F0;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. DATA PENELITIAN
# ==========================================

# Data benchmark Taillard
df_taillard = pd.DataFrame({
    "Instance": [
        f"tai20_5_{i}" for i in range(1, 11)
    ],
    "UB": [1278, 1359, 1081, 1293, 1236,
           1195, 1239, 1206, 1230, 1108],

    "CEGA Best": [
        1297, 1366, 1098, 1310, 1250,
        1210, 1251, 1211, 1264, 1118
    ],

    "CEGA Mean": [
        1305.4, 1378.4, 1120, 1340.6, 1273.9,
        1232.2, 1255, 1246.5, 1283.6, 1151.6
    ],

    "CEGA Gap": [
        1.49, 0.52, 1.57, 1.31, 1.13,
        1.26, 0.97, 0.41, 2.76, 0.90
    ],

    "MFO Best": [
        1297, 1366, 1100, 1321, 1250,
        1210, 1251, 1219, 1253, 1131
    ],

    "MFO Mean": [
        1297, 1366.7, 1111.4, 1339.9, 1264.3,
        1250.6, 1256.2, 1249.1, 1273.2, 1156
    ],

    "MFO Gap": [
        1.49, 0.52, 1.76, 2.17, 1.13,
        1.26, 0.97, 1.08, 1.87, 2.08
    ],

    "Pemenang": [
        "Seri", "Seri", "CEGA", "CEGA", "Seri",
        "Seri", "Seri", "CEGA", "MFO", "CEGA"
    ]
})


# Data perbandingan Artikel 1
df_artikel1 = pd.DataFrame({
    "Metode": ["CEGA", "MFO"],
    "Terbaik": [389052.25, 389052.25],
    "Rata-rata": [389052.25, 389052.25],
    "Terburuk": [389052.25, 389052.25],
    "Iterasi rata-rata": [30, 50],
    "Waktu rata-rata (s)": [0.0121, 0.0934]
})


# Data perbandingan Artikel 2
df_artikel2 = pd.DataFrame({
    "Metode": ["CEGA", "CEGA", "MFO", "MFO"],
    "Konfigurasi": [
        "Parameter artikel 1",
        "Parameter disetel",
        "Parameter artikel 2",
        "Parameter disetel"
    ],
    "Terbaik": [6530, 6530, 6530, 6530],
    "Rata-rata": [6576.83, 6530, 6530, 6530],
    "Terburuk": [6652, 6530, 6530, 6530],
    "Persentase terbaik (%)": [16.7, 100, 100, 100],
    "Waktu (s)": [0.109, 2.007, 1.690, 6.673]
})


# Hasil uji Wilcoxon
df_wilcoxon = pd.DataFrame({
    "Perbandingan": [
        "Parameter bawaan artikel",
        "Parameter bawaan artikel",
        "Parameter disetel",
        "Parameter disetel"
    ],
    "Variabel": [
        "Makespan terbaik",
        "Makespan rata-rata run",
        "Makespan terbaik",
        "Makespan rata-rata run"
    ],
    "Rata-rata CEGA": [1298.4, 1344.4, 1237.5, 1258.7],
    "Rata-rata MFO": [1245.2, 1260.7, 1239.8, 1256.4],
    "Statistik W": [0, 0, 3.5, 19],
    "p-value": [0.002, 0.002, 0.375, 0.4316],
    "Signifikan": [True, True, False, False]
})


# ==========================================
# 4. SIDEBAR NAVIGASI
# ==========================================

st.sidebar.title("TEKNIK OPTIMASI")
st.sidebar.caption("Research Dashboard")

menu = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Dataset Exploration",
        "CEGA Analysis",
        "MFO Analysis",
        "Comparative Analysis",
        "Statistical Test"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Research Dashboard | 2026")


# ==========================================
# 5. HEADER
# ==========================================

st.markdown("""
<div class="main-title">
    <h1>Urutan Kerja yang Tepat, Produksi Lebih Cepat</h1>
    <h3>Flow Shop Scheduling Research Dashboard</h3>
    <p>
        Analisis Komparatif Cross Entropy–Genetic Algorithm
        dan Moth-Flame Optimization dalam Meminimasi Makespan
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 6. OVERVIEW
# ==========================================

if menu == "Overview":

    st.header("Research Overview")

    st.write("""
    Dashboard ini menyajikan hasil penelitian mengenai
    perbandingan algoritma Cross Entropy–Genetic Algorithm
    (CEGA) dan Moth-Flame Optimization (MFO) dalam
    menyelesaikan permasalahan Flow Shop Scheduling.
    """)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Algorithms", "2")
    col2.metric("Taillard Instances", "10")
    col3.metric("CEGA Average Gap", "1.23%")
    col4.metric("MFO Average Gap", "1.43%")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Average Best Gap")

        gap_data = pd.DataFrame({
            "Algorithm": ["CEGA", "MFO"],
            "Gap (%)": [1.23, 1.43]
        })

        fig = px.bar(
            gap_data,
            x="Algorithm",
            y="Gap (%)",
            color="Algorithm",
            color_discrete_map={
                "CEGA": COLORS["CEGA"],
                "MFO": COLORS["MFO"]
            },
            text="Gap (%)"
        )

        fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside",
            textfont=dict(
                color="#202124",
                size=12
            )
        )

        fig.update_layout(
            showlegend=False,
            yaxis_title="Gap (%)",
            xaxis_title="Algorithm",
            uniformtext_minsize=10,
            uniformtext_mode="hide"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:
        st.subheader("Benchmark Results")

        winner_data = (
            df_taillard["Pemenang"]
            .value_counts()
            .reset_index()
        )

        winner_data.columns = ["Algorithm", "Jumlah"]

        fig = px.pie(
            winner_data,
            names="Algorithm",
            values="Jumlah",
            color="Algorithm",
            color_discrete_map={
                "CEGA": COLORS["CEGA"],
                "MFO": COLORS["MFO"],
                "Seri": COLORS["Seri"]
            },
            hole=0.45
        )

        fig.update_traces(
            textposition="inside",
            textinfo="label+value+percent",
            textfont=dict(
                color="#202124",
                size=12
            ),
            marker=dict(
                line=dict(
                    color="#FFFFFF",
                    width=2
                )
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("Main Findings")

    st.info("""
    Berdasarkan pengujian pada 10 instance Taillard,
    CEGA memperoleh hasil terbaik pada 4 instance,
    MFO pada 1 instance, dan 5 instance menghasilkan
    nilai makespan yang sama.
    """)


# ==========================================
# 7. DATASET EXPLORATION
# ==========================================

elif menu == "Dataset Exploration":

    st.header("Dataset Exploration")

    pilihan = st.selectbox(
        "Pilih Dataset",
        [
            "Artikel 1",
            "Artikel 2",
            "Taillard Benchmark"
        ]
    )

    if pilihan == "Artikel 1":

        st.subheader("Dataset Artikel 1")
        st.write("4 Jobs × 5 Machines")

        data = pd.DataFrame({
            "Job": [1, 2, 3, 4],
            "M1": [74.66, 61.71, 62.62, 64.42],
            "M2": [86400, 86400, 86400, 86400],
            "M3": [221.88, 166.38, 166.04, 176.45],
            "M4": [43200, 43200, 43200, 43200],
            "M5": [22.66, 23.25, 25.22, 23.99]
        })

        st.dataframe(
            data,
            use_container_width=True
        )

    elif pilihan == "Artikel 2":

        st.subheader("Dataset Artikel 2")
        st.write("12 Jobs dengan Travel Time")

        data = pd.DataFrame({
            "Job": range(1, 13),
            "t1": [880, 800, 760, 240, 520, 720,
                   280, 240, 200, 720, 560, 400],
            "t2": [660, 600, 570, 180, 390, 540,
                   210, 180, 150, 540, 420, 300],
            "t3": [220, 200, 190, 60, 130, 180,
                   70, 60, 50, 180, 140, 100],
            "T1": [6, 4, 7, 5, 7, 4, 6, 7, 5, 4, 4, 6],
            "R1": [4, 2, 3, 3, 3, 2, 4, 4, 2, 3, 4, 4],
            "T2": [4, 7, 4, 7, 4, 7, 7, 6, 5, 6, 5, 5],
            "R2": [3, 2, 4, 4, 2, 4, 3, 2, 4, 4, 3, 2]
        })

        st.dataframe(
            data,
            use_container_width=True
        )

    else:

        st.subheader("Taillard Benchmark")
        st.write("10 Instances | 20 Jobs × 5 Machines")

        st.dataframe(
            df_taillard,
            use_container_width=True
        )

    st.divider()

    st.subheader("Dataset Information")

    st.write("""
    Dataset digunakan untuk mengevaluasi performa algoritma
    berdasarkan karakteristik permasalahan penjadwalan.
    """)


# ==========================================
# 8. CEGA ANALYSIS
# ==========================================

elif menu == "CEGA Analysis":

    st.header("Cross Entropy–Genetic Algorithm")

    st.write("""
    Analisis performa algoritma CEGA dalam menentukan
    urutan pekerjaan dengan nilai makespan minimum.
    """)

    st.subheader("CEGA Results - Artikel 1")

    st.dataframe(
        df_artikel1,
        use_container_width=True
    )

    st.subheader("CEGA Results - Artikel 2")

    st.dataframe(
        df_artikel2[df_artikel2["Metode"] == "CEGA"],
        use_container_width=True
    )

    st.subheader("CEGA Results - Taillard")

    st.dataframe(
        df_taillard[
            ["Instance", "UB", "CEGA Best",
             "CEGA Mean", "CEGA Gap"]
        ],
        use_container_width=True
    )

    fig = px.bar(
        df_taillard,
        x="Instance",
        y="CEGA Gap",
        color_discrete_sequence=[COLORS["CEGA"]],
        labels={"CEGA Gap": "Best Gap (%)"},
        text="CEGA Gap"
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside",
        textfont=dict(
            color="#202124",
            size=10
        )
    )

    fig.update_layout(
        xaxis_title="Instance",
        yaxis_title="Best Gap (%)"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ==========================================
# 9. MFO ANALYSIS
# ==========================================

elif menu == "MFO Analysis":

    st.header("Moth-Flame Optimization")

    st.write("""
    Analisis performa algoritma MFO dalam menyelesaikan
    permasalahan Flow Shop Scheduling.
    """)

    st.subheader("MFO Results - Artikel 1")

    st.dataframe(
        df_artikel1[df_artikel1["Metode"] == "MFO"],
        use_container_width=True
    )

    st.subheader("MFO Results - Artikel 2")

    st.dataframe(
        df_artikel2[df_artikel2["Metode"] == "MFO"],
        use_container_width=True
    )

    st.subheader("MFO Results - Taillard")

    st.dataframe(
        df_taillard[
            ["Instance", "UB", "MFO Best",
             "MFO Mean", "MFO Gap"]
        ],
        use_container_width=True
    )

    fig = px.bar(
        df_taillard,
        x="Instance",
        y="MFO Gap",
        color_discrete_sequence=[COLORS["MFO"]],
        labels={"MFO Gap": "Best Gap (%)"},
        text="MFO Gap"
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside",
        textfont=dict(
            color="#202124",
            size=10
        )
    )

    fig.update_layout(
        xaxis_title="Instance",
        yaxis_title="Best Gap (%)"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ==========================================
# 10. COMPARATIVE ANALYSIS
# ==========================================

elif menu == "Comparative Analysis":

    st.header("Comparative Analysis")

    st.write("""
    Perbandingan hasil eksperimen CEGA dan MFO
    berdasarkan nilai makespan dan gap terhadap
    upper bound pada benchmark Taillard.
    """)

    st.subheader("Best Makespan Comparison")

    fig = px.line(
        df_taillard,
        x="Instance",
        y=["CEGA Best", "MFO Best"],
        markers=True,
        color_discrete_map={
            "CEGA Best": COLORS["CEGA"],
            "MFO Best": COLORS["MFO"]
        }
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=9)
    )

    fig.update_layout(
        xaxis_title="Instance",
        yaxis_title="Makespan",
        hovermode="x unified"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Gap Comparison")

    gap_comparison = df_taillard[
        ["Instance", "CEGA Gap", "MFO Gap"]
    ].melt(
        id_vars="Instance",
        var_name="Algorithm",
        value_name="Gap (%)"
    )

    fig = px.bar(
        gap_comparison,
        x="Instance",
        y="Gap (%)",
        color="Algorithm",
        barmode="group",
        color_discrete_map={
            "CEGA Gap": COLORS["CEGA"],
            "MFO Gap": COLORS["MFO"]
        },
        text="Gap (%)"
    )

    fig.update_traces(
        texttemplate="%{text:.2f}",
        textposition="outside",
        textfont=dict(
            color="#202124",
            size=9
        )
    )

    fig.update_layout(
        xaxis_title="Instance",
        yaxis_title="Gap (%)",
        uniformtext_minsize=8,
        uniformtext_mode="hide"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Detailed Comparison")

    st.dataframe(
        df_taillard,
        use_container_width=True
    )


# ==========================================
# 11. STATISTICAL TEST
# ==========================================

elif menu == "Statistical Test":

    st.header("Statistical Test")

    st.write("""
    Pengujian statistik menggunakan Wilcoxon Signed-Rank
    Test untuk mengetahui apakah terdapat perbedaan
    performa antara CEGA dan MFO.
    """)

    st.subheader("Wilcoxon Test Results")

    st.dataframe(
        df_wilcoxon,
        use_container_width=True
    )

    st.subheader("Interpretation")

    st.markdown("""
    **Kriteria pengambilan keputusan:**

    - p-value < 0.05: terdapat perbedaan yang signifikan.
    - p-value ≥ 0.05: tidak terdapat perbedaan yang signifikan.
    """)

    hasil = df_wilcoxon[
        df_wilcoxon["Perbandingan"] == "Parameter disetel"
    ]

    for _, row in hasil.iterrows():

        if row["Signifikan"]:
            st.success(
                f"{row['Variabel']}: terdapat perbedaan signifikan."
            )
        else:
            st.info(
                f"{row['Variabel']}: tidak terdapat perbedaan "
                "signifikan antara CEGA dan MFO."
            )


# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.caption(
    "TEKNIK OPTIMASI | Urutan Kerja yang Tepat, "
    "Produksi Lebih Cepat — CEGA vs MFO"
)

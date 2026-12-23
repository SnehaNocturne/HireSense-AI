
import streamlit as st


def load_custom_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

        :root {
            --bg: #090b16;
            --panel: #111426;
            --panel2: #171b32;
            --purple: #9471ff;
            --blue: #5b8cff;
            --text: #f3f2ff;
            --muted: #999db8;
            --border: rgba(164, 145, 255, 0.17);
        }

        .stApp {
            background:
                radial-gradient(ellipse at 75% 0%, rgba(91, 72, 190, 0.16), transparent 35%),
                radial-gradient(ellipse at 5% 45%, rgba(48, 89, 180, 0.10), transparent 35%),
                var(--bg);
            color: var(--text);
            font-family: 'DM Sans', sans-serif;
        }

        h1, h2, h3, h4 {
            font-family: 'Space Grotesk', sans-serif !important;
            color: var(--text) !important;
        }

        p, label, span, div {
            font-family: 'DM Sans', sans-serif;
        }

        [data-testid="stHeader"] {
            background: rgba(9, 11, 22, 0.85);
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #111426, #0c1020);
            border-right: 1px solid var(--border);
        }

        [data-testid="stSidebar"] > div {
            padding-top: 2rem;
        }

        [data-testid="stSidebar"] hr {
            border-color: var(--border);
        }

        .brand {
            display: flex;
            align-items: center;
            gap: 13px;
            padding: 10px 0 25px;
        }

        .brand-icon {
            width: 44px;
            height: 44px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 14px;
            background: linear-gradient(135deg, #7655ed, #438cff);
            color: white;
            font-size: 25px;
            box-shadow: 0 0 25px rgba(123, 92, 255, 0.35);
        }

        .brand h2 {
            font-size: 21px;
            margin: 0;
        }

        .brand h2 span,
        .footer h3 span {
            color: #a68aff;
        }

        .brand p {
            font-size: 9px;
            letter-spacing: 2px;
            color: var(--muted);
            margin: 3px 0 0;
        }

        .nav-item {
            padding: 12px 14px;
            margin: 5px 0;
            border-radius: 10px;
            color: #b8bad0;
            font-size: 14px;
        }

        .nav-item.active {
            color: white;
            background: linear-gradient(90deg, rgba(133, 99, 255, .25), rgba(74, 116, 255, .08));
            border: 1px solid rgba(153, 124, 255, .2);
        }

        .sidebar-footer {
            color: #777d9b;
            font-size: 9px;
            letter-spacing: 1.5px;
        }

        .hero {
            position: relative;
            overflow: hidden;
            padding: 42px 44px;
            margin: 10px 0 38px;
            border: 1px solid rgba(164, 145, 255, .22);
            border-radius: 24px;
            background:
                radial-gradient(circle at 85% 20%, rgba(128, 87, 255, .28), transparent 35%),
                linear-gradient(120deg, #171832, #121a35 60%, #1c1940);
            box-shadow: 0 18px 55px rgba(0, 0, 0, .22);
        }

        .hero-label {
            color: #b5a0ff;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 2px;
            margin-bottom: 15px;
        }

        .hero h1 {
            font-size: clamp(34px, 4vw, 54px);
            line-height: 1.12;
            letter-spacing: -2px;
            margin: 0 0 16px;
        }

        .hero h1 span {
            background: linear-gradient(90deg, #ad91ff, #70aaff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .hero > p {
            color: #b7bad3;
            font-size: 15px;
            max-width: 650px;
            line-height: 1.8;
        }

        .hero-bottom {
            display: flex;
            flex-wrap: wrap;
            gap: 22px;
            margin-top: 27px;
            color: #c4c2e4;
            font-size: 12px;
        }

        .section-heading {
            margin: 30px 0 17px;
        }

        .section-heading h3 {
            font-size: 22px;
            margin: 0 0 5px;
        }

        .section-heading p {
            color: var(--muted);
            font-size: 13px;
            margin: 0;
        }

        [data-testid="stVerticalBlockBorderWrapper"] {
            background: linear-gradient(145deg, rgba(25, 29, 53, .95), rgba(15, 19, 36, .95));
            border: 1px solid var(--border) !important;
            border-radius: 17px !important;
            box-shadow: 0 8px 30px rgba(0, 0, 0, .12);
        }

        [data-testid="stFileUploader"] section {
            background: rgba(123, 100, 210, .08);
            border: 1px dashed rgba(160, 137, 255, .42);
            border-radius: 13px;
        }

        [data-testid="stTextArea"] textarea {
            background: #0e1223 !important;
            border: 1px solid rgba(154, 137, 255, .25) !important;
            border-radius: 12px !important;
            color: white !important;
        }

        [data-testid="stTextArea"] textarea:focus {
            border-color: #9275ff !important;
            box-shadow: 0 0 0 2px rgba(146, 117, 255, .15) !important;
        }

        .stButton > button {
            border: 1px solid rgba(174, 150, 255, .3);
            border-radius: 12px;
            padding: 13px 20px;
            font-weight: 700;
            background: linear-gradient(100deg, #7957ed, #477ef2);
            color: white;
            box-shadow: 0 7px 25px rgba(103, 83, 230, .24);
            transition: all .2s ease;
        }

        .stButton > button:hover {
            border-color: #b9a5ff;
            transform: translateY(-2px);
            box-shadow: 0 10px 32px rgba(103, 83, 230, .4);
        }

        [data-testid="stMetric"] {
            background: linear-gradient(145deg, #191d36, #111528);
            padding: 21px;
            border: 1px solid var(--border);
            border-radius: 16px;
            min-height: 125px;
        }

        [data-testid="stMetricLabel"] {
            color: #b6b5d0 !important;
        }

        [data-testid="stMetricValue"] {
            color: #c1aaff !important;
            font-family: 'Space Grotesk', sans-serif;
        }

        .score-number {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 37px;
            font-weight: 700;
            color: #b39aff;
            margin: 8px 0;
        }

        .skill-container {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin: 12px 0;
        }

        .skill-tag {
            padding: 7px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            border: 1px solid;
        }

        .skill-tag.green {
            background: rgba(48, 205, 143, .10);
            color: #65e5b3;
            border-color: rgba(48, 205, 143, .25);
        }

        .skill-tag.purple {
            background: rgba(155, 117, 255, .12);
            color: #c5aaff;
            border-color: rgba(155, 117, 255, .28);
        }

        .skill-tag.blue {
            background: rgba(82, 143, 255, .11);
            color: #91baff;
            border-color: rgba(82, 143, 255, .25);
        }

        [data-testid="stProgressBar"] > div > div {
            background: linear-gradient(90deg, #8157ef, #59a0ff);
            border-radius: 20px;
        }

        [data-testid="stExpander"] {
            background: rgba(24, 28, 50, .75);
            border: 1px solid var(--border);
            border-radius: 12px;
        }

        .results-heading {
            padding: 10px 0 15px;
        }

        .results-heading h2 {
            font-size: 31px;
            margin: 0 0 5px;
        }

        .results-heading p {
            color: var(--muted);
        }

        .footer {
            text-align: center;
            padding: 35px 10px 15px;
        }

        .footer h3 {
            margin-bottom: 5px;
        }

        .footer p, .footer small {
            color: var(--muted);
        }

        .footer small {
            font-size: 10px;
            letter-spacing: 1px;
        }

        #MainMenu, footer {
            visibility: hidden;
        }

        @media (max-width: 768px) {
            .hero {
                padding: 27px 22px;
            }

            .hero h1 {
                font-size: 34px;
            }

            .hero-bottom {
                gap: 10px;
            }
        }

/* RESPONSIVE LAYOUT FIX */

*, *::before, *::after {
    box-sizing: border-box;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    max-width: 100%;
    min-width: 0;
}

[data-testid="stMainBlockContainer"] {
    padding-left: clamp(1rem, 4vw, 3rem);
    padding-right: clamp(1rem, 4vw, 3rem);
}

.hero {
    width: 100%;
    max-width: 100%;
    overflow-wrap: anywhere;
}

.hero h1 {
    max-width: 100%;
    overflow-wrap: break-word;
    word-break: normal;
}

.hero > p {
    max-width: 100%;
}

@media (max-width: 900px) {
    [data-testid="stMainBlockContainer"] {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .hero {
        padding: 28px 22px;
    }

    .hero h1 {
        font-size: 34px;
        letter-spacing: -1px;
    }
}

        </style>
        """,
        unsafe_allow_html=True
    )

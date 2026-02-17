import streamlit as st
import feedparser
from newspaper import Article
import datetime

# Konfiguracja strony
st.set_page_config(page_title="Moja Prasówka VIP", page_icon="📰", layout="wide")

# Estetyka "Reader Mode"
st.markdown("""
    <style>
    .reportview-container { background: #fdfdfd; }
    .main .block-container { padding-top: 2rem; max-width: 900px; }
    h1 { font-family: 'Playfair Display', serif; color: #1a1a1a; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #f0f2f6; }
    .article-text { font-family: 'Georgia', serif; line-height: 1.6; font-size: 1.1rem; color: #333; }
    </style>
    """, unsafe_allow_html=True)

# Definicja źródeł RSS
SOURCES = {
    "Gazeta Prawna": "https://www.gazetaprawna.pl/rss.xml",
    "wGospodarce": "https://wgospodarce.pl/rss",
    "Niezależna": "https://niezalezna.pl/rss",
    "Nasz Dziennik": "https://naszdziennik.pl/rss"
}

st.title("📰 Twoja Interaktywna Prasówka")
st.caption(f"Stan na dzień: {datetime.date.today().strftime('%d.%m.%Y')}")

# Pasek boczny
st.sidebar.header("Ustawienia")
choice = st.sidebar.radio("Wybierz źródło:", list(SOURCES.keys()))
limit = st.sidebar.slider("Liczba newsów:", 5, 30, 15)

def fetch_full_text(url):
    try:
        article = Article(url, language='pl')
        article.download()
        article.parse()
        return article.text
    except Exception as e:
        return f"Błąd pobierania treści: {e}"

# Główna pętla aplikacji
feed = feedparser.parse(SOURCES[choice])

if not feed.entries:
    st.warning("Nie znaleziono wpisów w tym kanale RSS.")
else:
    for entry in feed.entries[:limit]:
        with st.expander(f"📌 {entry.title}", expanded=False):
            st.write(f"**Data publikacji:** {entry.get('published', 'Brak danych')}")
            
            # Unikalny klucz dla przycisku
            if st.button("WYŚWIETL PEŁNY ARTYKUŁ (BEZ REKLAM)", key=entry.link):
                with st.spinner('Trwa czyszczenie tekstu z reklam...'):
                    content = fetch_full_text(entry.link)
                    st.markdown(f'<div class="article-text">{content}</div>', unsafe_allow_html=True)
                    st.divider()
                    st.markdown(f"[Przejdź do źródła]({entry.link})")
            else:
                # Wyświetla skrót jeśli przycisk nie został kliknięty
                st.write(entry.get('summary', 'Kliknij przycisk powyżej, aby wczytać treść.'))

st.sidebar.markdown("---")
st.sidebar.info("Aplikacja filtruje kod HTML i reklamy, serwując czysty tekst.")
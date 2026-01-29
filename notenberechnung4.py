import streamlit as st
import math

st.title("📊 Notenrechner")

noten_map = {
    "1+": 0.75, "1": 1.0, "1-": 1.25,
    "2+": 1.75, "2": 2.0, "2-": 2.25,
    "3+": 2.75, "3": 3.0, "3-": 3.25,
    "4+": 3.75, "4": 4.0, "4-": 4.25,
    "5+": 4.75, "5": 5.0, "5-": 5.25,
    "6": 6.0
}

def parse_noten(text):
    noten = []
    for n in text.split(","):
        n = n.strip()
        if n in noten_map:
            noten.append(noten_map[n])
    return noten

# ───── Eingaben ─────
st.write("### 📝 Arbeiten (40 %)")
arbeiten = parse_noten(st.text_input("z. B. 2, 3+, 1-", ""))

st.write("### 🗣️ Mündliche Mitarbeit")
muendlich = parse_noten(st.text_input("z. B. 2+, 2, 3-", ""))

st.write("### 🧪 Tests")
tests = parse_noten(st.text_input("z. B. 3, 2+, 2-", ""))

# ───── Berechnung ─────
teile = []

if arbeiten:
    avg_arbeiten = sum(arbeiten) / len(arbeiten)
    teile.append((avg_arbeiten, 0.4))
    st.write(f"📘 **Ø Arbeiten:** {avg_arbeiten:.2f}")

# Mündlich intern gewichten
muendlich_teile = []

if muendlich:
    avg_muendlich = sum(muendlich) / len(muendlich)
    muendlich_teile.append((avg_muendlich, 0.8))
    st.write(f"🗣️ **Ø Mündlich:** {avg_muendlich:.2f}")

if tests:
    avg_tests = sum(tests) / len(tests)
    muendlich_teile.append((avg_tests, 0.2))
    st.write(f"🧪 **Ø Tests:** {avg_tests:.2f}")

if muendlich_teile:
    gewicht_summe = sum(w for _, w in muendlich_teile)
    muendlich_gesamt = sum(v * w for v, w in muendlich_teile) / gewicht_summe
    teile.append((muendlich_gesamt, 0.6))
    st.write(f"🗣️ **Mündliche Gesamtnote:** {muendlich_gesamt:.2f}")

# Gesamtnote
if teile:
    gesamt = sum(v * w for v, w in teile) / sum(w for _, w in teile)
    endnote = math.floor(gesamt + 0.5)

    st.write("---")
    st.write(f"📈 **Gesamtdurchschnitt:** {gesamt:.2f}")
    st.success(f"🎓 **Endnote (gerundet): {endnote}**")
else:
    st.info("Bitte mindestens **eine Note** eingeben.")

# Streamlit Notes 📚

## Setup
- Install: `python -m pip install streamlit`
- Run: `python -m streamlit run app.py`
- Stop: `Ctrl + C`
- VS Code zoom in: `Ctrl + Plus`
- VS Code zoom out: `Ctrl + Minus`
- Emoji picker: `Windows + .`

---

## Day 1 & 2 — Text Elements

### st.title()
- Sabse bada heading
- Ek baar use karo page pe
```python
st.title("Mera App 🚀")
```

### st.header()
- Sections banane ke liye
- Multiple baar use kar sakte hain
```python
st.header("About Me 👋")
```

### st.subheader()
- Section ke andar sub-sections
```python
st.subheader("B.Tech - XYZ College")
```

### st.text()
- Plain simple text
- Koi formatting nahi
```python
st.text("Main Kolkata mein rehta hun")
```

### st.write()
- Sabse flexible element
- Text, number, boolean sab display kar sakta hai
```python
st.write("Hello!")
st.write(1234)
st.write(True)
```

### st.markdown()
- Styling wala text
```python
st.markdown("**Bold**")
st.markdown("*Italic*")
st.markdown("***Bold + Italic***")
st.markdown(":red[Laal]")
st.markdown(":blue[Neela]")
st.markdown(":green[Hara]")
st.markdown("[Link Text](https://google.com)")
```

### st.divider()
- Sections ke beech line draw karta hai
```python
st.divider()
```

---

## Size Order (Bada se Chota)
title > header > subheader > text

---

## Aaj ka Project
- Resume/Portfolio page banaya
- title, header, subheader, text, markdown, divider sab use kiya
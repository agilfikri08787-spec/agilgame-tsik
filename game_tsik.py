import streamlit as st
import random

# Daftar soal (campuran fisika dan matematika)
questions = [
    {
        "question": "Berapa hasil dari 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "answer": "4",
        "subject": "Matematika"
    },
    {
        "question": "Apa rumus kecepatan dalam fisika?",
        "options": ["v = s/t", "F = ma", "E = mc²", "P = IV"],
        "answer": "v = s/t",
        "subject": "Fisika"
    },
    {
        "question": "Berapa nilai π (pi) hingga 2 desimal?",
        "options": ["3.14", "3.15", "3.16", "3.17"],
        "answer": "3.14",
        "subject": "Matematika"
    },
    {
        "question": "Apa satuan gaya dalam SI?",
        "options": ["Newton", "Joule", "Watt", "Volt"],
        "answer": "Newton",
        "subject": "Fisika"
    },
    {
        "question": "Berapa akar kuadrat dari 16?",
        "options": ["3", "4", "5", "6"],
        "answer": "4",
        "subject": "Matematika"
    },
    {
        "question": "Apa hukum Newton pertama?",
        "options": ["Hukum Inersia", "F = ma", "Aksi-Reaksi", "Gravitasi"],
        "answer": "Hukum Inersia",
        "subject": "Fisika"
    }
]

# Fungsi untuk reward (pesan + gambar lucu dari URL publik)
def give_reward():
    rewards = [
        {"message": "Selamat! Kamu genius! 🎉", "image": "https://i.imgur.com/4M7IbA0.jpg"},  # Gambar kucing lucu
        {"message": "Wow, jawabanmu benar! Terus belajar ya! 🌟", "image": "https://i.imgur.com/9r1qE4w.jpg"},  # Meme motivasi
        {"message": "Hebat! Kamu pemenangnya! 🏆", "image": "https://i.imgur.com/8KQ6Q7L.jpg"}  # ASCII art alternatif jika gambar gagal
    ]
    reward = random.choice(rewards)
    st.success(reward["message"])
    st.image(reward["image"], caption="Reward untukmu!", width=300)

# Inisialisasi session state
if 'current_question' not in st.session_state:
    st.session_state.current_question = random.choice(questions)
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'answered' not in st.session_state:
    st.session_state.answered = False

# UI Streamlit
st.title("🎮 Game Kuis Fisika & Matematika untuk Kakak!")
st.write("Jawab soal-soal ini. Jika benar, dapat reward gratis! 😊")

# Tampilkan soal
if not st.session_state.answered:
    st.subheader(f"Soal ({st.session_state.current_question['subject']}): {st.session_state.current_question['question']}")
    selected_option = st.radio("Pilih jawaban:", st.session_state.current_question['options'], key="radio")
    
    if st.button("Jawab"):
        if selected_option == st.session_state.current_question['answer']:
            st.session_state.score += 1
            give_reward()
        else:
            st.error(f"Salah! Jawaban benar: {st.session_state.current_question['answer']}. Coba lagi!")
        st.session_state.answered = True

# Tombol untuk soal berikutnya
if st.session_state.answered:
    if st.button("Soal Berikutnya"):
        st.session_state.current_question = random.choice(questions)
        st.session_state.answered = False
        st.rerun()

# Tampilkan skor
st.write(f"Skor kamu: {st.session_state.score}")

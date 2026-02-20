import streamlit as st

# ---------------------------
# Quiz de Personalidad
# ---------------------------

st.set_page_config(page_title="QUIZZ de Personalidad", page_icon="🧠", layout="centered")

st.title("🧠 Quiz de Personalidad")
st.caption("EL Mejor Quizzzzz.")

TRAIT_INFO = {
    "Explorador": {
        "tagline": "Curioso/a, busca novedades y abierto/a a nuevas experiencias.",
        "tips": [
            "Intenta hobbies nuevos con regularidad.",
            "Viaja o explora incluso tu ciudad.",
            "Lleva una lista de curiosidades por aprender."
        ]
    },
    "Planificador": {
        "tagline": "Organizado/a, orientado/a a metas y feliz con estructura.",
        "tips": [
            "Usa listas de tareas y bloquea tiempos.",
            "Divide objetivos en pasos semanales.",
            "Crea rutinas que reduzcan la fatiga de decisión."
        ]
    },
    "Conector": {
        "tagline": "Sociable, solidario/a y energizado/a por la gente.",
        "tips": [
            "Agenda encuentros regulares con amigos.",
            "Únete a comunidades de tus intereses.",
            "Practica la escucha activa."
        ]
    },
    "Analista": {
        "tagline": "Reflexivo/a, lógico/a y motivado/a por el entendimiento.",
        "tips": [
            "Anota tus suposiciones.",
            "Aprende haciendo proyectos y experimentos.",
            "Equilibra el análisis con plazos de acción."
        ]
    },
}

QUESTIONS = [
    {
        "question": "En una mañana libre, preferirías:",
        "options": [
            ("Vagar por algún lugar nuevo sin plan", {"Explorador": 2}),
            ("Hacer algo random, rollo pillar la primera cosa que tengas que hacer y hacerla", {"Planificador": 2}),
            ("Quedar con amigos", {"Conector": 2}),
            ("Hacer ejercicio", {"Analista": 2}),
        ],
    },
    {
        "question": "Que animal se parece mas a ti (no que tu pienses que te parezcas, sino que los demas te vean como ese animal) Pon el que mas se acerca a tu personalidad:",
        "options": [
            ("Cocodrilo", {"Explorador": 2, "Analista": 1}),
            ("Cobaya", {"Planificador": 2}),
            ("Guacamayo", {"Conector": 2}),
            ("Serpiente", {"Analista": 2}),
        ],
    },
    {
        "question": "Que peli es la unica buena aqui?:",
        "options": [
            ("Full Metal Jacket", {"Explorador": 2}),
            ("Ciudadano Kane", {"Planificador": 2}),
            ("Los Increibles", {"Conector": 2}),
            ("Sunset Boulevard", {"Analista": 2}),
        ],
    },
    {
        "question": "Cuando estas libre?:",
        "options": [
            ("Sabado?", {"Explorador": 2}),
            ("Ningun dia no me interesas en absoluto", {"Planificador": 2}),
            ("Miercoles", {"Conector": 2}),
            ("Viernes", {"Analista": 2}),
        ],
    },
    {
        "question": "Que mejorarias de este quizz?:",
        "options": [
            ("A la persona que lo hizo", {"Explorador": 2}),
            ("Nada", {"Planificador": 2}),
            ("Todo", {"Conector": 2}),
            ("Por donde empezar...", {"Analista": 2}),
        ],
    },
]

TRAITS = list(TRAIT_INFO.keys())

def init_state():
    if "step" not in st.session_state:
        st.session_state.step = 0
    if "scores" not in st.session_state:
        st.session_state.scores = {t: 0 for t in TRAITS}
    if "answers" not in st.session_state:
        st.session_state.answers = [None] * len(QUESTIONS)

def reset_quiz():
    st.session_state.step = 0
    st.session_state.scores = {t: 0 for t in TRAITS}
    st.session_state.answers = [None] * len(QUESTIONS)

def apply_option_points(points_map, add=True):
    sign = 1 if add else -1
    for trait, pts in points_map.items():
        st.session_state.scores[trait] += sign * pts

def compute_top_traits():
    scores = st.session_state.scores
    max_score = max(scores.values())
    top = [t for t, v in scores.items() if v == max_score]
    sorted_traits = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    secondary = None
    if len(sorted_traits) > 1:
        secondary_score = sorted_traits[1][1]
        secondary = [t for t, v in sorted_traits if v == secondary_score and t not in top]
        secondary = secondary[0] if secondary else None
    return top, secondary, scores

init_state()

# Controles de cabecera
col1, col2 = st.columns([1, 1])
with col1:
    st.progress((st.session_state.step) / len(QUESTIONS))
with col2:
    if st.button("Reiniciar"):
        reset_quiz()
        st.rerun()

if st.session_state.step < len(QUESTIONS):
    q = QUESTIONS[st.session_state.step]
    st.header(f"Pregunta {st.session_state.step + 1} de {len(QUESTIONS)}")
    st.write(q["question"])
    options = [opt[0] for opt in q["options"]]
    selected = st.radio("Selecciona una opción:", options, index=st.session_state.answers[st.session_state.step] if st.session_state.answers[st.session_state.step] is not None else 0)
    next_clicked = st.button("Siguiente", key="siguiente")
    prev_clicked = st.button("Anterior", key="anterior")

    if next_clicked:
        prev_answer = st.session_state.answers[st.session_state.step]
        # If an answer was already selected, remove its points before adding new
        if prev_answer is not None:
            prev_points = q["options"][prev_answer][1]
            apply_option_points(prev_points, add=False)
        new_index = options.index(selected)
        st.session_state.answers[st.session_state.step] = new_index
        apply_option_points(q["options"][new_index][1], add=True)
        st.session_state.step += 1
        st.rerun()
    elif prev_clicked and st.session_state.step > 0:
        prev_answer = st.session_state.answers[st.session_state.step]
        # If selected, remove current answer's points
        if prev_answer is not None:
            prev_points = q["options"][prev_answer][1]
            apply_option_points(prev_points, add=False)
            st.session_state.answers[st.session_state.step] = None
        st.session_state.step -= 1
        st.rerun()
else:
    import matplotlib.pyplot as plt
    import numpy as np

    top_traits, secondary_trait, scores = compute_top_traits()
    main_trait = top_traits[0] if top_traits else None

    trait_data = TRAIT_INFO[main_trait] if main_trait in TRAIT_INFO else {"tips": []}

    st.subheader("✅ Fin del Quiz")
    st.markdown("## Resultado del Quiz 🎉")

    bin_labels = ["Guapa", "Interesante", "Inteligente", "Humor"]
    nivel_de_guapa = st.session_state.get("nivel_de_guapa", np.random.randint(5, 6))
    nivel_de_interesante = st.session_state.get("nivel_de_interesante", np.random.randint(7, 10))
    nivel_de_inteligente = st.session_state.get("nivel_de_inteligente", np.random.randint(8, 10))
    nivel_de_humor = st.session_state.get("nivel_de_humor", np.random.randint(8, 10))
    bin_values = [nivel_de_guapa, nivel_de_interesante, nivel_de_inteligente, nivel_de_humor]

    fig3, ax3 = plt.subplots()
    ax3.bar(bin_labels, bin_values, color=['#d7263d', '#005377', '#66bb6a', '#ffcf44'])
    ax3.set_ylim(0, 10)
    ax3.set_ylabel("Nivel (1-10)")
    ax3.set_title("TU")
    for i, v in enumerate(bin_values):
        ax3.text(i, v + 0.2, str(v), ha='center', va='bottom')
    st.pyplot(fig3)

    st.divider()
    st.caption("Gracias por completar el quizzzz")
    st.stop()
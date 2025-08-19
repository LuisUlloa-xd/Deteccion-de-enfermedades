
import streamlit as st

# Diccionario de síntomas y enfermedades con recomendaciones
diseases = {
    "Gripe": {
        "symptoms": ["fiebre", "tos", "dolor de garganta", "congestion nasal", "cansancio"],
        "recommendations": "Descansar, tomar líquidos, consumir frutas ricas en vitamina C y, si persisten los síntomas, acudir al médico."
    },
    "COVID-19": {
        "symptoms": ["fiebre", "tos seca", "dificultad para respirar", "perdida de olfato", "dolor de cabeza"],
        "recommendations": "Aislarse, usar mascarilla, hidratarse, controlar la fiebre y acudir al centro de salud para una prueba."
    },
    "Asma": {
        "symptoms": ["dificultad para respirar", "silbido al respirar", "opresion en el pecho", "tos nocturna"],
        "recommendations": "Evitar el polvo y humo, usar el inhalador recetado y acudir al médico si empeoran los síntomas."
    },
    "Anemia": {
        "symptoms": ["cansancio", "mareos", "piel palida", "falta de concentracion"],
        "recommendations": "Consumir alimentos ricos en hierro (espinaca, hígado, lentejas), realizar chequeo médico y evitar esfuerzos excesivos."
    },
    "Gastritis": {
        "symptoms": ["dolor abdominal", "nauseas", "vomitos", "acidez estomacal"],
        "recommendations": "Evitar comidas picantes, grasas y alcohol, mantener horarios de comida regulares y consultar a un especialista."
    },
    "Diabetes": {
        "symptoms": ["sed excesiva", "mucha hambre", "orinar frecuente", "cansancio", "vision borrosa"],
        "recommendations": "Reducir consumo de azúcares, seguir dieta balanceada, realizar actividad física y control médico constante."
    }
}

st.title("🩺 Sistema de Diagnóstico Escolar con Recomendaciones")
st.write("Responde las siguientes preguntas con **Sí** o **No** para obtener un diagnóstico y recomendaciones.")

# Lista de preguntas (síntomas)
questions = list(set([symptom for disease in diseases.values() for symptom in disease["symptoms"]]))

# Guardar respuestas
answers = {}
for q in questions:
    answers[q] = st.radio(f"¿Tienes {q}?", ["No", "Sí"], horizontal=True)

# Analizar respuestas
if st.button("Obtener diagnóstico"):
    possible_diseases = []
    for disease, info in diseases.items():
        score = sum([1 for s in info["symptoms"] if answers[s] == "Sí"])
        if score >= len(info["symptoms"]) // 2:  # Al menos la mitad de síntomas
            possible_diseases.append((disease, info["recommendations"]))

    if possible_diseases:
        st.subheader("✅ Posibles diagnósticos:")
        for dis, rec in possible_diseases:
            st.write(f"**{dis}**")
            st.write(f"Recomendaciones: {rec}")
    else:
        st.error("No se ha detectado una enfermedad clara. Te recomendamos acudir a un médico para una evaluación más precisa.")

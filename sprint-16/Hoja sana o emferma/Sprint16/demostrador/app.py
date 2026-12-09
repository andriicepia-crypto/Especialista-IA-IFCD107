import numpy as np
import streamlit as st
from PIL import Image, ImageStat
import logica

st.set_page_config(page_title="Detección de Hojas Enfermas · Patata", layout="centered")

@st.cache_resource
def obtener_modelo():
    return logica.cargar_modelo()

modelo, meta = obtener_modelo()

def extraer_caracteristicas_imagen(archivo_subido) -> dict:
    """Calcula ancho, alto, brillo, contraste e índice de verdor (G - R) desde una imagen."""
    with Image.open(archivo_subido) as im:
        im_rgb = im.convert("RGB")
        ancho, alto = im_rgb.size
        stat = ImageStat.Stat(im_rgb)
        r_mean, g_mean, _ = stat.mean
        brillo = float(np.mean(stat.mean))
        contraste = float(np.mean(stat.stddev))
        verdor = float(g_mean - r_mean)

    return {
        "ancho": int(ancho),
        "alto": int(alto),
        "brillo": round(brillo, 2),
        "contraste": round(contraste, 2),
        "verdor": round(verdor, 2),
    }

st.title("Detección de Hojas Enfermas en Cultivos de Patata")
st.caption("Demostrador del Equipo 5 Green · Válido únicamente para hojas de patata (PlantVillage-Dataset).")

# --- BLOQUE 1: SUBIDA OPCIONAL DE IMAGEN ---
st.subheader("1. Analizar subiendo una foto de la hoja (opcional)")
foto = st.file_uploader("Sube una imagen (.jpg, .jpeg, .png)", type=["jpg", "jpeg", "png"])

valores_defecto = {
    "ancho": 256,
    "alto": 256,
    "brillo": 115.0,
    "contraste": 40.0,
    "verdor": 8.0,
}

if foto is not None:
    st.image(foto, caption="Imagen cargada", width=260)
    valores_defecto = extraer_caracteristicas_imagen(foto)
    st.info(
        f"Métricas extraídas automáticamente → Ancho: {valores_defecto['ancho']} px | "
        f"Alto: {valores_defecto['alto']} px | Brillo: {valores_defecto['brillo']} | "
        f"Contraste: {valores_defecto['contraste']} | Verdor: {valores_defecto['verdor']}"
    )

# --- BLOQUE 2: FORMULARIO DE DATOS (SE RELLENA SOLO SI SUBISTE FOTO) ---
st.subheader("2. Datos de la hoja para predicción")
with st.form("formulario_hoja"):
    col1, col2 = st.columns(2)
    with col1:
        ancho = st.number_input("Ancho de la imagen (píxeles)", min_value=1, max_value=4096, value=int(valores_defecto["ancho"]))
        brillo = st.number_input("Brillo medio (escala 0 a 255)", min_value=0.0, max_value=255.0, value=float(valores_defecto["brillo"]))
        verdor = st.number_input("Índice de verdor (G - R)", min_value=-255.0, max_value=255.0, value=float(valores_defecto["verdor"]))
    with col2:
        alto = st.number_input("Alto de la imagen (píxeles)", min_value=1, max_value=4096, value=int(valores_defecto["alto"]))
        contraste = st.number_input("Contraste (desviación típica)", min_value=0.0, max_value=255.0, value=float(valores_defecto["contraste"]))

    enviar = st.form_submit_button("Analizar hoja de patata")

if enviar:
    datos = {
        "ancho": int(ancho),
        "alto": int(alto),
        "brillo": float(brillo),
        "contraste": float(contraste),
        "verdor": float(verdor),
    }
    errores = logica.validar_hoja(datos, meta)
    if errores:
        for err in errores:
            st.error(err)
    else:
        res = logica.predecir_hoja(datos, modelo, meta)
        prob = res["probabilidad"]
        fiable = res.get("fiable", True)
        diagnostico = res.get("diagnostico", "ENFERMA" if prob >= 0.5 else "SANA")

        c1, c2 = st.columns(2)
        c1.metric("Probabilidad de enfermedad", f"{prob:.0%}")
        c2.metric("Diagnóstico orientativo", diagnostico if fiable else "NO FIABLE (REVISAR)")

        st.progress(min(max(float(prob), 0.0), 1.0))

        estado_txt = "FIABLE" if fiable else "NO FIABLE (derivar a revisión humana)"
        if fiable:
            st.info(
                f"Estimación orientativa. Estado de confianza: {estado_txt}. "
                "Válido únicamente para hojas de patata (PlantVillage-Dataset). "
                "Si el contraste es < 15, la luz es extrema o la probabilidad está en zona dudosa, derivar a revisión humana."
            )
        else:
            st.warning(
                f"⚠️ Estado de confianza: {estado_txt}. "
                "La imagen tiene bajo contraste (< 15), iluminación extrema o probabilidad en zona dudosa. No tomar decisión automática."
            )
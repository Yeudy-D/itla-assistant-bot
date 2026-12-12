# Base de conocimiento del Chatbot del ITLA
# Cada entrada contiene:
# - response: respuesta del chatbot
# - words: lista de palabras clave / variantes de la pregunta
# - single_response: True si basta con coincidir con cualquier palabra de la lista
# - required_words: palabras obligatorias si single_response es False

PREGUNTAS_ITLA = [
    # Saludos y cortesía
    {
        "response": "¡Hola! Soy el asistente virtual del ITLA. ¿En qué te puedo ayudar hoy?",
        "words": ["hola", "klk", "saludos", "buenas", "buenos", "dias", "tardes", "noches"],
        "single_response": True,
        "required_words": [],
    },
    {
        "response": "¡Todo excelente por aquí! Listo para responder tus dudas sobre el ITLA. ¿Qué necesitas saber?",
        "words": ["como", "estas", "va", "vas", "sientes", "tal"],
        "single_response": False,
        "required_words": ["como", "estas"],
    },
    {
        "response": "¡Siempre a la orden! Si tienes otra pregunta sobre el ITLA, aquí estoy.",
        "words": ["gracias", "agradezco", "thanks", "genial", "perfecto"],
        "single_response": True,
        "required_words": [],
    },

    # 1. Qué es el ITLA
    {
        "response": "El ITLA (Instituto Tecnológico de Las Américas) es una institución de educación superior especializada en tecnología, innovación y formación técnica profesional en la República Dominicana.",
        "words": ["que", "es", "itla", "significa", "instituto", "tecnologico", "americas"],
        "single_response": False,
        "required_words": ["itla"],
    },

    # 2. Ubicación
    {
        "response": "El campus principal del ITLA está ubicado en la Autopista Las Américas, Km. 27, La Caleta, Boca Chica, Santo Domingo, República Dominicana.",
        "words": ["donde", "ubicado", "ubicacion", "direccion", "queda", "llegar", "campus", "caleta", "boca", "chica"],
        "single_response": True,
        "required_words": [],
    },

    # 3. Carreras / Tecnólogos
    {
        "response": "El ITLA ofrece carreras de nivel tecnólogo como Desarrollo de Software, Redes de Información, Seguridad Informática, Multimedia, Mecatrónica, Manufactura Automatizada, Inteligencia Artificial y Ciencia de Datos.",
        "words": ["carreras", "tecnologos", "estudiar", "ofrecen", "programas", "areas", "software", "redes", "ciberseguridad", "multimedia"],
        "single_response": True,
        "required_words": [],
    },

    # 4. Admisiones e Inscripción
    {
        "response": "Para inscribirte en el ITLA debes completar el formulario de admisión en línea en itla.edu.do, presentar tu récord de notas de bachiller, acta de nacimiento, cédula, fotos 2x2 y tomar las pruebas de admisión (POMA / evaluación).",
        "words": ["inscribirme", "inscribo", "inscripcion", "admision", "admisiones", "requisitos", "entrar", "ingresar", "nuevo", "ingreso", "poma"],
        "single_response": True,
        "required_words": [],
    },

    # 5. Duración de las carreras
    {
        "response": "Las carreras de tecnólogo en el ITLA tienen una duración aproximada de 2 años (6 a 7 cuatrimestres, dependiendo de la carrera y la carga académica).",
        "words": ["dura", "duracion", "tiempo", "cuatrimestres", "anos", "terminar", "graduarse"],
        "single_response": True,
        "required_words": [],
    },

    # 6. Horarios y tandas
    {
        "response": "El ITLA cuenta con tandas matutina, vespertina y nocturna, además de modalidades presenciales, semipresenciales y virtuales según la asignatura.",
        "words": ["horario", "horarios", "tanda", "tandas", "manana", "tarde", "noche", "virtual", "presencial"],
        "single_response": True,
        "required_words": [],
    },

    # 7. Becas
    {
        "response": "El ITLA dispone de programas de becas (como becas de excelencia académica, MESCYT y acuerdos institucionales). Puedes consultar las convocatorias vigentes en el departamento de Bienestar Estudiantil o en itla.edu.do.",
        "words": ["beca", "becas", "ayuda", "economica", "mescyt", "descuento", "excelencia"],
        "single_response": True,
        "required_words": [],
    },

    # 8. Costos y matrícula
    {
        "response": "El costo varía según la cantidad de créditos inscritos por cuatrimestre. El ITLA ofrece tarifas accesibles por ser una institución pública de educación superior; puedes ver el tarifario actualizado en itla.edu.do.",
        "words": ["costo", "cuesta", "precio", "pagar", "matricula", "creditos", "mensualidad", "dinero"],
        "single_response": True,
        "required_words": [],
    },

    # 9. Educación continua / Cursos / Inglés
    {
        "response": "Sí, el ITLA ofrece cursos, diplomados y certificaciones de Educación Continua en áreas como programación, bases de datos, ciberseguridad, diseño e inglés.",
        "words": ["cursos", "diplomados", "educacion", "continua", "ingles", "certificaciones", "talleres"],
        "single_response": True,
        "required_words": [],
    },

    # 10. Contacto y página web
    {
        "response": "Puedes comunicarte con el ITLA a través de su portal oficial https://itla.edu.do o llamando al teléfono (809) 738-4852.",
        "words": ["contacto", "telefono", "numero", "llamar", "pagina", "web", "portal", "correo", "email"],
        "single_response": True,
        "required_words": [],
    },

    # 11. Transporte
    {
        "response": "El ITLA cuenta con rutas de transporte estudiantil desde varios puntos estratégicos de Santo Domingo hacia el campus en La Caleta.",
        "words": ["transporte", "autobus", "guagua", "ruta", "rutas", "bus"],
        "single_response": True,
        "required_words": [],
    },

    # 12. Calendario / Inicio de clases
    {
        "response": "El ITLA trabaja por cuatrimestres (enero-abril, mayo-agosto y septiembre-diciembre). Las fechas exactas de inicio y reinscripción se publican en el calendario académico de itla.edu.do.",
        "words": ["cuando", "inician", "empiezan", "clases", "calendario", "fecha", "fechas", "reinscripcion"],
        "single_response": True,
        "required_words": [],
    },
]

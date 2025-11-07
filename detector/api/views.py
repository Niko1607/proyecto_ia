from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Conversation, Message
import random

EMOCIONES = {
    "triste": "tristeza",
    "feliz": "alegría",
    "rabia": "enojo",
    "molesto": "enojo",
    "cansado": "cansado",
    "solo": "soledad",
    "ansioso": "ansiedad",
    "estresado": "estrés",
}

RESPUESTAS = {
    "tristeza": [
        "Lamento que te sientas triste. ¿Quieres hablar sobre ello?",
        "La tristeza es una emoción natural. Estoy aquí para escucharte.",
        "Si quieres, podemos hablar de lo que te hace sentir así.",
        "Lamento que te sientas así… ¿Quieres contarme qué pasó?",
        "Suena duro… Estoy aquí para escucharte."
    ],
    "alegría": [
        "¡Me alegra escuchar eso! ¿Qué te hace sentir tan feliz?",
        "¡Eso es genial! La felicidad es contagiosa.",
        "¡Qué bueno que te sientas así! ¿Quieres compartir más?",
        "¡Fantástico! La alegría es una emoción maravillosa.",
        "¡Me encanta escuchar noticias felices!"
    ],
    "enojo": [
        "Entiendo que estés molesto. ¿Quieres hablar sobre lo que te está causando enojo?",
        "El enojo es una emoción válida. Estoy aquí para escucharte.",
        "Si quieres, podemos hablar de lo que te hace sentir así.",
        "Lamento que te sientas así… ¿Quieres contarme qué pasó?",
        "Suena frustrante… Estoy aquí para escucharte."
    ],
    "ansiedad": [
        "La ansiedad puede ser abrumadora. ¿Quieres hablar sobre lo que te preocupa?",
        "Estoy aquí para escucharte. La ansiedad es una emoción común.",
        "Si quieres, podemos hablar de lo que te hace sentir así.",
        "Lamento que te sientas así… ¿Quieres contarme qué pasó?",
        "Suena difícil… Estoy aquí para escucharte."
    ],
    "soledad": [
        "La soledad puede ser difícil. ¿Quieres hablar sobre cómo te sientes?",
        "Estoy aquí para escucharte. La soledad es una emoción común.",
        "Si quieres, podemos hablar de lo que te hace sentir así.",
        "Lamento que te sientas así… ¿Quieres contarme qué pasó?",
        "Suena duro… Estoy aquí para escucharte."
    ],
    "estres": [
        "El estrés puede ser abrumador. ¿Quieres hablar sobre lo que te preocupa?",
        "Estoy aquí para escucharte. El estrés es una emoción común.",
        "Si quieres, podemos hablar de lo que te hace sentir así.",
        "Lamento que te sientas así… ¿Quieres contarme qué pasó?",
        "Suena difícil… Estoy aquí para escucharte."
    ],
    "cansado": [
        "El cansancio puede afectar mucho. ¿Quieres hablar sobre lo que te está agotando?",
        "Estoy aquí para escucharte. El cansancio es una emoción común.",
        "Si quieres, podemos hablar de lo que te hace sentir así.",
        "Lamento que te sientas así… ¿Quieres contarme qué pasó?",
        "Suena agotador… Estoy aquí para escucharte."
    ],
    "desconocida": [
        "No estoy seguro de cómo responder a eso, pero estoy aquí para escucharte.",
        "Esa es una emoción interesante. ¿Quieres contarme más?",
        "No estoy familiarizado con esa emoción, pero estoy aquí para ti.",
        "Suena complicado… Estoy aquí para escucharte.",
        "Estoy aquí para ti, sin importar cómo te sientas."
        "Entiendo… ¿quieres contarme más?",
        "Estoy aquí, puedes decirme lo que quieras.",
        "Te escucho, ¿qué pasa?"
    ]
}

def detectar_emocion(texto):
    texto_lower = texto.lower()
    for palabra, emocion in EMOCIONES.items():
        if palabra in texto_lower:
            return emocion
    return "desconocida"

@api_view(['POST'])
def chatbot(request):
    texto = request.data.get('mensaje')
    
    emocion = detectar_emocion(texto)
    
    respuesta = random.choice(RESPUESTAS[emocion])
    
    return Response({
        'respuesta': respuesta,
        'emocion': emocion
    })
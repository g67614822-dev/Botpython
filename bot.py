import random
import datetime

def repondre(message):
    message = message.lower()
    
    if "salut" in message or "bonjour" in message:
        return "Salut ! Moi c’est ton bot. Tu veux quoi ?"
    
    elif "heure" in message:
        heure = datetime.datetime.now().strftime("%H:%M")
        return f"Il est {heure} boss"
    
    elif "prix" in message:
        return "Voici nos prix :\n- Basique : 10$\n- Pro : 25$\n- VIP : 50$"
    
    elif "blague" in message:
        blagues = [
            "Pourquoi les plongeurs plongent toujours en arrière ? Parce que sinon ils tombent dans le bateau.",
            "Que dit un Python à un autre Python ? Tu ssssssiffles bien.",
            "C’est l’histoire d’un pingouin qui respire par les fesses. Un jour il s’assoit et il meurt."
        ]
        return random.choice(blagues)
    
    elif "bye" in message or "a+" in message:
        return "À plus ! Tape Ctrl+C pour me couper."
    
    else:
        return "J’ai pas compris. Essaie : salut, heure, prix, blague"

print("Bot lancé ! Écris-moi un truc. Tape 'bye' pour quitter.")
while True:
    user = input("Toi: ")
    reponse = repondre(user)
    print("Bot:", reponse)
    if "bye" in user.lower():
        break
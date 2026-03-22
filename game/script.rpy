# The script of the game goes in this file.
# No topo do script, fora de qualquer label:

image bg washroom  = "images/backgrounds/washroom.png"
image bg meetingRoom   = "images/backgrounds/meeting_room.png"


# Declare characters used by this game. The color argument colorizes the
# name of the character.

define bruna = Character("Bruna", color="#ca2aeb")
define laUrsa = Character("La Ursa", color="#eb2a2a")

label menu_options(atack, sceneAtack, escape, sceneScape):

    menu:
        "[atack]":
            jump expression sceneAtack

        "[escape]":
            jump expression sceneScape

# The game starts here.

label start:

    #scene 01 
    label sceneIntro:
    scene bg washroom with fade 

    show bruna sad at center
    # These display lines of dialogue.

    laUrsa "Essa é Bruna, uma mulher que, como muitas outras, um dia percebeu que passou por um relacionamento abusivo."
    laUrsa "Ao aceitar um caso de uma nova cliente, Bruna percebeu que a história do divórcio delas era semelhante e uma luzinha se acendeu."
    bruna "Meu ex era igualzinho..."
    laUrsa "Nesse momento ela percebeu que dividia com todas outras mulheres do mundo um sentimento estranho,"
    laUrsa "Carregando consigo a personificação de sua frustração com o mundo masculino em que vive."
    laUrsa "Apesar dessa entidade ter surgido de algo negativo, Bruna percebeu que aprecia sua presença e que ela pode ser, por vezes, uma força motivacional ou alívio cômico."
    laUrsa "E fez as pazes com sua Ursa interior, euzinhaaaaa."
    bruna "Vamos começar o dia..."
    
    #scene 02
    label sceneBusStop:
    scene bg washroom with dissolve

    show bruna angry at center

    # These display lines of dialogue.

    bruna "cena 2"
    laUrsa "texto 2"
    laUrsa "segunda frase da La Ursa."
    laUrsa "terceira frase, o jogador clica para avançar cada uma."

    call menu_options(
        "Ataque", "atackBusStop",
        "Evasão", "scapeBusStop"
    )
    return
   
label atackBusStop:
    bruna "Ataque de Bruna na parada de ônibus!"
    jump sceneChocolateAtack
label scapeBusStop:
    bruna "Evasão de Brunana parada de ônibus!"
    jump sceneChocolateScape

#scene 03
label sceneChocolateAtack:
    scene bg meetingRoom
    show bruna happy at left
    show bruna:
        zoom 1.2


    bruna "cena 3 atack"

    laUrsa "texto 3"

    hide bruna happy
    return

label sceneChocolateScape:
    scene bg meetingRoom

    show bruna happy:
        xpos 0.3 ypos 0.5

    # These display lines of dialogue.

    bruna "cena 3 scape"

    laUrsa "texto 3"

    hide bruna happy
    return

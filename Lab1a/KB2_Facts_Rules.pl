happy(asha).
listensToMusic(nabin).
listensToMusic(asha) :-
    happy(asha).
playsGuitar(asha) :-
    listensToMusic(asha).
playsGuitar(nabin) :-
    listensToMusic(nabin).

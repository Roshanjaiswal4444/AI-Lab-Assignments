happy(suman).
listensToMusic(asha).
listensToMusic(priya).
playsGuitar(asha) :-
    listensToMusic(asha),
    happy(asha).
playsGuitar(suman) :-
    listensToMusic(suman).
playsGuitar(suman) :-
    happy(suman).

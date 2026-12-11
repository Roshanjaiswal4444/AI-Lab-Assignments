registered(isha).
paidLabFee(isha).
facultyMember(karim).
labAssistant(suman).
canUseComputerLab(X) :-
    registered(X),
    paidLabFee(X).
canAccessServer(X) :-
    facultyMember(X).
canAccessServer(X) :-
    labAssistant(X).

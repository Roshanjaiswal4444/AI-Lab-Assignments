registered(mira).
completedSafetyTraining(mira).
completedSafetyTraining(abin).
canEnterLab(X) :-
    registered(X),
    completedSafetyTraining(X).
canBorrowEquipment(X) :-
    canEnterLab(X).

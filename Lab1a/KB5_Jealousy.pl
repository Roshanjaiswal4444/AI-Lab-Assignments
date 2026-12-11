admires(aarav,musician).
admires(suman,musician).
admires(riya,athlete).
admires(athlete,riya).
jealous(X,Y) :-
    admires(X,Z),
    admires(Y,Z),
    X \= Y.

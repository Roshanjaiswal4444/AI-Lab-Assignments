admires(asha,nabin).
admires(priya,nabin).
admires(riya,suman).
admires(suman,riya).
jealous(X,Y) :-
    admires(X,Z),
    admires(Y,Z),
    X \= Y.

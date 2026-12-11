parent(raj, aman).
parent(meena, aman).
parent(raj, kavya).
parent(meena, kavya).
parent(aman, rohit).
parent(neha, rohit).
parent(kavya, diya).
parent arun, diya).

male(raj).
male(aman).
male(rohit).
male(arun).
female(meena).
female(kavya).
female(neha).
female(diya).

married(raj, meena).
married(aman, neha).

father(X,Y) :-
    parent(X,Y),
    male(X).

mother(X,Y) :-
    parent(X,Y),
    female(X).

son(X,Y) :-
    parent(Y,X),
    male(X).

daughter(X,Y) :-
    parent(Y,X),
    female(X).

sibling(X,Y) :-
    parent(Z,X),
    parent(Z,Y),
    X \= Y.

grandparent(X,Y) :-
    parent(X,Z),
    parent(Z,Y).

grandfather(X,Y) :-
    grandparent(X,Y),
    male(X).

grandmother(X,Y) :-
    grandparent(X,Y),
    female(X).

spouse(X,Y) :-
    married(X,Y).
spouse(X,Y) :-
    married(Y,X).

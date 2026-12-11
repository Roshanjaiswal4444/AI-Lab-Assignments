parent(suresh, anil).
parent(mina, anil).
parent(suresh, kavita).
parent(mina, kavita).
parent(anil, kabir).
parent(lata, kabir).
parent(kavita, samira).
parent(mahesh, samira).

male(suresh).
male(anil).
male(kabir).
male(mahesh).
female(mina).
female(lata).
female(kavita).
female(samira).

married(suresh, mina).
married(anil, lata).
married(kavita, mahesh).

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
    parent(P,X),
    parent(P,Y),
    X \= Y.

cousin(X,Y) :-
    parent(P,X),
    sibling(P,S),
    parent(S,Y),
    X \= Y.

grandparent(X,Y) :-
    parent(X,P),
    parent(P,Y).

grandfather(X,Y) :-
    grandparent(X,Y),
    male(X).

grandmother(X,Y) :-
    grandparent(X,Y),
    female(X).

uncle(X,Y) :-
    male(X),
    sibling(X,P),
    parent(P,Y).

aunt(X,Y) :-
    female(X),
    sibling(X,P),
    parent(P,Y).

spouse(X,Y) :-
    married(X,Y).
spouse(X,Y) :-
    married(Y,X).

father_in_law(X,Y) :-
    male(X),
    parent(X,C),
    spouse(C,Y).

mother_in_law(X,Y) :-
    female(X),
    parent(X,C),
    spouse(C,Y).

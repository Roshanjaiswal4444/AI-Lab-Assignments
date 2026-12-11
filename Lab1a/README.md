KB1
1 ?- student(asha).
true.

2 ?- female(priya).
true.

3 ?- playsFootball(nabin).
true.

4 ?- collegeProgram.
true.

5 ?- teacher(asha).
false.


KB2
1 ?- happy(asha).
true.

2 ?- listensToMusic(asha).
true.

3 ?- playsGuitar(asha).
true.

4 ?- playsGuitar(nabin).
true.

5 ?- playsGuitar(riya).
false.


KB3
1 ?- happy(suman).
true.

2 ?- listensToMusic(suman).
false.

3 ?- playsGuitar(asha).
false.

4 ?- playsGuitar(suman).
true.


KB4
1 ?- female(X).
X = asha ;
X = priya ;
X = riya.

2 ?- admires(nabin,X).
X = asha ;
X = priya.

3 ?- admires(X,riya).
X = suman.


KB5
1 ?- jealous(asha,priya).
true.

2 ?- jealous(asha,riya).
false.

3 ?- jealous(X,priya).
X = asha.

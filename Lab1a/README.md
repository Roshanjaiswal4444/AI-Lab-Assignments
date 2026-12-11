KB1
1 ?- student(isha).
true.

2 ?- instructor(meera).
true.

3 ?- playsChess(karan).
true.

4 ?- female(karan).
false.

5 ?- attendsWorkshop(isha).
true.


KB2
1 ?- registered(mira).
true.

2 ?- canEnterLab(mira).
true.

3 ?- canBorrowEquipment(mira).
true.

4 ?- canEnterLab(abin).
false.

5 ?- canBorrowEquipment(abin).
false.


KB3
1 ?- canUseComputerLab(isha).
true.

2 ?- canUseComputerLab(karim).
false.

3 ?- canAccessServer(karim).
true.

4 ?- canAccessServer(suman).
true.

5 ?- canAccessServer(isha).
false.


KB4
1 ?- usesLanguage(asha,X).
X = python ;
X = java.

2 ?- usesLanguage(X,python).
X = asha ;
X = mira.

3 ?- ownsDevice(rohan,X).
X = tablet.

4 ?- usesLanguage(mira,java).
false.


KB5
1 ?- jealous(aarav,suman).
true.

2 ?- jealous(suman,aarav).
true.

3 ?- jealous(aarav,riya).
false.

4 ?- jealous(X,suman).
X = aarav.

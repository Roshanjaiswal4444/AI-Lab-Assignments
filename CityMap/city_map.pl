% Direct road connections in Kathmandu Valley
connected(kathmandu, chabahil).
connected(kathmandu, koteshwor).
connected(chabahil, boudha).
connected(boudha, jorpati).
connected(jorpati, gokarneshwor).
connected(koteshwor, thimi).
connected(thimi, bhaktapur).
connected(koteshwor, patan).
connected(patan, satdobato).
connected(satdobato, godawari).

% Roads can be used in both directions.
road(X, Y) :- connected(X, Y).
road(X, Y) :- connected(Y, X).

% Find a route without visiting a place more than once.
path(Start, Destination, Path) :-
    travel(Start, Destination, [Start], ReversePath),
    reverse(ReversePath, Path).

travel(Destination, Destination, Visited, Visited).
travel(Current, Destination, Visited, Path) :-
    road(Current, Next),
    \+ member(Next, Visited),
    travel(Next, Destination, [Next|Visited], Path).

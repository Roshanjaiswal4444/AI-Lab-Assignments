% Road connections between some cities.
road(kathmandu, bhaktapur).
road(kathmandu, lalitpur).
road(bhaktapur, dhulikhel).
road(lalitpur, kirtipur).
road(kirtipur, thankot).
road(dhulikhel, banepa).
road(banepa, panchkhal).
road(thankot, naubise).

% Roads can be travelled in both directions.
connected(X, Y) :- road(X, Y).
connected(X, Y) :- road(Y, X).

% Find a route without visiting the same city twice.
route(Start, Destination, Path) :-
    travel(Start, Destination, [Start], ReversePath),
    reverse(ReversePath, Path).

travel(Destination, Destination, Visited, Visited).
travel(Current, Destination, Visited, Path) :-
    connected(Current, Next),
    \+ member(Next, Visited),
    travel(Next, Destination, [Next|Visited], Path).

% Direct road links in the Kathmandu Valley map.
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

% A road can be travelled in either direction.
road(Place1, Place2) :- connected(Place1, Place2).
road(Place1, Place2) :- connected(Place2, Place1).

% Find a route and keep track of places already visited.
path(Start, Destination, Route) :-
    find_route(Start, Destination, [Start], BackwardRoute),
    reverse(BackwardRoute, Route).

find_route(Place, Place, Visited, Visited).
find_route(Current, Destination, Visited, Route) :-
    road(Current, Next),
    \+ member(Next, Visited),
    find_route(Next, Destination, [Next|Visited], Route).

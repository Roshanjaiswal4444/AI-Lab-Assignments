# City Map

This exercise represents places in the Kathmandu Valley as points in a graph. The connected/2 facts store direct roads between places. The road/2 rule makes each connection usable in both directions, and path/3 searches for a route without visiting a place twice.

## Run in SWI-Prolog

Open a terminal in this folder and start SWI-Prolog:

    swipl

At the Prolog prompt, load the program and try these queries:

    [city_map].
    connected(kathmandu, chabahil).
    road(chabahil, kathmandu).
    path(kathmandu, godawari, Route).

A possible result for the last query is:

    Route = [kathmandu, koteshwor, patan, satdobato, godawari].

Press the semicolon key when Prolog offers another answer to search for a different route.

## Graph files

![Kathmandu Valley road map](City_Map_Graph.svg)

- City_Map_Graph is a text view of the road links.
- City_Map_Graph.dot is the same graph in Graphviz format. It can be rendered with:

      dot -Tsvg City_Map_Graph.dot -o City_Map_Graph.svg

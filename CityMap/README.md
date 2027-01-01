# Kathmandu Valley City Map

This Prolog program represents places as nodes and direct roads as connections. The roads can be used in both directions, and the path rule finds a route without visiting the same place again.

## Run

Open SWI-Prolog and load the file:

```prolog
[city_map].
```

Try these queries:

```prolog
connected(kathmandu, chabahil).
road(chabahil, kathmandu).
path(kathmandu, godawari, Route).
```

The file `City_Map_Graph` shows the same road connections in a simple text diagram.

# City Map

This folder contains a small Prolog program that stores road connections between cities and finds a route between two places.

## Run

1. Open SWI-Prolog.
2. Load the file:

   `[city_map].`

3. Try a query:

   `route(kathmandu, panchkhal, Path).`

The route is returned in the `Path` variable. The program treats each road as a two-way connection and avoids visiting a city more than once.

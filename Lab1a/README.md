# Lab 1a - Knowledge Bases in Prolog

Each file demonstrates one knowledge-base concept. Load one file at a time in SWI-Prolog.

## KB1 - Facts

Load:

```prolog
?- ['Lab1a/KB1_Facts.pl'].
```

Try these queries:

| Query | Expected result |
|---|---|
| `student(asha).` | `true.` |
| `female(priya).` | `true.` |
| `playsFootball(nabin).` | `true.` |
| `collegeProgram.` | `true.` |
| `teacher(asha).` | `false.` |

A fact states information that is directly stored in the knowledge base.

## KB2 - Facts and Rules

Load:

```prolog
?- ['Lab1a/KB2_Facts_Rules.pl'].
```

Try:

| Query | Expected result |
|---|---|
| `happy(asha).` | `true.` |
| `listensToMusic(asha).` | `true.` |
| `playsGuitar(asha).` | `true.` |
| `playsGuitar(nabin).` | `true.` |
| `playsGuitar(riya).` | `false.` |

A rule derives new information from facts or other rules. Here, a person plays guitar if they listen to music.

## KB3 - Conjunction and Disjunction

Load:

```prolog
?- ['Lab1a/KB3_Conjunction_Disjunction.pl'].
```

Try:

| Query | Expected result |
|---|---|
| `happy(suman).` | `true.` |
| `playsGuitar(asha).` | `false.` |
| `playsGuitar(suman).` | `true.` |

The rule for Asha uses conjunction: both conditions must be true. The two rules for Suman demonstrate disjunction: either condition can make the goal true.

## KB4 - Variables and Unification

Load:

```prolog
?- ['Lab1a/KB4_Variables_Unification.pl'].
```

Try:

| Query | Expected result |
|---|---|
| `female(X).` | `X = asha ; X = priya ; X = riya.` |
| `admires(nabin, X).` | `X = asha ; X = priya.` |
| `admires(X, riya).` | `X = suman.` |

A variable begins with a capital letter. Prolog unifies a variable with values that satisfy the query.

## KB5 - Variables in Rules and Jealousy Relationship

Load:

```prolog
?- ['Lab1a/KB5_Jealousy.pl'].
```

Try:

| Query | Expected result |
|---|---|
| `jealous(asha, priya).` | `true.` |
| `jealous(asha, riya).` | `false.` |
| `jealous(X, priya).` | `X = asha.` |

The rule says that two different people are jealous of each other when they both admire the same person. The variables `X`, `Y`, and `Z` allow the rule to work with different people.

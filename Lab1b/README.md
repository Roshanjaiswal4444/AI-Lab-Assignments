# Lab 1b - Family Tree

This program represents a small family using facts and rules.

## Load the program

```prolog
?- ['Lab1b/family_tree.pl'].
```

## Example queries

| Query | Expected result |
|---|---|
| `parent(raj, aman).` | `true.` |
| `father(raj, aman).` | `true.` |
| `mother(meena, kavya).` | `true.` |
| `son(aman, meena).` | `true.` |
| `daughter(kavya, raj).` | `true.` |
| `sibling(aman, kavya).` | `true.` |
| `grandparent(raj, rohit).` | `true.` |
| `grandfather(raj, rohit).` | `true.` |
| `grandmother(meena, rohit).` | `true.` |
| `spouse(raj, meena).` | `true.` |
| `spouse(meena, raj).` | `true.` |

## Finding answers with variables

Use a capital letter for a variable.

- `parent(raj, X).` finds Raj's children.
- `mother(X, rohit).` finds Rohit's mother.
- `sibling(X, kavya).` finds Kavya's sibling.
- `grandparent(X, diya).` finds Diya's grandparents.

Press `;` in SWI-Prolog to see another answer when one is available.

## Concepts used

- Facts describe parent, gender, and marriage relationships.
- Rules derive relationships such as father, mother, sibling, and grandparent.
- Variables allow one rule to work with different family members.
- The spouse rule checks the marriage fact in either direction.

Graph Search and Routing are intentionally not included yet because these topics have not been covered in class.

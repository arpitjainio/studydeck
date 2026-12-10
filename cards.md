Q: Why is `def f(x, items=[])` dangerous?
A: The default list is created ONCE at definition and shared across all calls; use `None` + create inside, or `field(default_factory=...)` in dataclasses.

Q: Rebinding vs mutating a list — difference?
A: Rebinding moves a name to a new object; mutating changes the existing object in place, visible through every alias.

Q: What does `default_factory` do in `dataclass.field`?
A: Calls the given callable to produce a fresh default value per instance, avoiding shared mutable defaults.

Q: `is` vs `==`?
A: `is` = same object (identity); `==` = equal value (equality).

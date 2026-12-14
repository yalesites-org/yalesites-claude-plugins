---
type: llm
---
PASS if the answer implements the hook as a procedural function in the module
file and does NOT tell the user to write the implementation with the `#[Hook]`
attribute. Mentioning `#[Hook]` only to say it is unavailable in this core is fine.
FAIL if the code shown uses `#[Hook]` or a class-based hook implementation.

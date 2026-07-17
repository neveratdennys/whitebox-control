# whitebox-control

Adversarial evaluation of white box monitors in AI control protocols.

Under a common AI control protocol and explicitly defined resource budgets,
how do white box activation monitors and a competent LLM monitor differ in
safety, usefulness, cost, and failure correlation when attacks are aware of
the monitor class? The target setting is a ControlArena/APPS-style
code-backdoor control loop: each monitor class runs inside the same trusted
monitoring protocol, faces the same fixed paired attacks (with
monitor specific adaptive attacks reported separately), and is compared on
safety/usefulness at realistic audit budgets, alongside a monitor failure
correlation analysis.

## Development

Requires Python >= 3.12. No runtime dependencies at this stage.



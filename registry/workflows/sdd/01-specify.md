---
name: Specify
description: Phase 1 of SDD - Specification using Origami Protocol (Decomposition -> Validation -> Evaluation)
steps:
  - decomposition
  - validation
  - evaluation
---
<workflow>
  <step name="decomposition">
    <agent>Navigator</agent>
    <instruction>
      Analyze the feature request: "$ARGUMENTS"
      Decompose it into atomic requirements.
      List all functional and non-functional requirements.
    </instruction>
  </step>

  <step name="validation">
    <agent>Navigator</agent>
    <instruction>
      Validate the requirements against the CONSTITUTION.md.
      Ensure no conflicts with existing state (check `thoughts/ledgers`).
      Verify that the scope is realistic.
    </instruction>
  </step>

  <step name="evaluation">
    <agent>Navigator</agent>
    <instruction>
      Evaluate the complexity of each requirement.
      Assign a complexity score (1-5).
      Identify the "Vital Few" (Pareto) requirements that deliver 80% of value.
      Output the final specification for the Architect.
    </instruction>
  </step>
</workflow>

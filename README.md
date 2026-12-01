# EXPERIMENT 05 — Prompt Chaining for Engineering Problem-Solving

<p align="center">
  <img src="https://img.shields.io/badge/EXPERIMENT-05-2563EB?style=for-the-badge" alt="Experiment 05"/>
  <img src="https://img.shields.io/badge/DOMAIN-SMART%20PUBLIC%20TRANSPORT-0F766E?style=for-the-badge" alt="Smart public transport"/>
  <img src="https://img.shields.io/badge/FOCUS-PROMPT%20CHAINING-7C3AED?style=for-the-badge" alt="Prompt chaining"/>
</p>

<p align="center">
  **Engineering project:** SmartBus — Demand-Aware Bus Dispatch Decision Support<br/>
  Problem → Requirements → Architecture → Algorithm → Flowchart → Python Code → Testing → Documentation
</p>

## 1. Aim

To solve an engineering problem from a mini project or final-year project by dividing it into smaller stages and using a sequence of connected prompts. This experiment demonstrates prompt chaining and evaluates how structured prompts can improve the quality, accuracy, depth and usefulness of AI-assisted engineering work.

## 2. Selected Engineering Project

**Project title:** SmartBus — Demand-Aware Bus Dispatch Decision Support System  
**Domain:** Public transportation / smart city systems

**Scenario:** Help a transport control-room officer identify routes where additional bus capacity may need review by analysing passenger requests, waiting passenger count, current bus occupancy and bus capacity.

This is a decision-support prototype. It does not automatically dispatch a real bus, replace an existing timetable or connect to live MTC/GPS systems. A transport officer must review and approve any real-world action.

## 3. Problem Statement

Public transport demand can change during the day. A bus may become crowded while passengers continue waiting at a stop. If control-room staff do not receive a clear summary of waiting demand and current occupancy, it may be difficult to identify where additional capacity should be considered.

The proposed SmartBus prototype uses supplied passenger-demand and bus-occupancy data to calculate a transparent priority score and recommend whether an officer should review the need for additional service.

### Proposed solution

Create a small decision-support module that accepts route-level demand information, calculates occupancy percentage and a priority score, and returns a recommendation with a reason for the officer to review.

## 4. Objectives

1. Convert a broad engineering problem into smaller, manageable tasks.
2. Design a connected prompt chain for each development stage.
3. Produce functional requirements and a high-level architecture.
4. Develop a transparent algorithm and flowchart.
5. Generate a simple Python prototype from the design.
6. Test normal, high-demand and invalid-input cases.
7. Document limitations, assumptions and future improvements.
8. Compare naïve and improved prompts using a consistent evaluation rubric.

## 5. Prompt Chaining — Concept

Prompt chaining is a technique in which the output of one prompt becomes the input or context for the next prompt. Instead of asking an AI tool to complete a large project in one instruction, the task is divided into smaller stages. Each stage should check and refine the previous stage before continuing.

## 6. Prompt Chain Workflow

~~~mermaid
flowchart TD
 A["1. Problem definition"] --> B["2. Requirement analysis"]
 B --> C["3. System architecture"]
 C --> D["4. Algorithm design"]
 D --> E["5. Flowchart"]
 E --> F["6. Python prototype"]
 F --> G["7. Testing and validation"]
 G --> H["8. Technical documentation"]
 H --> I["Final review and refinement"]
 G -->|Defects found| F
~~~

**Chain rule:** Do not move to the next stage until the current stage has been reviewed. If testing finds a defect, return to the code or design stage and update the affected artefact.

## 7. Base Prompt (Naïve Prompt)

> Design an AI-based smart bus system that helps reduce crowding and improve public transportation.

This baseline prompt does not define input data, system boundaries, user roles, decision logic, safety constraints or expected output format. The AI may return a broad idea instead of an implementable design.

## 8. Improved Prompt Chain

Use the following prompts sequentially in the same AI conversation. After each stage, review the output and paste the approved result into the next prompt where indicated.

### Prompt 1 — Problem Definition
**Technique:** Context-rich / role prompting

~~~text
Act as a systems analyst for a public transportation engineering project.

Project: SmartBus — Demand-Aware Bus Dispatch Decision Support.

A transport control-room officer needs help identifying routes where
waiting passengers and current bus occupancy suggest that additional
capacity may need review.

Define:
1. The problem in clear engineering terms.
2. Target users and stakeholders.
3. Inputs available to the prototype.
4. Expected outputs.
5. Project scope and exclusions.
6. Assumptions and risks.

Constraints:
- This is a decision-support tool, not an automatic dispatch system.
- Do not claim access to live GPS, ticketing or passenger-counter data.
- Use synthetic sample data for the prototype.
- Keep the explanation suitable for an undergraduate project.

Return a structured problem definition.
~~~

**Stage output:** A control-room decision-support prototype that analyses route-level waiting passenger count, bus occupancy and capacity to highlight routes that may require officer review. It uses supplied or simulated data and does not dispatch vehicles.

### Prompt 2 — Requirement Analysis
**Technique:** Structured-output / constraint-based prompting

~~~text
Continue from the approved SmartBus problem definition below:
[Paste the reviewed output from Prompt 1]

Prepare a requirement specification containing:
1. Functional requirements with IDs (FR-01, FR-02...).
2. Non-functional requirements (NFR-01, NFR-02...).
3. Input data fields with type and example.
4. Output fields with type and example.
5. Validation rules.
6. User roles and permissions.
7. Acceptance criteria.

Separate requirements from optional future features.
Do not add live integrations that are not part of this prototype.
Return Markdown tables.
~~~

**Stage output — requirements summary:**

| ID | Requirement | Acceptance condition |
|---|---|---|
| FR-01 | Accept route ID and passenger demand | Valid route identifier is present |
| FR-02 | Accept waiting passenger count | Count is a non-negative integer |
| FR-03 | Accept bus occupancy and capacity | Capacity is positive; occupancy is between zero and capacity |
| FR-04 | Calculate occupancy percentage | Result matches occupancy / capacity × 100 |
| FR-05 | Calculate priority score | Score is reproducible from documented inputs |
| FR-06 | Produce an officer-review recommendation | Recommendation includes a reason |
| NFR-01 | Explainability | Display score factors and decision reason |
| NFR-02 | Input safety | Reject invalid or impossible values |
| NFR-03 | Human oversight | Never issue an automatic dispatch command |

### Prompt 3 — System Architecture
**Technique:** Step-by-step decomposition

~~~text
Using the approved SmartBus requirements below:
[Paste the reviewed output from Prompt 2]

Design a simple modular architecture for an undergraduate Python prototype.

Include:
1. Input/data layer.
2. Validation layer.
3. Demand analysis module.
4. Priority calculation module.
5. Recommendation module.
6. Officer review/output layer.
7. Data flow between modules.
8. Suggested folder structure.

For each module, state its responsibility and input/output.
Do not claim that a database, mobile app, GPS device or live API already exists.
~~~

**Stage output — architecture:**

~~~mermaid
flowchart LR
 A["Synthetic route data"] --> B["Input validation"]
 B --> C["Demand analysis"]
 C --> D["Priority calculation"]
 D --> E["Recommendation engine"]
 E --> F["Officer review"]
 F --> G["Approve / reject / request more data"]
~~~

| Module | Responsibility |
|---|---|
| Input layer | Receives route, waiting count, occupancy and capacity |
| Validation | Checks types and allowed ranges |
| Demand analysis | Calculates occupancy percentage |
| Priority calculation | Calculates a documented score |
| Recommendation | Produces a review suggestion and reason |
| Officer review | Human decision; no automatic dispatch |

### Prompt 4 — Algorithm Design
**Technique:** Reasoning / decomposition prompting

~~~text
Based on the approved SmartBus architecture and requirements:
[Paste the reviewed outputs from Prompts 2 and 3]

Design a deterministic algorithm for a prototype.

Inputs:
- route_id
- waiting_passengers
- current_occupancy
- bus_capacity

Use these transparent rules:
- occupancy_percent = current_occupancy / bus_capacity * 100
- waiting_pressure = min(waiting_passengers / 40, 1) * 100
- priority_score = 0.6 * occupancy_percent + 0.4 * waiting_pressure
- Recommend OFFICER_REVIEW when priority_score >= 70
- Otherwise recommend NORMAL_MONITORING

Validate that:
- counts are non-negative integers
- bus_capacity is greater than zero
- current_occupancy does not exceed bus_capacity
- route_id is not blank

Explain each step, formula, threshold and limitation.
Do not describe the threshold as scientifically validated.
~~~

**Stage output — algorithm:**

1. Read route ID, waiting passengers, current occupancy and bus capacity.
2. Validate that route ID is present and numeric values are valid.
3. Calculate occupancy percentage.
4. Calculate waiting pressure, capped at 100.
5. Calculate priority score using the specified weighted formula.
6. If the score is at least 70, return OFFICER_REVIEW.
7. Otherwise return NORMAL_MONITORING.
8. Return the score, occupancy percentage and a human-readable reason.

**Prototype formula:** priority score = 0.6 × occupancy percentage + 0.4 × waiting pressure. The weights and threshold are demonstration assumptions, not calibrated transport-planning standards.

### Prompt 5 — Flowchart Generation
**Technique:** Format-specific prompting

~~~text
Convert the approved SmartBus algorithm into a clear flowchart.

Show:
Start -> Read inputs -> Validate inputs -> Invalid?
If invalid, show error and stop.
If valid, calculate occupancy percentage and waiting pressure.
Calculate priority score.
Is score >= 70?
Yes -> Officer review recommended.
No -> Normal monitoring.
Display result -> End.

Use standard flowchart decisions and do not add steps
that are absent from the approved algorithm.
Return Mermaid flowchart syntax.
~~~

**Stage output — algorithm flowchart:**

~~~mermaid
flowchart TD
 A([Start]) --> B[/Read route and passenger data/]
 B --> C{Inputs valid?}
 C -->|No| D["Return validation error"]
 D --> Z([End])
 C -->|Yes| E["Calculate occupancy percentage"]
 E --> F["Calculate waiting pressure"]
 F --> G["Calculate priority score"]
 G --> H{Score >= 70?}
 H -->|Yes| I["Officer review recommended"]
 H -->|No| J["Normal monitoring"]
 I --> K["Display score and reason"]
 J --> K
 K --> Z
~~~

### Prompt 6 — Python Code Generation
**Technique:** Code-generation prompting with explicit constraints

~~~text
Act as a Python developer.

Implement the approved SmartBus algorithm from Prompt 4.

Requirements:
- Use Python 3.
- Create a function named analyse_route().
- Inputs: route_id, waiting_passengers, current_occupancy, bus_capacity.
- Validate all input rules from the algorithm.
- Calculate occupancy percentage, waiting pressure and priority score.
- Return a dictionary containing calculations, recommendation and reason.
- Do not use external packages.
- Do not connect to live transport systems.
- Include a small runnable example.
- Keep code readable and add useful comments.

Do not change the approved formula or threshold.
~~~

**Stage output:** The runnable prototype is saved at [src/smartbus_optimizer.py](src/smartbus_optimizer.py).

### Prompt 7 — Testing and Validation
**Technique:** Test-case generation / verification prompting

~~~text
Review the SmartBus Python prototype and approved requirements.

Create tests for:
1. Low waiting demand and low occupancy.
2. High occupancy.
3. High waiting passenger count.
4. Score exactly at the decision threshold.
5. Empty route ID.
6. Negative waiting count.
7. Occupancy greater than bus capacity.
8. Zero bus capacity.
9. Decimal or text values where integers are required.

For each case, specify input, expected behaviour and reason.
Then compare expected behaviour with actual program output.
Do not claim a test passed unless it has been executed.
~~~

**Stage output:** Test cases are saved in [tests/test_smartbus_optimizer.py](tests/test_smartbus_optimizer.py). Run them locally using the command in Section 10.

### Prompt 8 — Documentation
**Technique:** Documentation-generation prompting

~~~text
Prepare undergraduate project documentation for SmartBus
using the approved outputs from the previous prompt chain.

Include:
1. Abstract
2. Problem statement
3. Objectives
4. Scope and limitations
5. Functional and non-functional requirements
6. System architecture
7. Algorithm and flowchart
8. Python implementation overview
9. Test cases and actual test results
10. Conclusion and future enhancements

Use only the project artefacts and executed test results supplied.
Do not invent deployment, real-time integration, accuracy metrics,
user studies or successful field trials.
Write in clear academic English.
~~~

**Stage output:** This README provides the experiment documentation. Additional design notes are in [docs/architecture.md](docs/architecture.md) and [docs/testing.md](docs/testing.md).

## 9. Python Prototype

The prototype uses synthetic route data.

| Field | Example value |
|---|---:|
| Route ID | R12 |
| Waiting passengers | 35 |
| Current occupancy | 42 |
| Bus capacity | 50 |

**Expected calculation:**
- Occupancy percentage = 42 / 50 × 100 = 84%
- Waiting pressure = min(35 / 40, 1) × 100 = 87.5%
- Priority score = 0.6 × 84 + 0.4 × 87.5 = **85.4**
- Recommendation = **OFFICER_REVIEW**

This is a calculation from the prototype formula, not a real-world dispatch decision.

### Run the prototype

~~~bash
python src/smartbus_optimizer.py
~~~

### Run the tests

~~~bash
python -m unittest discover -s tests -v
~~~

## 10. Prompt Comparison Experiment

The original experiment asks students to compare a naïve prompt with improved prompts and analyse quality, accuracy and depth. Use the same engineering problem and same AI tool for a fair comparison.

### Comparison method

1. Start a fresh conversation in the selected AI tool.
2. Submit the base prompt from Section 7 and save the complete output.
3. Submit each improved prompt from Section 8 in a separate fresh conversation, or preserve the chain context when testing prompt chaining.
4. Record the tool name, date, prompt and unedited response.
5. Score each response using the same rubric.
6. Compare the naïve prompt with the final chained result.

### Data collection table

| Run | Prompt version | Quality (1–5) | Accuracy (1–5) | Depth (1–5) | Feasibility (1–5) | Evidence / observation |
|---|---|---:|---:|---:|---:|---|
| 1 | Naïve base prompt | Not tested | Not tested | Not tested | Not tested | Capture actual AI response |
| 2 | Problem + requirements | Not tested | Not tested | Not tested | Not tested | Capture actual AI response |
| 3 | Architecture + algorithm | Not tested | Not tested | Not tested | Not tested | Capture actual AI response |
| 4 | Full prompt chain | Not tested | Not tested | Not tested | Not tested | Capture actual AI response |
| 5 | Refined final prompt | Not tested | Not tested | Not tested | Not tested | Capture actual AI response |

These are empirical AI-tool measurements. No fabricated scores or AI outputs are presented as if they were actually collected. Fill them after running the prompts in your chosen AI tool.

### Evaluation rubric

| Score | Interpretation |
|---:|---|
| 1 | Incorrect, irrelevant or unusable |
| 2 | Major gaps; requires substantial correction |
| 3 | Partly correct; important details are missing |
| 4 | Mostly correct, useful and sufficiently detailed |
| 5 | Correct, complete, well-justified and usable for the stated prototype |

For feasibility, check whether the solution can be implemented with the stated tools, time and data. For accuracy, compare formulas and requirements against the approved project specification.

## 11. Engineering Validation

- Formula calculations match hand calculations.
- Invalid inputs are rejected with clear errors.
- The same input always produces the same output.
- The recommendation includes an explanation.
- The threshold and weights are labelled as prototype assumptions.
- No live data, hardware integration or field deployment is claimed.
- A human officer remains responsible for any operational decision.

### Prototype limitations

- Uses synthetic, manually supplied data.
- Does not predict future passenger demand.
- Does not optimise bus schedules or vehicle routes.
- Does not connect to GPS, automatic passenger counters or a live MTC database.
- Priority weights and threshold require calibration with real operational data before practical use.

## 12. Observations and Analysis

Expected learning outcomes from this prompt-chain design:

1. A broad prompt may produce a high-level concept but omit implementable requirements.
2. Requirement-focused prompts make inputs, outputs and validation rules explicit.
3. Architecture and algorithm prompts turn requirements into a traceable design.
4. Code-generation prompts are more constrained when they use an approved algorithm.
5. Testing prompts help identify invalid inputs and boundary conditions.
6. Documentation prompts consolidate the project when they use verified artefacts and actual test results.

**Actual observation:** Complete this subsection after comparing saved AI responses. Mention specific differences from collected outputs rather than assuming every improved prompt performs better.

## 13. Final Selected Prompt

~~~text
Act as a systems engineer and Python developer assisting with
an undergraduate SmartBus demand-analysis prototype.

Problem:
Help a transport officer identify routes that may need review
for additional bus capacity using waiting passengers,
current bus occupancy and bus capacity.

Work through these stages in order:
1. Define the problem and scope.
2. List functional and non-functional requirements.
3. Design a modular architecture.
4. Define input validation and a deterministic algorithm.
5. Produce a Mermaid flowchart.
6. Implement the approved algorithm in Python 3.
7. Create and execute unit tests for normal, boundary and
   invalid inputs.
8. Prepare technical documentation.

Prototype rules:
occupancy_percent = current_occupancy / bus_capacity * 100
waiting_pressure = min(waiting_passengers / 40, 1) * 100
priority_score = 0.6 * occupancy_percent + 0.4 * waiting_pressure

If priority_score >= 70, recommend OFFICER_REVIEW.
Otherwise recommend NORMAL_MONITORING.

Constraints:
- Use synthetic data only.
- Do not claim live GPS, ticketing or passenger-counter access.
- Do not dispatch a real bus or replace a timetable.
- Keep the officer as the final decision-maker.
- Explain assumptions and limitations.
- Do not claim tests passed until they have been run.
- Keep every stage consistent with the previously approved stage.
- If a later stage reveals a design error, identify the affected
  earlier stage and propose a correction.

Return each stage with a heading and review checklist.
~~~

## 14. Conclusion

This experiment demonstrates prompt chaining through the SmartBus engineering scenario. A broad public-transport problem is decomposed into problem definition, requirements, architecture, algorithm, flowchart, Python implementation, testing and documentation. Each prompt uses the reviewed output of the previous stage, creating a traceable workflow from problem understanding to a testable prototype. The experiment also highlights the need to validate AI-generated engineering artefacts instead of accepting them without verification.

## 15. Result

A connected prompt chain was designed for the SmartBus demand-analysis prototype. The repository includes stage-wise prompts, a defined algorithm, a Mermaid flowchart, Python source code, unit tests and documentation. The AI-tool comparison table is prepared for actual response collection and scoring.

---

<p align="center">**EXPERIMENT 05 · PROMPT CHAINING · ENGINEERING PROBLEM-SOLVING**</p>

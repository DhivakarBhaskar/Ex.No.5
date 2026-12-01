# EXPERIMENT 05 — Prompt Chaining for Engineering Problem-Solving

<p align="center">
  <img src="https://img.shields.io/badge/EXPERIMENT-05-2563EB?style=for-the-badge" alt="Experiment 05"/>
  <img src="https://img.shields.io/badge/DOMAIN-SMART%20TRAFFIC-0F766E?style=for-the-badge" alt="Smart traffic"/>
  <img src="https://img.shields.io/badge/FOCUS-PROMPT%20CHAINING-7C3AED?style=for-the-badge" alt="Prompt chaining"/>
</p>

<p align="center">
  **Mini project:** AI-Assisted Smart Traffic Signal Timing Simulator<br/>
  Problem → Requirements → Architecture → Algorithm → Flowchart → Python Code → Testing → Documentation
</p>

## 1. Aim

To solve an engineering problem from a mini project or final-year project through multiple connected prompts. This experiment demonstrates prompt chaining: the output of one prompt is reviewed and used as the input to the next prompt, taking a project from problem definition to a tested prototype and documentation.

## 2. Selected Engineering Problem

**Project title:** AI-Assisted Smart Traffic Signal Timing Simulator  
**Domain:** Intelligent transportation systems

**Scenario:** At a four-way road intersection, traffic queues may differ between North, South, East and West approaches. A fixed signal duration may not respond well to changing queue lengths. This mini-project develops a simple decision-support simulator that uses supplied vehicle counts to recommend which approach should receive the next green signal and for how long.

**Project boundary:** This is a classroom simulation using manually entered or synthetic vehicle counts. It is not connected to cameras, sensors, a city traffic-control network or real traffic lights. It must not control real road infrastructure.

## 3. Problem Statement

At a road intersection, vehicle queues can build up unevenly across different approaches. If every approach receives the same fixed green duration regardless of the number of waiting vehicles, some approaches may remain congested while another approach has little traffic.

The proposed prototype accepts the number of waiting vehicles on each approach, identifies the approach with the largest queue and calculates a suggested green duration using a transparent rule. The result is a simulation recommendation for learning and demonstration.

## 4. Objectives

1. Understand and define an engineering problem.
2. Convert the problem into functional and non-functional requirements.
3. Design a modular system architecture.
4. Develop a clear algorithm and flowchart.
5. Generate a Python prototype from the approved design.
6. Test normal, boundary and invalid inputs.
7. Document the implementation, test cases, assumptions and limitations.
8. Demonstrate how prompt chaining maintains continuity between development stages.

## 5. What Is Prompt Chaining?

Prompt chaining is a prompt engineering technique in which a complex task is divided into smaller tasks. The output of one prompt becomes the context or input for the next prompt.

Instead of asking an AI tool to design and code an entire system in one instruction, we guide it through connected stages. Each stage is reviewed before continuing. If a later stage exposes a mistake, the earlier design or requirement is corrected.

## 6. Prompt Chain Workflow

~~~mermaid
flowchart TD
 A["1. Problem definition"] --> B["2. Requirement analysis"]
 B --> C["3. System architecture"]
 C --> D["4. Algorithm design"]
 D --> E["5. Flowchart"]
 E --> F["6. Python implementation"]
 F --> G["7. Testing and validation"]
 G --> H["8. Documentation"]
 H --> I["Final review"]
 G -->|Defect found| D
~~~

**How to use the chain:** Run Prompt 1 first. Review its result. Paste the approved result into Prompt 2 where indicated. Continue this process through Prompt 8. Do not assume an AI-generated answer is correct without checking it.

## 7. Baseline Prompt

~~~text
Design a smart traffic signal system that reduces traffic congestion
at a four-way road intersection. Explain the system and provide
a simple implementation.
~~~

**Purpose:** This is the baseline for comparison. It is intentionally broad and does not specify inputs, constraints, calculation rules, output format or validation requirements.

## 8. Improved Prompt Chain

### Prompt 1 — Problem Definition
**Technique:** Role-based and context-rich prompting

~~~text
Act as an engineering analyst working on an undergraduate
intelligent transportation mini-project.

Project: AI-Assisted Smart Traffic Signal Timing Simulator.

Scenario:
A four-way intersection has North, South, East and West approaches.
The number of waiting vehicles can differ on each approach.
A traffic operator needs a simple simulator that recommends which
approach should receive the next green signal.

Define:
1. The engineering problem.
2. Stakeholders and intended users.
3. Inputs and expected outputs.
4. Project scope and exclusions.
5. Assumptions, risks and limitations.

Constraints:
- Use manually entered or synthetic vehicle counts.
- This is a simulator, not a real traffic-control system.
- Do not claim camera, sensor or live traffic integration.
- Write clearly for an undergraduate project.

Return a structured problem definition.
~~~

**Reviewed stage output:** Build a four-way intersection simulator. The input is the waiting-vehicle count for each approach. The output is the approach with the largest queue and a suggested green duration. The prototype does not operate real signals.

### Prompt 2 — Requirement Analysis
**Technique:** Structured-output and constraint-based prompting

~~~text
Continue from this approved problem definition:
[Paste the reviewed output from Prompt 1]

Prepare a requirements specification for the traffic signal simulator.

Include:
1. Functional requirements with IDs FR-01, FR-02...
2. Non-functional requirements with IDs NFR-01, NFR-02...
3. Input fields, data types and examples.
4. Output fields and examples.
5. Input validation rules.
6. Acceptance criteria.

The four approaches are North, South, East and West.
Vehicle counts must be whole numbers from 0 to 100.
Do not add live hardware or external integrations.
Return clear Markdown tables.
~~~

**Reviewed stage output — requirements:**

| ID | Requirement | Acceptance criteria |
|---|---|---|
| FR-01 | Accept vehicle counts for four approaches | Four values are provided |
| FR-02 | Validate counts | Each count is an integer from 0 to 100 |
| FR-03 | Identify the longest queue | Highest vehicle count is selected |
| FR-04 | Calculate green duration | Duration follows the approved formula |
| FR-05 | Explain recommendation | Output includes selected approach and reason |
| NFR-01 | Usability | Output is readable and clearly labelled |
| NFR-02 | Reliability | Invalid inputs are rejected |
| NFR-03 | Safety boundary | Prototype never controls physical traffic signals |

### Prompt 3 — System Architecture
**Technique:** Step-by-step decomposition

~~~text
Using the approved problem definition and requirements:
[Paste the reviewed outputs from Prompts 1 and 2]

Design a modular architecture for a small Python traffic signal simulator.

Include:
1. Input module.
2. Validation module.
3. Queue analysis module.
4. Green-time calculation module.
5. Recommendation/output module.
6. Data flow between modules.
7. Suggested project folder structure.

For each module, explain its responsibility, input and output.
Keep the design suitable for a beginner Python project.
Do not add sensors, cameras, databases or live integrations.
~~~

**Reviewed stage output — architecture:**

~~~mermaid
flowchart LR
 A["Vehicle count input"] --> B["Input validation"]
 B --> C["Queue analysis"]
 C --> D["Green-time calculation"]
 D --> E["Recommendation output"]
 E --> F["Simulation display"]
~~~

| Module | Responsibility |
|---|---|
| Input | Receives North, South, East and West vehicle counts |
| Validation | Checks integer type and allowed range |
| Queue analysis | Finds the approach with the largest queue |
| Timing | Calculates suggested green duration |
| Output | Displays approach, duration and explanation |

### Prompt 4 — Algorithm Design
**Technique:** Reasoning and decomposition prompting

~~~text
Based on the approved requirements and architecture:
[Paste the reviewed outputs from Prompts 2 and 3]

Design a deterministic algorithm for the traffic signal simulator.

Input:
- A mapping of North, South, East and West to waiting vehicle counts.

Rules:
1. Each count must be an integer from 0 to 100.
2. Select the approach with the highest vehicle count.
3. If multiple approaches have the same highest count,
   use this fixed tie order: North, South, East, West.
4. Suggested green duration in seconds:
   green_seconds = min(10 + 2 * highest_queue, 50)
5. If all counts are zero, select the first approach in the tie
   order and return the minimum 10-second duration.

Explain the steps, tie handling, formula and limitations.
Do not describe the result as a validated real-world traffic policy.
~~~

**Reviewed stage output — algorithm:**

1. Receive the four approach counts.
2. Confirm that all four approach names are present.
3. Validate that every count is an integer between 0 and 100.
4. Find the highest queue count.
5. Select the first approach with that count in the fixed order North, South, East, West.
6. Calculate green duration using min(10 + 2 × highest_queue, 50).
7. Return the selected approach, queue count, duration and explanation.

### Prompt 5 — Flowchart Generation
**Technique:** Format-specific prompting

~~~text
Convert the approved traffic simulator algorithm into a Mermaid
flowchart.

Include:
Start -> Read four vehicle counts -> Validate inputs.
If invalid, display an error and stop.
If valid, find the maximum queue.
Select the first matching approach in North, South, East, West order.
Calculate green_seconds = min(10 + 2 * maximum_queue, 50).
Display selected approach, queue count and green duration.
End.

Do not add functionality that is not in the approved algorithm.
Return only valid Mermaid flowchart syntax.
~~~

**Reviewed stage output — flowchart:**

~~~mermaid
flowchart TD
 A([Start]) --> B[/Read N S E W vehicle counts/]
 B --> C{"All counts valid?"}
 C -->|No| D["Display validation error"]
 D --> Z([End])
 C -->|Yes| E["Find maximum queue"]
 E --> F["Select first matching approach in tie order"]
 F --> G["Calculate min(10 + 2 x max queue, 50)"]
 G --> H["Display approach, queue and green duration"]
 H --> Z
~~~

### Prompt 6 — Python Code Generation
**Technique:** Code-generation prompting with explicit constraints

~~~text
Act as a Python developer.

Implement the approved traffic signal algorithm.

Requirements:
- Use Python 3 and no external packages.
- Create a function named recommend_signal(vehicle_counts).
- vehicle_counts is a dictionary with exactly these keys:
  North, South, East and West.
- Validate that all values are integers from 0 to 100.
- Reject missing or extra keys.
- Select the largest queue using tie order North, South, East, West.
- Calculate green_seconds = min(10 + 2 * highest_queue, 50).
- Return a dictionary with selected_approach, vehicle_count,
  green_seconds and reason.
- Include a runnable example.
- Do not connect to real traffic lights or external services.
- Do not change the approved algorithm.
~~~

**Reviewed stage output:** The runnable Python implementation is stored in [src/smart_traffic_controller.py](src/smart_traffic_controller.py).

### Prompt 7 — Testing and Validation
**Technique:** Test-case generation and verification prompting

~~~text
Review the approved requirements and Python implementation.

Prepare tests for:
1. One approach has the largest queue.
2. All four queues are equal.
3. All queues are zero.
4. Maximum queue reaches the 50-second cap.
5. A count is negative.
6. A count is greater than 100.
7. A count is a decimal.
8. An approach key is missing.
9. An unexpected approach key is supplied.

For every case, state input and expected behaviour.
Run the tests if execution is available.
Do not claim a test passed unless it was executed.
~~~

**Reviewed stage output:** Unit tests are stored in [tests/test_smart_traffic_controller.py](tests/test_smart_traffic_controller.py). The test guide is in [docs/testing.md](docs/testing.md).

### Prompt 8 — Documentation
**Technique:** Documentation-generation prompting

~~~text
Prepare undergraduate mini-project documentation using the
approved outputs from the previous seven stages.

Include:
1. Abstract.
2. Problem statement.
3. Aim and objectives.
4. Scope and limitations.
5. Functional and non-functional requirements.
6. System architecture.
7. Algorithm and flowchart.
8. Python implementation overview.
9. Test cases and actual test results.
10. Conclusion and future enhancements.

Use only the approved project details and verified test results.
Do not claim real-world deployment, live sensor integration,
traffic reduction percentages or field testing.
Write in clear academic English.
~~~

**Reviewed stage output:** This README and the supporting files document the design, implementation and testing plan.

## 9. Python Prototype — Sample Input and Output

**Sample input:**

| Approach | Waiting vehicles |
|---|---:|
| North | 12 |
| South | 25 |
| East | 8 |
| West | 16 |

**Calculation:**
- Highest queue = 25 vehicles.
- Selected approach = South.
- Green duration = min(10 + 2 × 25, 50) = 50 seconds.

**Expected output:**

~~~text
Selected approach : South
Waiting vehicles  : 25
Suggested green   : 50 seconds
Reason            : South has the largest waiting queue.
~~~

This is an illustrative calculation using the specified rule. It is not a live traffic measurement or a proven congestion-reduction result.

### Run the prototype

~~~bash
python src/smart_traffic_controller.py
~~~

### Run the unit tests

~~~bash
python -m unittest discover -s tests -v
~~~

## 10. Prompt Chaining Evaluation

### Comparison approach

To evaluate prompt chaining, compare the baseline prompt with the staged prompts using the same AI tool and the same project scenario.

1. Submit the baseline prompt in a fresh conversation.
2. Save its complete response.
3. Run the eight prompts sequentially, passing reviewed outputs forward.
4. Save the final architecture, algorithm, flowchart, code and documentation.
5. Compare the baseline and chained outputs using the rubric below.

### Evaluation rubric

| Score | Description |
|---:|---|
| 1 | Incorrect or not relevant |
| 2 | Major information missing |
| 3 | Partially correct; needs improvement |
| 4 | Mostly correct and useful |
| 5 | Complete, consistent and technically appropriate |

### Data collection table

| Evaluation criterion | Baseline prompt | Chained prompts |
|---|---|---|
| Problem clarity | Broad request; details may be missing | Problem and scope defined in Prompt 1 |
| Requirements | Not explicitly requested | FRs, NFRs and acceptance criteria in Prompt 2 |
| Architecture | Not explicitly requested | Modules and data flow in Prompt 3 |
| Algorithm | No fixed decision rule | Formula and tie rule in Prompt 4 |
| Implementation | May vary in structure | Python function constrained by Prompt 6 |
| Testing | Not specified | Normal, boundary and invalid cases in Prompt 7 |
| Documentation | General explanation | Structured project report in Prompt 8 |

**Interpretation:** The chained approach gives more control over scope and consistency because each stage has a defined deliverable. Record actual AI-tool responses and scores if your instructor requires measured cross-tool results; do not present illustrative comparisons as experimental measurements.

## 11. Validation and Limitations

### Validation checklist

- Four approach values are required.
- Only integer counts from 0 to 100 are accepted.
- Missing and unexpected keys are rejected.
- Ties follow the documented fixed order.
- Green duration never exceeds 50 seconds.
- The same input produces the same recommendation.
- The output explains why an approach was selected.

### Limitations

- Uses manually entered or synthetic counts.
- Does not use cameras, sensors or computer vision.
- Does not consider pedestrians, emergency vehicles, turning lanes or traffic rules.
- Does not model vehicle arrival rates or queue dissipation.
- Does not communicate with physical traffic lights.
- The timing formula is a simple educational rule, not an optimised or safety-certified traffic-control strategy.

### Future enhancements

- Add simulated sensor input.
- Create a graphical intersection dashboard.
- Visualise queue sizes using charts.
- Add pedestrian crossing phases and emergency-vehicle priority in a safe simulation.
- Explore machine-learning models using a properly collected and labelled dataset.

## 12. Observations

The prompt chain separates a complex engineering task into manageable stages. The problem-definition prompt establishes scope, the requirements prompt makes expected behaviour explicit, and the architecture and algorithm prompts convert those requirements into a design. The code-generation prompt can then follow a stable specification, while testing and documentation prompts complete the development workflow.

Complete the observation with the actual responses from the AI tool used in your class. Note any corrections made between stages.

## 13. Final Combined Prompt

The following prompt summarises the complete workflow. For the actual prompt-chaining exercise, the eight individual prompts above should still be run sequentially.

~~~text
Act as an engineering analyst and Python developer.

Develop an undergraduate project titled:
AI-Assisted Smart Traffic Signal Timing Simulator.

The simulator represents a four-way intersection with North,
South, East and West approaches. It receives manually supplied
vehicle queue counts and recommends the next approach and
suggested green duration.

Work through these stages in order:
1. Problem definition.
2. Requirement analysis.
3. System architecture.
4. Algorithm design.
5. Mermaid flowchart.
6. Python 3 implementation.
7. Unit testing.
8. Technical documentation.

Approved rules:
- Accept exactly North, South, East and West.
- Each vehicle count must be an integer from 0 to 100.
- Select the largest queue.
- Resolve ties in North, South, East, West order.
- green_seconds = min(10 + 2 * highest_queue, 50).
- Return selected approach, queue count, duration and reason.

Keep every stage consistent with the previous approved stage.
Explain assumptions and limitations.
If a defect is found, identify the stage that must be corrected.
Do not claim real sensor integration, real traffic control,
field deployment or measured congestion reduction.
Do not claim tests passed unless they were executed.
~~~

## 14. Conclusion

This experiment demonstrates prompt chaining through an intelligent transportation engineering scenario. The traffic signal simulator is divided into problem definition, requirement analysis, architecture, algorithm, flowchart, Python implementation, testing and documentation. The reviewed output of each stage provides context for the next stage, making the engineering workflow more structured and traceable. The experiment also shows why AI-generated designs and code must be validated before they are accepted.

## 15. Result

A complete eight-stage prompt chain was designed for the AI-Assisted Smart Traffic Signal Timing Simulator. The repository contains the stage-wise prompts, architecture, algorithm, flowchart, Python prototype, unit tests, evaluation rubric and documentation. The prototype is intended for educational simulation only.

---

<p align="center">**EXPERIMENT 05 · PROMPT CHAINING · ENGINEERING PROBLEM-SOLVING**</p>

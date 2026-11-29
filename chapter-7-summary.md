# Chapter 7 Study Guide & Tutor Reference: Experiments and Observational Studies

## 1. Core Framework: Observational Studies vs. Experiments

Statistical investigations seeking to understand relationships between variables fall into two fundamental designs: **observational studies** and **experiments**. The distinction dictates whether an analyst can draw conclusions regarding cause-and-effect or merely establish association.

```text
                        Statistical Study Design Framework
                                        |
                 -----------------------------------------------
                 |                                             |
       Observational Study                                Experiment
                 |                                             |
     -------------------------                   -----------------------------
     |                       |                   |                           |
Retrospective           Prospective     Completely Randomized      Randomized Block
  (Past data)          (Future tracking)  (Equal chance)          (Homogeneous strata)
```

### Observational Studies

In an observational study, researchers observe individuals and record variables of interest without attempting to manipulate factors or assign treatments. 

Observational studies are classified by their temporal orientation:

* **Retrospective Studies**: Researchers identify subjects of interest first and collect data on their past behaviors, medical histories, or conditions. Retrospective studies are invaluable for researching rare outcomes (such as Legionnaires' disease or specific cancers) where assembling a prospective cohort is unfeasible. However, retrospective studies depend heavily on historical records and human memory, introducing potential recall errors.
* **Prospective Studies**: Researchers identify subjects in advance and track them over time as events unfold. For instance, investigators might recruit a cohort of infants and follow their academic achievement over 15 years, comparing those who received early music lessons with those who did not.

**The Fundamental Limit of Observational Studies**: Observational studies can reveal strong statistical associations, but they **cannot establish cause-and-effect relationships**. Uncontrolled background factors (lurking variables) may account for observed differences between groups.

### Experiments

An **experiment** actively manipulates one or more explanatory variables (**factors**) to create specific conditions (**treatments**), randomly assigns experimental units to these treatments, and compares responses across treatment groups.

**The Causal Imperative**: Only a well-designed, randomized comparative experiment can justify claims of causation (e.g., proving that a specific drug reduces blood pressure, or that a fertilizer increases crop yield).

---

## 2. Anatomy of an Experiment

Designing an experiment requires explicit identification of its structural components:

| Component | Definition | Real-World / Textbook Example |
| :--- | :--- | :--- |
| **Explanatory Variable (Factor)** | A variable whose levels are manipulated by the experimenter. | Fertilizer type, Drug dosage, Water volume. |
| **Factor Levels** | Specific values chosen for a factor by the experimenter. | OptiGro Fertilizer: No fertilizer (0), Half dose, Full dose. |
| **Treatments** | Specific combinations of factor levels assigned to experimental units. | Single factor (3 levels) = 3 treatments. Two factors (3 fertilizer levels $\times$ 2 water levels) = 6 treatments. |
| **Experimental Units** | The smallest individuals on which treatments are imposed. | Tomato plants, plot of land, petri dishes. (Human units are called *subjects* or *participants*). |
| **Response Variable** | The outcome variable measured and compared across treatment groups. | Weight of tomatoes produced (lbs), change in blood pressure (mmHg). |

When an experiment evaluates multiple factors simultaneously, the total number of treatments equals the product of the number of levels across all factors:

$$\text{Total Treatments} = \text{Levels of Factor } A \times \text{Levels of Factor } B \times \cdots$$

---

## 3. The Four Core Principles of Experimental Design

To ensure that observed differences in response variables are attributable to treatments rather than extraneous noise, experimental designs must enforce four foundational principles:

```text
                            Four Core Design Principles
                                        |
     -----------------------------------------------------------------------
     |                  |                           |                      |
 1. Control        2. Randomize                3. Replicate            4. Block
(Direct variation  (Equalize unknown           (Multiple units         (Group similar
 reduction)         sources of noise)          & repeated trials)       units upfront)
```

### 1. Control

Experimenters control sources of variation other than the factors being tested by keeping extraneous variables as similar as possible across all treatment groups. 

* *Mechanics*: In a plant growth experiment, control entails ensuring all plants receive identical soil types, pot sizes, ambient temperatures, and sunlight exposure.
* *Purpose*: Direct control reduces unexplained variability (experimental error), making it easier to detect true differences caused by the treatment.

### 2. Randomization

Randomization involves assigning experimental units to treatment groups using an explicit chance mechanism (such as random number tables, coin flips, or computer pseudorandom generators).

* *Mechanics*: Every experimental unit must have a known chance of being placed into any treatment group.
* *Purpose*: Randomization equalizes the effects of unknown, uncontrollable, or unmeasured variables across treatment groups *on average*. It ensures that no treatment group is systematically favored or disadvantaged by background characteristics.

### 3. Replication

Replication operates on two distinct levels:

* **Internal Replication (Sample Size Within Trial)**: Applying each treatment to multiple experimental units rather than a single subject. Testing a drug on 50 patients per group allows researchers to estimate the natural variability of responses. A single subject provides an anecdote, not data.
* **External Replication (Study Reproduction)**: Repeating the entire experiment on different populations of experimental units, in different locations, or at different times to confirm that results hold broadly.

### 4. Blocking

Blocking partitions experimental units into homogeneous subgroups (**blocks**) based on an attribute known or suspected to influence the response variable *before* treatments are randomly assigned.

* *Mechanics*: Treatments are randomly assigned *within* each block independently.
* *Purpose*: Blocking isolates and removes variability attributable to the blocking variable, allowing researchers to evaluate treatment effects more clearly.
* *Rule*: **Control what you can, randomize what you cannot control, and block for variables you can identify but cannot control.** Unlike control, randomization, and replication, blocking is optional but highly advantageous when subject variability is high.

---

## 4. Experimental Design Frameworks

### Completely Randomized Design (CRD)

In a Completely Randomized Design, all experimental units are pooled together and randomly assigned directly to treatment groups with no prior grouping.

```text
CRD Diagram:
                      /---> Group 1 (8 plants) ---> Treatment 1 (Control)  ---\
                     /                                                         \
24 Tomato Plants ---> ---> Group 2 (8 plants) ---> Treatment 2 (Half Dose) ----> Compare Juiciness & Taste
 (Random Assign)     \                                                         /
                      \---> Group 3 (8 plants) ---> Treatment 3 (Full Dose) ---/
```

### Randomized Block Design (RBD)

When experimental units possess a known source of variation (e.g., tomato plants sourced from two different nurseries, or subjects of different age brackets), units are first divided into blocks. Treatments are then randomly allocated within each block.

```text
RBD Diagram (Blocking by Store Source):
                  /---> Block A (12 Store A Plants) --(Random Assignment)--> 4 Control / 4 Half / 4 Full --\
24 Tomato Plants -                                                                                          ---> Combine & Compare
                  \---> Block B (6 Store B Plants)  --(Random Assignment)--> 2 Control / 2 Half / 2 Full --/
```

*Key Contrast*: Blocking in experimental design serves a purpose analogous to stratifying in sample surveys. Stratification reduces sampling variability; blocking reduces experimental variability.

### Matched Pairs Design

A Matched Pairs Design is a specialized form of randomized block design used when comparing exactly two treatments:

1. **Pairing Subjects**: Subjects are paired based on relevant matching criteria (e.g., identical twins, two shoes on the same person, two blood pressure readings on the same patient).
2. **Self-Control (Repeated Measures)**: A single experimental unit receives both treatments sequentially in a randomized order (e.g., tasting Cola A then Cola B).

---

## 5. Control Groups, Blinding, and Placebo Controls

### Control Treatments and Control Groups

A **control group** is a baseline treatment group that receives either no active treatment, a standard default treatment, or a placebo. It provides a benchmark against which the responses of active treatment groups are evaluated.

* *Textbook Case*: In the "Scared Straight" juvenile delinquency program, early observational evaluations suggested success. However, randomized controlled trials revealed that teenagers assigned to the program actually committed crimes at *higher* rates than the control group receiving no intervention. Without a control group, natural developmental trends would have been mistaken for program success.

### Blinding Techniques

Blinding prevents conscious or subconscious expectations from altering responses or evaluations:

* **Single-Blind**: One class of individuals—either the subjects receiving treatments OR the evaluators measuring responses—is kept unaware of treatment assignments.
* **Double-Blind**: BOTH the subjects AND the evaluators/experimenters interacting with subjects are kept unaware of treatment assignments.

### Placebos and the Placebo Effect

A **placebo** is a dummy, inactive treatment (such as a sugar pill or saline injection) formulated to look, taste, or feel identical to the active treatment.

* **The Placebo Effect**: The psychological and physiological tendency of human subjects to show real improvement (often 20% or more) simply because they believe they are receiving treatment.
* **Active Placebos**: Placebos designed to produce minor side effects similar to the active drug, preventing subjects from guessing whether they received the real drug.

---

## 6. Statistical Significance and Variable Confounding

### Statistical Significance

An observed difference between treatment responses is deemed **statistically significant** if it is too large to reasonably attribute to ordinary random chance variation inherent in the assignment process.

```text
High Variability Within Groups (Not Significant):
Group 1: |---o---|
Group 2:     |---o---|   <-- Overlapping distributions; difference could be chance noise.

Low Variability Within Groups (Statistically Significant):
Group 1: [o]
Group 2:        [o]      <-- Clear separation; difference reflects true treatment effect.
```

### Confounding Variables

**Confounding** occurs when the effects of two variables on a response variable cannot be distinguished from each other. When an explanatory variable is associated with an extraneous variable, the analyst cannot determine which variable is driving the observed outcome.

$$\text{Factor } A \longrightarrow \text{Response } Y \longleftarrow \text{Confounding Variable } C$$

#### Famous Case Study: Professor Ceci's Class Experiment
Professor Ceci taught developmental psychology across two terms to 472 students total, keeping syllabus, readings, and exams identical:
* **Fall Term**: Subdued, reserved lecture style.
* **Spring Term**: Enthusiastic, expressive gesture style.

Student evaluations were substantially higher in the spring. However, fall courses in Ithaca, NY end in cold, gloomy winter conditions, whereas spring courses end in warm, sunny weather. Because lecture style was completely aligned with season, **teaching style and weather/season were confounded**, making it impossible to attribute the rating gain exclusively to instructor demeanor.

#### Confounding vs. Lurking Variables

| Concept | Primary Setting | Mechanism |
| :--- | :--- | :--- |
| **Lurking Variable** | Observational Studies | An unmeasured background variable that drives *both* the explanatory variable and the response variable, creating a false correlation. |
| **Confounding Variable** | Experiments or Observational Studies | A variable whose levels are intertwined with the factor levels, making their individual effects on the response variable impossible to isolate. |

---

## 7. Tutor Diagnostic Guidance & Common Pitfalls

### Common Student Misconceptions

1. **Confusing Random Assignment with Random Sampling**:
   * *Random Sampling* (from Chapter 6) selects representative individuals from a population, allowing conclusions to be **generalized to the population**.
   * *Random Assignment* (Chapter 7) allocates available experimental units to treatments, allowing **causal inferences** to be drawn. Experiments rarely use random samples from the population; they rely on volunteer subjects or local units.
2. **Misunderstanding Blocking vs. Random Assignment**:
   * Subjects are *never* randomly assigned to blocks. Blocking is based on pre-existing, non-random subject characteristics (e.g., age, species, store location). Random assignment occurs *within* blocks.
3. **Ignoring the Placebo Effect in Human Trials**:
   * Comparing an active drug group to an untreated control group (no pill) does not isolate chemical efficacy from the psychological placebo effect. A placebo pill must be used.
4. **Incorrect Diagramming of Multifactor Designs**:
   * In a $2 \times 3$ multifactor experiment, there are 6 distinct treatment groups. Students often incorrectly diagram 2 groups for Factor 1 and 3 groups for Factor 2 separately.

---

## 8. Worked Tutor Scenarios

### Scenario A: OptiGro Fertilizer Two-Factor Design

An agricultural researcher wants to test OptiGro fertilizer (3 levels: 0, half dose, full dose) combined with daily watering regimens (2 levels: no added water, daily watering).

* **Experimental Units**: 24 tomato plants of the same variety.
* **Factors**: Fertilizer (3 levels) and Watering (2 levels).
* **Treatments**: $3 \times 2 = 6$ combined treatments:
  1. No Fertilizer + No Added Water
  2. Half Fertilizer + No Added Water
  3. Full Fertilizer + No Added Water
  4. No Fertilizer + Daily Water
  5. Half Fertilizer + Daily Water
  6. Full Fertilizer + Daily Water
* **Allocation**: $24 / 6 = 4$ plants per treatment group assigned via completely randomized assignment.
* **Response**: Total weight of edible tomatoes produced per plant (lbs).

### Scenario B: Dog Food Safety Blocking Design

A manufacturer tests a new dog food formula for safety against an established standard food. The trial uses 12 beagles from Store A and 6 beagles from Store B.

* **Blocking Variable**: Store Source (Store A vs. Store B).
* **Block A (12 dogs)**: 6 randomly assigned to New Food, 6 to Standard Food.
* **Block B (6 dogs)**: 3 randomly assigned to New Food, 3 to Standard Food.
* **Analysis**: Health outcomes are measured, block effects (store differences) are mathematically removed, and treatment effects are compared across all 18 dogs.

---

## 9. Student Review Quiz

### Question 1
Explain why an observational study showing that people who drink 8 glasses of water daily have fewer colds than those who do not cannot prove that water prevents colds.

### Question 2
Identify the four principles of experimental design and state the primary statistical function of randomization.

### Question 3
A medical researcher compares a new pain reliever against aspirin. Patients are grouped by age ($<50$ vs. $\ge 50$), and within each age group, patients are randomly assigned to receive either the new pain reliever or aspirin. Neither the patients nor the attending physicians know which pill is administered. Identify:
a) The blocking variable
b) The factor and treatments
c) The blinding status

### Question 4
What is the difference between a single-blind and a double-blind experiment, and why is double-blinding preferred in human clinical trials?

### Question 5
Distinguish clearly between random selection (sampling) and random assignment in terms of the statistical conclusions each permits.

---

## 10. Quiz Answer Key

* **Answer 1**: Observational studies do not manipulate variables or use random assignment. People who drink 8 glasses of water daily may also exercise more, maintain better diets, or wash their hands more frequently. These lurking/confounding variables could be responsible for the lower cold incidence.
* **Answer 2**: The four principles are **Control**, **Randomization**, **Replication**, and **Blocking**. The primary function of randomization is to equalize the effects of unknown or uncontrollable extraneous variables across treatment groups on average, eliminating systematic bias.
* **Answer 3**:
  * a) **Blocking Variable**: Age group ($<50$ vs. $\ge 50$).
  * b) **Factor**: Pain reliever type. **Treatments**: New pain reliever and Aspirin.
  * c) **Blinding Status**: Double-blind (both patients and treating physicians are blinded).
* **Answer 4**: Single-blind hides treatment identity from either subjects or evaluators; double-blind hides it from both. Double-blinding is preferred because it prevents subject expectations from creating a differential placebo effect AND prevents physician/evaluator bias from influencing subjective symptom scoring.
* **Answer 5**: **Random selection** (sampling) ensures the sample represents the target population, allowing results to be **generalized to the population**. **Random assignment** equalizes background variability across treatment groups, allowing researchers to draw **causal conclusions (cause-and-effect)**.

---

## 11. Glossary of Key Chapter 7 Terms

* **Blinding**: Strategy of keeping individuals involved in an experiment unaware of treatment assignments.
* **Blocking**: Grouping similar experimental units into homogeneous blocks before randomly assigning treatments within each block to isolate extraneous variation.
* **Completely Randomized Design (CRD)**: Experimental design in which all experimental units have an equal chance of receiving any treatment.
* **Confounding Variable**: Variable whose levels are associated with factor levels such that their individual effects on the response variable cannot be separated.
* **Control Group**: Baseline treatment group (receiving default treatment or placebo) used for comparison.
* **Double-Blind**: Experiment where neither the subjects nor the evaluators know which treatment was assigned.
* **Experiment**: Study that intentionally manipulates factor levels to create treatments, randomly assigns units to treatments, and compares response variables.
* **Experimental Units**: The individuals (plants, animals, objects) on which an experiment is performed; termed *subjects* or *participants* when human.
* **Factor**: An explanatory variable whose levels are manipulated by the experimenter.
* **Lurking Variable**: Unobserved background variable in an observational study that influences both explanatory and response variables.
* **Matched Pairs Design**: Specialized randomized block design for two treatments using paired subjects or self-control repeated measures.
* **Observational Study**: Study based on data where no factors have been manipulated by the researcher.
* **Placebo**: Dummy treatment with no active chemical or physical effect, designed to mimic active treatment.
* **Placebo Effect**: Psychological/physiological response of subjects showing improvement when administered a placebo.
* **Prospective Study**: Observational study identifying subjects in advance and following them into the future.
* **Random Assignment**: Process of assigning experimental units to treatments using chance mechanisms to equalize unknown variation.
* **Randomized Block Design (RBD)**: Experimental design where units are grouped into blocks first, then randomly assigned treatments within each block.
* **Replication**: Practice of applying each treatment to multiple experimental units within a trial, or repeating an entire experiment across different settings.
* **Response Variable**: Outcome variable measured and evaluated across treatment groups.
* **Retrospective Study**: Observational study identifying subjects first and collecting data on past events or outcomes.
* **Single-Blind**: Experiment where either subjects or evaluators are kept unaware of treatment allocations.
* **Statistically Significant**: Observed treatment difference large enough that it is unlikely to have occurred solely due to random chance variability.
* **Treatments**: Specific conditions or combinations of factor levels imposed on experimental units.

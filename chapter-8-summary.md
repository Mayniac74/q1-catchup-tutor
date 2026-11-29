# Chapter 8 Study Guide & Tutor Reference: Designing a Statistical Study

## 1. Core Framework and the Four Milestones of Study Design

A successful statistical investigation requires careful, deliberate planning long before a single piece of data is collected. Collecting data without a clear plan often results in biased samples, confounded variables, or datasets that cannot answer the intended research question. No amount of complex statistical analysis or computing power can rescue a study with an inherently flawed design.

Statisticians organize the planning process into four essential milestones that guide a study from concept to final inference:

1. **Formulating the Investigative Question and Classifying Variables**: Establish a clear, answerable research question that identifies the target population or treatment comparison. Define all variables to be measured and classify each as either categorical or quantitative.
2. **Specifying Study Type and Data Collection Protocols**: Determine whether the research goal requires an observational study (retrospective or prospective) or a randomized experiment (completely randomized, blocked, or matched-pairs). Define the sampling frame or experimental units and describe the exact randomization procedure.
3. **Planning Graphical Displays and Summary Statistics in Advance**: Select appropriate data visualization tools and numerical measures of center and spread that match the variable types and anticipated distribution shapes before gathering data.
4. **Outlining Inferential Strategy and Defining Scope of Inference**: Decide whether the study aims to estimate a population parameter using a confidence interval or test a claim using a hypothesis test. Determine whether the study design permits extrapolation to a broader population, causal conclusions, or both.

---

## 2. Formulating Investigative Questions and Classifying Variables

### Criteria for an Effective Investigative Question

An investigative question must be clear, focused, and answerable through data collection. It must specify:
* The **cases or experimental units** being studied (*Who*).
* The specific **characteristics or measurements** being recorded (*What*).
* The **purpose** of the study (*Why*).

Vague questions (such as *"Are electric cars good?"*) cannot be analyzed statistically. They must be refined into precise, measurable inquiries (such as *"How much difference is there in fuel efficiency between city driving and highway driving for a specific vehicle model?"*).

### Mapping Questions to Variable Types

The structure of the investigative question dictates the types of variables required and governs all subsequent visual, numerical, and inferential methods:

| Study Goal | Explanatory Variable Type | Response Variable Type | Analytical Objective |
| :--- | :--- | :--- | :--- |
| **Compare Quantitative Outcomes Across Two Conditions** | Categorical (2 levels/groups) | Quantitative (with units) | Compare distributions of numerical values across two categories. |
| **Compare Participation Rates Across Two Options** | Categorical (Option A choice) | Categorical (Option B choice) | Compare proportions or evaluate association between categorical responses. |
| **Test Treatment Effect on Count/Measurement** | Categorical (Treatment levels) | Quantitative (Counts or measurements) | Determine if treatment differences exceed random chance variation. |

### Core Case Studies in Study Design

To illustrate how study design principles apply in practice, consider three high school statistical projects:

#### Alberto's Fuel Efficiency Study
* **Investigative Question**: How much difference is there in fuel efficiency for a 2020 Honda Civic between city driving and highway driving?
* **Explanatory Variable**: Type of driving environment (Categorical: City vs. Highway).
* **Response Variable**: Gas mileage achieved (Quantitative: Miles per gallon, mpg).

#### Maddie's Fund-Raiser Participation Survey
* **Investigative Question**: Between a car wash and a field day, which event would draw more student participation, and how big would the difference be?
* **Variables**: 
  1. Car wash participation (Categorical: Yes / No).
  2. Field day participation (Categorical: Yes / No).

#### Douglas's Birdseed Preference Experiment
* **Investigative Question**: Would a premium sunflower-seed-rich birdseed mix attract more cardinals to a backyard bird feeder than a standard seed mix?
* **Explanatory Variable**: Type of seed mix (Categorical: Premium sunflower-rich vs. Standard mix).
* **Response Variable**: Number of cardinals visiting the feeder during a 30-minute observation window (Quantitative: Discrete count of birds).

---

## 3. Study Design Selection and Data Collection Strategies

### Observational Studies vs. Experiments

The choice between an observational study and a randomized experiment depends entirely on whether the researcher can—and should—actively manipulate the explanatory variable:

* **Observational Studies**: The researcher observes individuals and measures variables of interest without imposing treatments. Observational studies can be **retrospective** (looking back at historical records or past behaviors) or **prospective** (identifying subjects in advance and tracking future outcomes over time). Observational studies are appropriate for studying naturally occurring phenomena or situations where assigning treatments is impossible or unethical.
* **Randomized Experiments**: The researcher intentionally manipulates factor levels to create specific treatment conditions, randomly assigns experimental units to those treatments, and compares response variables across groups. Experiments are required whenever the goal is to establish a direct cause-and-effect relationship.

### Design Plans for the Case Studies

#### Alberto's Prospective Observational Study Design
Alberto cannot randomly assign "city" or "highway" driving to trips at random without disrupting daily life. Instead, he designs a prospective observational study:
* **Protocol**: Over an eight-week period, Alberto and his sister record odometer readings and fuel consumption every time they fill up their shared 2020 Honda Civic. Alberto drives exclusively in the city to school, while his sister drives on the highway to work.
* **Observational Unit**: A single tank of gas / driving period between fill-ups.

#### Maddie's Cluster Sampling Survey Design
Maddie needs a representative sample of her high school's student body without conducting an expensive, time-consuming census:
* **Protocol**: Because homerooms at her school are assigned randomly within each grade level, each homeroom serves as a miniature representative cluster of the student body. Maddie takes a simple random sample of homerooms across all grade levels and surveys every student within those selected homerooms (Cluster Sampling).

#### Douglas's Randomized Experiment Design
Douglas wants to prove that sunflower seeds *cause* an increase in cardinal visits:
* **Completely Randomized Design**: Over an eight-week period (56 days), Douglas flips a coin each morning at 4:00 PM to randomly determine which seed mix to place in his feeder for that day's 30-minute observation window.
* **Alternative Matched-Pairs Design**: Recognizing that seasonal shifts in sun position or weather could influence bird activity, Douglas considers pairing consecutive days (Days 1–2, Days 3–4, etc.). For each pair of days, he flips a coin to assign the premium seed to one day and the standard seed to the other, controlling for time-of-season variation.

---

## 4. Advance Planning of Visualizations and Summary Statistics

Researchers must plan how to graph and summarize their data before gathering observations. This prevents analytical bias and ensures the data collection format aligns with the intended visual displays and numerical calculations.

The table below outlines the advance visualization and summary plans for different data structures:

| Data Structure | Planned Graphical Display | Primary Numerical Summaries | Rationale for Selection |
| :--- | :--- | :--- | :--- |
| **Two Independent Quantitative Samples (Potentially Skewed)** | Parallel (Side-by-Side) Boxplots | Median and Interquartile Range (IQR) | Boxplots clearly display side-by-side group comparisons. Median and IQR resist distortion from potential traffic jams or extreme weather outliers. |
| **Two Categorical Variables (Paired Proportions)** | Side-by-Side Segmented Bar Charts | Sample Proportions ($\hat{p}_1, \hat{p}_2$) and Difference ($\hat{p}_1 - \hat{p}_2$) | Segmented bar charts display relative proportions of categorical responses clearly for direct visual comparison. |
| **Two Quantitative Treatment Groups (Small-to-Moderate Samples)** | Back-to-Back Stem-and-Leaf Plots or Parallel Dotplots | Mean ($\bar{y}$) and Standard Deviation ($s$) | Preserves individual data values while revealing modality, symmetry, and spread across treatment groups. |

### Case Study Pre-Data Visualization Plans

* **Alberto**: Plans to plot parallel boxplots comparing city mpg versus highway mpg. He chooses the median and IQR for summary statistics to protect against extreme low mileage values caused by heavy traffic or severe weather.
* **Maddie**: Plans to construct side-by-side segmented bar charts showing the proportion of "Yes" and "No" responses for the car wash versus the field day. She will compute the proportion of students favoring each event and calculate the difference between the two proportions ($\hat{p}_{\text{car wash}} - \hat{p}_{\text{field day}}$).
* **Douglas**: Plans to construct a back-to-back stem-and-leaf plot of cardinal counts for the two seed types. He plans to compute the mean and standard deviation for each seed mix to compare central tendency and daily variation.

---

## 5. Planning Statistical Inference: Confidence Intervals vs. Hypothesis Tests

Beyond summarizing sample data, researchers use statistical inference to draw conclusions about broader populations or underlying mechanisms. Planning requires deciding which inferential framework matches the study's objective.

### The Two Pillars of Statistical Inference

1. **Confidence Intervals**: Used when the objective is to **estimate an unknown population parameter** (or the difference between parameters).
   * Structure: $\text{Point Estimate} \pm \text{Margin of Error}$
   * The **Margin of Error** reflects the uncertainty in the estimate resulting from random sampling variability.
   * The **Confidence Level** (typically 90%, 95%, or 99%) represents the success rate of the statistical method under repeated sampling; a 95% confidence level means that 95% of all samples drawn using this method will produce an interval that captures the true population parameter.
2. **Hypothesis Tests**: Used when the objective is to **evaluate whether an observed pattern or difference is real or attributable to random chance**.
   * A hypothesis test calculates a **P-value**: the probability of observing a sample result as extreme as, or more extreme than, the one actually obtained, assuming that the null hypothesis of no real difference or effect is true.
   * **Small P-value (typically $P \le 0.05$)**: Indicates that the observed data would be very unlikely to occur by random chance alone, providing strong evidence to reject the null hypothesis and conclude that a real difference or treatment effect exists.
   * **Large P-value**: Indicates that the observed difference is consistent with ordinary random sample-to-sample variation.

### Conceptual Example: The Cola Taste Test

To understand how hypothesis testing evaluates random chance, imagine a student who claims she can distinguish between canned cola and bottled cola by taste alone. 

* If she correctly identifies 1 out of 2 glasses, the result is inconclusive because a coin flipper guessing blindly has a 50% chance of success.
* If she correctly identifies 5 out of 5 glasses, the probability of achieving 5 consecutive correct guesses by pure chance is $(\frac{1}{2})^5 = 0.03125$ (or $3.125\%$). 
* Because this P-value ($0.03125$) is small, we conclude that guessing alone is an unlikely explanation, giving strong evidence that she can truly distinguish between the colas.

### Pre-Inference Plans for the Case Studies

* **Alberto (Parameter Estimation)**: Alberto wants to estimate the true mean difference in gas mileage between highway driving and city driving ($\mu_{\text{Highway}} - \mu_{\text{City}}$). He plans to construct a **confidence interval for the difference between two population means**.
* **Maddie (Parameter Estimation)**: Maddie wants to estimate the true difference in participation rates between the two fund-raisers ($p_{\text{Car Wash}} - p_{\text{Field Day}}$). She plans to construct a **confidence interval for the difference between two population proportions**.
* **Douglas (Testing an Effect)**: Douglas does not care about estimating an exact cardinal population average; he wants to determine whether the sunflower seed mix attracts significantly more cardinals than the standard mix. He plans to conduct a **hypothesis test** comparing the two treatment means. If the resulting P-value is small, he will conclude that the premium mix actually causes increased cardinal visits.

---

## 6. Scope of Inference: Generalization vs. Causation

The conclusions a study can legitimately draw are strictly limited by how data were collected and how treatments were assigned.

The matrix below defines the **Scope of Inference** based on study design:

| Study Feature | Were Observational Units Randomly Selected from the Population? | Were Observational Units NOT Randomly Selected? |
| :--- | :--- | :--- |
| **Were Treatments Randomly Assigned to Units?** | **Causation AND Generalization**: Can draw cause-and-effect conclusions AND generalize findings to the entire population. *(Ideal Randomized Experiment with Random Selection)* | **Causation ONLY**: Can draw cause-and-effect conclusions, but conclusions apply ONLY to units similar to those in the study. *(Standard Randomized Experiment)* |
| **Were Treatments NOT Randomly Assigned?** | **Generalization ONLY**: Can generalize observed associations to the population, but CANNOT establish causation due to confounding. *(Random Sample Survey / Observational Study)* | **NO Causation, NO Generalization**: Cannot draw causal conclusions AND cannot generalize beyond the specific sample cases studied. *(Observational Study with Convenience/Non-Random Sample)* |

### Evaluating Scope of Inference for the Case Studies

#### Alberto's Study
* **Random Sampling?** No. Alberto only sampled trips taken by his own 2020 Honda Civic driven by himself and his sister.
* **Random Assignment?** No. Driving routes were tied to specific drivers and destinations.
* **Conclusion**: Alberto **cannot claim causation** (differences could be caused by driver aggressiveness, route topography, or traffic patterns rather than city vs. highway conditions). He **cannot generalize** his findings to all 2020 Honda Civics or all drivers; his conclusions apply strictly to his own car and driving habits.

#### Maddie's Study
* **Random Sampling?** Yes. Homerooms were selected using a random cluster sampling design representing the student body.
* **Random Assignment?** N/A (Survey design, no treatments assigned).
* **Conclusion**: Maddie **cannot claim causation**, but she **can generalize** her findings to the entire student body of her high school with a calculated margin of error.

#### Douglas's Study
* **Random Sampling?** No. Observations were restricted to a single bird feeder in Douglas's backyard over an eight-week window.
* **Random Assignment?** Yes. Coin flips randomly assigned the seed mix treatments to observation days.
* **Conclusion**: Douglas **can claim causation** (a statistically significant increase in cardinal visits is directly caused by the sunflower seed mix). However, he **cannot generalize** his findings to cardinals everywhere or all seasons, as bird behavior may differ in other geographic locations or times of year.

---

## 7. Diagnostic Protocols and Common Pitfalls ("What Can Go Wrong?")

### Essential Study Design Pitfalls

1. **Collecting Data Without an Advance Plan**: Gathering data first and attempting to invent an analytical plan later leads to unanswerable questions, unrecorded confounding variables, and invalid statistical tests.
2. **Formulating or Changing Questions Post-Data Collection**: Modifying research questions to match unexpected sample quirks invalidates standard inferential procedures and introduces selection bias.
3. **Choosing Oversimplified Sampling or Experimental Designs**: Relying on a Simple Random Sample (SRS) or Completely Randomized Design (CRD) when clear extraneous sources of variation exist increases sampling variability. Use **Stratified Sampling** for surveys or **Blocked / Matched-Pairs Designs** for experiments to control known nuisance variables.
4. **Confusing Random Sampling with Random Assignment**:
   * **Random Sampling** (selection) controls sampling bias and allows **generalization to a population**.
   * **Random Assignment** (allocation) equalizes unknown extraneous variables across groups and allows **causal conclusions**.
5. **Ignoring Confounding Variables in Observational Studies**: Confounding occurs when the effects of an explanatory variable cannot be distinguished from the effects of an extraneous variable. Always identify potential confounders during the planning stage.

---

## 8. Tutor Review Scenarios, Student Quiz, and Answer Key

### Worked Diagnostic Scenarios

#### Scenario A: The Quality Control Tablet Threshold
* **Context**: A tablet manufacturer rejects any production batch with $>4\%$ defective units. Quality managers decide to alter the threshold to $2\%$ and draw a random sample of tablets from a newly manufactured batch.
* **Tutor Analysis**: The management team is conducting a **hypothesis test** (evaluating whether the true batch defect rate exceeds the $2\%$ threshold to decide on shipment) rather than building a confidence interval.

#### Scenario B: The Met Gala Fashion Theme Study
* **Context**: A student selects 15 outfits from each of the last five Met Gala events (stratified by year), records whether each outfit adhered to the event theme, and compares theme adherence rates between fashion industry insiders and non-insider attendees.
* **Tutor Analysis**: This is an **observational study** (no treatments were assigned). The student cannot claim that working in the fashion industry *causes* better theme adherence. Because outfits were sampled from past galas, results can describe Met Gala trends but cannot be generalized to all red-carpet events.

---

### Student Self-Check Quiz

#### Question 1
A student wishes to investigate whether eating breakfast improves high school mathematics test scores. She compares the math test scores of students who voluntarily eat breakfast in the cafeteria with those who skip breakfast. Can this study establish a cause-and-effect relationship? Explain.

#### Question 2
What is the fundamental difference between the purpose of random selection in a sample survey and the purpose of random assignment in an experiment?

#### Question 3
An investigator plans to estimate the proportion of city residents who support a local park renovation project. What type of statistical inference should be planned—a confidence interval or a hypothesis test—and what determines the margin of error?

#### Question 4
In a hypothesis test evaluating a new medical treatment, a statistical package reports a P-value of $0.008$. Interpret this P-value in context and state the resulting conclusion.

#### Question 5
Identify the primary flaw in this study design proposal: *"A researcher wants to compare the durability of two exterior paint brands. He paints 10 wooden boards with Brand A and 10 aluminum panels with Brand B, then measures weather wear after six months."*

---

### Quiz Answer Key

* **Answer 1**: No. This is an observational study because students self-selected whether to eat breakfast; no treatments were randomly assigned. Confounding variables—such as family income, sleep duration, or overall health habits—could account for any observed differences in math scores.
* **Answer 2**: **Random selection** ensures that the sample is representative of the population, allowing researchers to **generalize** findings from the sample to the population. **Random assignment** equalizes the effects of unknown extraneous variables across treatment groups, allowing researchers to draw **cause-and-effect** conclusions.
* **Answer 3**: The investigator should plan a **confidence interval** because the goal is to estimate an unknown population parameter (the true proportion of supportive residents). The margin of error is determined by the sample size, the variability in the population, and the chosen confidence level (e.g., 95%).
* **Answer 4**: A P-value of $0.008$ means that if the new medical treatment actually has no effect (the null hypothesis is true), there is only a $0.8\%$ chance of observing a treatment outcome as large as or larger than the one seen in this study purely by random chance. Because $0.008 \le 0.05$, the result is statistically significant, providing convincing evidence that the new treatment is effective.
* **Answer 5**: The study confounds the paint brand with the surface material. Any observed difference in durability cannot be attributed to the paint brand (Brand A vs. Brand B) because it is completely confounded with the substrate type (wood vs. aluminum). To fix this design, the researcher should use a **blocked or matched-pairs design**, painting both Brand A and Brand B on wooden boards and both brands on aluminum panels.

---

## 9. Glossary of Key Terms

* **Cause-and-Effect**: A relationship established only through a randomized experiment, demonstrating that changes in the factor directly cause changes in the response variable.
* **Cluster Sampling**: A sampling design in which the population is divided into heterogeneous subgroups (clusters), a random sample of clusters is chosen, and a census is conducted on all individuals within the selected clusters.
* **Completely Randomized Design (CRD)**: An experimental design in which all experimental units have an equal chance of receiving any of the treatment combinations.
* **Confidence Interval**: An inferential procedure that calculates a range of plausible values for an unknown population parameter, structured as $\text{Estimate} \pm \text{Margin of Error}$.
* **Confidence Level**: The success rate of a confidence interval procedure under repeated sampling, specifying the proportion of generated intervals that capture the true parameter.
* **Confounding Variable**: An extraneous variable whose presence distorts the evaluated relationship because its effects on the response variable cannot be separated from the effects of the explanatory variable.
* **Explanatory Variable (Factor)**: A variable whose levels are manipulated or categorized to examine its impact on a response variable.
* **Generalization (Extrapolation)**: The ability to apply sample findings to a broader population, valid only when observational units are drawn using random selection.
* **Hypothesis Test**: An inferential procedure used to assess the strength of evidence provided by sample data against a null model of no difference or no effect.
* **Investigative Question**: A well-formulated, researchable question that specifies the cases, variables, and goal of a statistical study.
* **Margin of Error**: The value added to and subtracted from a sample statistic in a confidence interval, accounting for sample-to-sample variability.
* **Matched-Pairs Design**: A specialized form of randomized block design featuring blocks of size two (or repeated measurements on the same unit), where treatments are randomly allocated within each pair.
* **Observational Study**: A study based on gathering data without applying active treatments or manipulating factors (classified as retrospective or prospective).
* **P-Value**: The probability of obtaining a sample result as extreme as, or more extreme than, the observed result by pure chance, assuming the null hypothesis is true.
* **Random Allocation (Assignment)**: The process of assigning experimental units to treatment groups using a chance mechanism, equalizing extraneous variables across groups.
* **Random Selection (Sampling)**: The process of selecting cases from a population using a chance mechanism, eliminating selection bias.
* **Randomized Block Design (RBD)**: An experimental design where units are first grouped into homogeneous blocks based on an extraneous variable, and treatments are then randomly assigned within each block.
* **Response Variable**: The outcome variable measured to evaluate the effect of an explanatory variable or treatment.
* **Scope of Inference**: The extent to which a study's findings can be generalized to a population (via random selection) or used to claim causation (via random assignment).
* **Statistically Significant**: An observed difference or effect large enough that it is unlikely to have occurred by random sampling chance alone (typically P-value $\le 0.05$).

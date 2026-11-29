# Chapter 6 Study Guide & Tutor Reference: Sample Surveys

## 1. Core Framework: The Three Fundamental Ideas of Sampling

Sample surveys serve as the bridge between raw observational data and broader inferences about populations. To understand how statisticians draw valid conclusions about large populations without examining every single individual, analysts must master three foundational principles.

### Principle 1: Examine a Part of the Whole

The primary objective of sampling is to learn about a large group of individuals—the **population**—by examining a smaller, carefully selected subgroup called a **sample**. A study that collects data from a sample drawn from a population to estimate population characteristics is a **sample survey**.

In statistical design, identifying the target population is the first essential step in the **Think** phase of the **Think, Show, Tell** framework:

*   **Who (Target Population)**: The complete collection of individuals or cases about whom we want to draw conclusions.
*   **Who (Sample)**: The specific subset of individuals actually measured or interviewed.
*   **What**: The specific variables measured on each sampled individual.
*   **Why**: The investigative question driving the study.

### Principle 2: Randomization

Selecting a representative sample requires eliminating human choice and conscious or unconscious selection preferences. **Randomization** relies on a random mechanism to select individuals from the population so that every individual has a fair, known chance of selection.

Randomization protects against systematic distortion and bias. It equalizes the effects of unknown or unmeasured extraneous factors across the sample, ensuring that the sample mirrors the overall diversity of the population on average.

### Principle 3: It's the Sample Size, Not the Population Fraction

A widespread misconception among introductory statistics students is that a sample must represent a large percentage or fraction of the population to be trustworthy. In reality, the precision of a sample estimate depends on the absolute **sample size** ($n$), not on the proportion of the population sampled.

To illustrate this concept, consider tasting a large pot of soup:

*   To determine whether a soup is properly seasoned, a chef needs only a single well-stirred spoonful.
*   Whether the soup is cooked in a 2-quart saucepan or a 50-gallon banquet cauldron, a single representative spoonful provides the necessary information.
*   Increasing the size of the cauldron does not require a larger spoon; it only requires that the soup be thoroughly stirred (randomized) before tasting.

As long as the population is vastly larger than the sample (typically at least 10 times larger), a random sample of $n = 1,000$ individuals provides virtually the same margin of error whether the target population is a city of 30,000 residents or a nation of 300 million people.

### The Feasibility and Flaws of a Census

A **census** attempts to measure every single individual in the entire population. While a census might appear to be the ideal method for eliminating sampling variability, conducting a complete census is frequently impractical or undesirable for several reasons:

1.  **Prohibitive Cost and Time**: Contacting every member of a large population requires immense financial and administrative resources.
2.  **Changing Populations**: Populations are dynamic. By the time a census is completed, individuals have moved, been born, or died, rendering the collected data outdated.
3.  **Destructive Testing**: In industrial quality control (such as testing the lifespan of light bulbs or crash-testing vehicles), evaluating an item destroys it. A census would destroy the entire inventory.
4.  **Systematic Undercounts**: Complex populations contain hard-to-reach subgroups (such as unhoused individuals or undocumented immigrants), leading to systematic undercounts that distort census accuracy.

---

## 2. Populations, Parameters, and Statistics

Statistical inference relies on distinguishing clearly between mathematical models of entire populations and numerical summaries computed from sample data.

### Parameters vs. Statistics

*   **Population Parameter**: A numerical characteristic of an entire population model. Parameters are fixed values, but because examining an entire population is usually impossible, parameters are typically unknowable.
*   **Sample Statistic**: A numerical value calculated from sample data. Statistics vary from sample to sample due to natural sampling variation and are used to estimate unknown population parameters.

The table below summarizes standard notation for parameters and statistics:

| Metric | Sample Statistic | Population Parameter | Pronunciation / Symbol Description |
| :--- | :--- | :--- | :--- |
| **Mean** | $\bar{y}$ | $\mu$ | "mu" (Greek lowercase $m$) |
| **Standard Deviation** | $s$ | $\sigma$ | "sigma" (Greek lowercase $s$) |
| **Proportion** | $\hat{p}$ | $p$ (or $\pi$) | "p-hat" (Sample) vs. $p$ (Population) |

### The Sampling Frame

The **sampling frame** is the actual list of individuals from which the sample is drawn. For a sample survey to produce valid, unbiased estimates, the sampling frame must match the target population as closely as possible. 

If the sampling frame excludes certain segments of the target population—such as using a landline telephone directory that omits mobile-only households—the resulting sample will suffer from structural coverage flaws.

---

## 3. Probability Sampling Designs (Sampling Done Right)

To obtain a representative sample, statisticians use probability sampling methods where selection is governed by objective chance.

### Simple Random Sample (SRS)

A **Simple Random Sample (SRS)** of size $n$ is a sampling design in which every possible combination of $n$ elements from the population has an equal chance of being selected as the sample.

#### Selection Protocol for an SRS
1. Obtain a complete list of the population (the sampling frame).
2. Assign a unique sequential number to each individual in the frame from $1$ to $N$.
3. Use a random number generator or table of random digits to select $n$ unique numbers.
4. Include the individuals corresponding to the selected numbers in the sample, ignoring duplicate numbers.

#### Sampling With vs. Without Replacement
*   **Sampling Without Replacement**: Once an individual is selected, they cannot be chosen again. Standard statistical surveys always sample without replacement.
*   **Sampling With Replacement**: An individual can be selected multiple times.

When the population size $N$ is at least 10 times larger than the sample size $n$ ($N \ge 10n$), sampling without replacement behaves almost identically to independent sampling with replacement.

### Stratified Random Sampling

When a population contains identifiable, homogeneous subgroups that differ systematically regarding the response variable, **stratified random sampling** improves sample accuracy.

#### Stratification Algorithm
1. Divide the population into distinct, non-overlapping, homogeneous groups called **strata** based on an existing characteristic (e.g., grade level, gender, geographic region).
2. Draw a separate Simple Random Sample from within *each* stratum.
3. Combine the selected individuals from all strata to form the complete sample.

#### Primary Advantage
Stratification ensures that every subgroup is represented in proportion to its presence in the population. By eliminating variability between strata, stratified sampling reduces overall sample-to-sample variability (sampling variance), yielding more precise estimates than an SRS of the same total size.

### Cluster Sampling

When obtaining a complete sampling frame of individuals is impossible or logistically difficult, **cluster sampling** provides a practical, cost-effective alternative.

#### Clustering Algorithm
1. Divide the population into smaller, heterogeneous subgroups called **clusters**, each of which mirrors the diversity of the overall population.
2. Select a random sample of entire *clusters*.
3. Perform a complete census on all individuals within the selected clusters.

#### Primary Advantage
Cluster sampling simplifies data collection by restricting sampling operations to a few randomly chosen locations or groups (such as selecting 10 homerooms out of 80 and surveying every student inside them).

### Stratified vs. Cluster Sampling Comparison

Students frequently confuse stratified sampling and cluster sampling. The table below contrasts their fundamental structures using the classic **Boston Cream Pie** analogy:

| Feature | Stratified Sampling | Cluster Sampling |
| :--- | :--- | :--- |
| **Subgroup Composition** | Internally **homogeneous** (individuals within a stratum are similar to each other). | Internally **heterogeneous** (each cluster is a mini-representation of the whole). |
| **Between-Group Variance** | High differences between different strata. | Low differences between different clusters. |
| **Selection Method** | Randomly select *some individuals from every stratum*. | Randomly select *entire clusters* and sample *all individuals within them*. |
| **Culinary Analogy** | Sampling a bit of cake, a bit of cream, and a bit of frosting separately. | Cutting a vertical slice top-to-bottom that contains all layers in one slice. |
| **Primary Goal** | Maximize precision by reducing sampling variability. | Maximize efficiency and reduce logistical sampling costs. |

### Systematic Sampling

A **systematic sample** selects individuals systematically from a list or sequence according to a fixed numerical pattern.

#### Protocol
1. Calculate the sampling interval $k = \frac{N}{n}$, where $N$ is population size and $n$ is desired sample size.
2. Select a random starting integer $r$ between $1$ and $k$.
3. Include individuals at positions $r, r+k, r+2k, r+3k, \dots$ in the sample.

#### Critical Condition
Systematic sampling is valid and representative only if the order of the sampling frame has no hidden periodic pattern or association with the variable of interest. If a list of dorm rooms alternates regularly between male and female rooms, selecting every 10th room could result in a single-gender sample.

### Multistage Sampling

Real-world commercial and academic opinion surveys typically combine multiple probability sampling methods into a **multistage sampling design**. For example, a national survey might first randomly select counties (cluster), then randomly select block groups within those counties (cluster), stratify neighborhoods by income level (stratified), and finally draw a simple random sample of households within each neighborhood (SRS).

---

## 4. Sources of Bias and Bad Sampling Schemes (Sampling Done Wrong)

**Bias** is any systematic failure of a sampling method to represent the target population accurately. A biased sampling scheme systematically over-estimates or under-estimates the population parameter of interest.

Crucially, **bias cannot be overcome or cured by increasing the sample size**. Collecting millions of biased responses merely produces a large, highly confident bad estimate.

### Voluntary Response Bias

A **voluntary response sample** occurs when a large group of individuals is invited to respond, and individuals decide for themselves whether to participate.

*   **Mechanism**: The sample consists only of volunteers who choose to respond (e.g., call-in polls, internet opinion buttons, customer feedback cards).
*   **Source of Bias**: People with strong, passionate opinions—especially negative opinions—are far more likely to respond than those who are neutral or satisfied.
*   **Historical Case Study (1936 Literary Digest Poll)**: The magazine *Literary Digest* polled over 2.4 million respondents and predicted a landslide victory for Alf Landon over Franklin D. Roosevelt. Roosevelt won in a historic landslide (62% to 37%). The Digest's voluntary response design, combined with a sample drawn heavily from telephone directories and car registrations during the Great Depression, created severe voluntary response bias and undercoverage, causing the magazine to fold shortly thereafter.

### Convenience Sampling

**Convenience sampling** includes individuals simply because they are easy to reach or readily available to the researcher.

*   **Mechanism**: Surveying students standing outside a library, interviewing shoppers at a single luxury mall, or polling friends on social media.
*   **Source of Bias**: Convenient groups systematically differ from the broader population regarding demographics, habits, and attitudes, rendering the sample unrepresentative.

### Bad Sampling Frame and Undercoverage

**Undercoverage** occurs when a sampling scheme leaves out or underrepresents specific segments of the population because they are omitted from the sampling frame.

*   **Mechanism**: Conducting landline phone surveys automatically excludes unhoused individuals, prison populations, mobile-only households, and lower-income families.
*   **Source of Bias**: If the excluded individuals hold different views or characteristics from those included in the frame, the sample statistics will be systematically distorted.

### Nonresponse Bias

**Nonresponse bias** arises when a representative sample is selected, but a large fraction of the sampled individuals fail or refuse to respond.

*   **Mechanism**: Low response rates on mail questionnaires, telephone calls going unanswered, or refusals to participate in door-to-door interviews.
*   **Source of Bias**: Individuals who choose not to respond often differ systematically in their habits, working hours, or opinions from those who take the time to answer. A survey with a 10% response rate cannot be rescued by claiming the original contact list was random.

### Response Bias and Question Wording Bias

**Response bias** refers to anything in the design or execution of a survey that alters or influences the responses provided by participants.

Common drivers of response bias include:
1.  **Question Wording Bias**: Wording questions with loaded, leading, or emotionally charged language that guides respondents toward a specific answer.
2.  **Social Desirability & Interviewer Influence**: Respondents tailoring their answers to avoid embarrassment, admit to illegal behavior, or impress the interviewer.
3.  **Lack of Anonymity**: Participants withholding truthful answers on sensitive topics (such as drug use, income, or academic dishonesty) when surveys are not verifiably anonymous.

---

## 5. Sampling Variability vs. Bias: Tutor Diagnostic Protocol

When helping students analyze survey quality, tutors must teach them to distinguish between **sampling variability** and **bias**.

### Key Analytical Distinctions

1.  **Sampling Variability (Sampling Error)**:
    *   Natural, expected chance variation from sample to sample.
    *   Not a mistake or flaw in design.
    *   Quantifiable and reduced by increasing sample size ($n$).
2.  **Sampling Bias**:
    *   Systematic distortion caused by flawed sampling design or execution.
    *   Destroys the validity of statistical inferences.
    *   **Cannot** be reduced by increasing sample size.

### Common Pitfalls ("What Can Go Wrong?")

1.  **Confusing Random Sampling with Random Assignment**: Random sampling selects a sample from a population for a survey; random assignment allocates participants to treatment groups in an experiment.
2.  **Confusing Sample Size with Population Percentage**: Believing a sample of 1,000 from a city is less accurate than a sample of 1,000 from a small school.
3.  **Equating Stratified Sampling with Cluster Sampling**: Remembering that strata are homogeneous groups where *some* of each are sampled, whereas clusters are heterogeneous groups where *all* of a few are sampled.
4.  **Assuming a Large Sample Fixes Bias**: Collecting 50,000 voluntary internet responses yields a biased result with high artificial precision.

---

## 6. Worked Tutor Scenarios and Case Studies

### Scenario A: High School Administrative Survey

**Context**: A school administrator wants to gauge student satisfaction with the cafeteria menu across a high school of 2,000 students (500 Freshmen, 500 Sophomores, 500 Juniors, 500 Seniors).

#### Evaluation of Proposed Sampling Options

1.  **Option 1: Post an online poll on the school website home page.**
    *   *Diagnosis*: **Voluntary Response Sample**.
    *   *Flaw*: Students who are deeply unhappy with food options will flood the poll, while satisfied or indifferent students will ignore it. Highly biased.
2.  **Option 2: Survey the first 50 students who enter the cafeteria on Tuesday.**
    *   *Diagnosis*: **Convenience Sample**.
    *   *Flaw*: Students who arrive early may share specific habits or open-campus schedules that differ from those who arrive later.
3.  **Option 3: Randomly select 5 homerooms out of 80 homerooms and survey every student in those 5 homerooms.**
    *   *Diagnosis*: **Cluster Sampling**.
    *   *Evaluation*: Practical and effective, provided each homeroom contains a balanced mix of grade levels and demographics.
4.  **Option 4: Randomly select 25 students from each of the four grade-level rosters.**
    *   *Diagnosis*: **Stratified Random Sampling**.
    *   *Evaluation*: Ideal method. Grade levels represent homogeneous strata that may hold distinct lunch preferences. Ensures equal representation of all grade levels and minimizes sampling variability.

---

## 7. Student Self-Check Review Quiz

### Question 1
Define the difference between a Simple Random Sample (SRS) and a Stratified Random Sample. Why might a researcher choose a stratified sample over an SRS?

### Question 2
A local news station asks viewers to log onto their website and vote on the question: *"Do you support increasing local property taxes to fund public parks?"* Out of 4,500 voters, 82% vote "No." Can the station conclude that 82% of city residents oppose the tax increase? Explain.

### Question 3
An investigator plans to sample 500 residents from a small town of 5,000 people and 500 residents from a large city of 500,000 people using unbiased simple random sampling. Which sample will yield a smaller margin of error?

### Question 4
Identify the specific type of bias present in each scenario:
a) A survey asking: *"Given the horrific environmental damage caused by plastic waste, do you support banning single-use shopping bags?"*
b) A pollster calls landline phones on weekday afternoons between 1:00 PM and 3:00 PM to assess national employment rates.
c) A university mails a student satisfaction survey to a random sample of 1,000 alumni. Only 85 alumni complete and return the survey.

### Question 5
Match the proper notation to each statistical term:
1. Sample Mean
2. Population Mean
3. Sample Proportion
4. Population Proportion
5. Sample Standard Deviation
6. Population Standard Deviation

---

## 8. Quiz Answer Key

### Answer 1
In an **SRS**, every possible combination of $n$ individuals in the population has an equal chance of being selected. In a **stratified random sample**, the population is divided into homogeneous subgroups (strata), and an SRS is drawn from *within each stratum*. A researcher chooses stratified sampling to ensure all subgroups are represented in exact proportion and to reduce sample-to-sample variability.

### Answer 2
**No.** This survey suffers from severe **voluntary response bias**. Only individuals who chose to visit the website and felt strongly enough to vote participated. Viewers with strong negative opinions about taxes are overrepresented. The results cannot be generalized to the broader city population.

### Answer 3
**Both samples will yield approximately the same margin of error.** Precision depends on absolute sample size ($n = 500$), not the fraction of the population sampled, provided the population is at least 10 times larger than the sample size (which holds for both $5,000 \ge 5,000$ and $500,000 \ge 5,000$).

### Answer 4
a) **Question Wording Bias (Response Bias)**: The leading preamble manipulates the respondent toward voting "Yes."
b) **Undercoverage and Nonresponse Bias**: Calling landlines during work hours omits working adults, students, and mobile-only households from the frame.
c) **Nonresponse Bias**: The 8.5% response rate means nonrespondents may hold systematically different views on alumni satisfaction than respondents.

### Answer 5
1. Sample Mean = $\bar{y}$
2. Population Mean = $\mu$
3. Sample Proportion = $\hat{p}$
4. Population Proportion = $p$
5. Sample Standard Deviation = $s$
6. Population Standard Deviation = $\sigma$

---

## 9. Glossary of Key Terms

*   **Bias**: Any systematic failure of a sampling method to represent its population.
*   **Census**: A sample that consists of the entire population.
*   **Cluster Sample**: A sampling design in which entire heterogeneous subgroups (clusters) are chosen at random and a census is taken within each chosen cluster.
*   **Convenience Sample**: A sample consisting of individuals who are convenient or readily accessible to the researcher.
*   **Nonresponse Bias**: Bias introduced when a large fraction of sampled individuals fail or refuse to respond.
*   **Population**: The entire group of individuals about whom we hope to learn.
*   **Population Parameter**: A numerically valued attribute of a model for a population (e.g., $\mu$, $\sigma$, $p$).
*   **Randomization**: A defense against bias in which each individual is given a fair, random chance of selection.
*   **Representative Sample**: A sample whose statistics accurately reflect the corresponding population parameters.
*   **Response Bias**: Anything in a survey design that influences responses (e.g., leading question wording, interviewer behavior).
*   **Sample**: A subset of a population examined to learn about the larger population.
*   **Sample Size ($n$)**: The number of individuals in a sample, which governs the precision of estimates.
*   **Sample Statistic**: A numerical value calculated from sample data (e.g., $\bar{y}$, $s$, $\hat{p}$).
*   **Sample Survey**: A study that asks questions of a sample drawn from a population.
*   **Sampling Frame**: A list of individuals from which the sample is drawn.
*   **Sampling Variability (Sampling Error)**: The natural variation of sample statistics from sample to sample.
*   **Simple Random Sample (SRS)**: A sampling design where every combination of $n$ elements has an equal chance of selection.
*   **Strata**: Homogeneous subgroups within a population used in stratified sampling.
*   **Stratified Random Sample**: A sampling design where the population is divided into strata and SRSs are drawn from within each stratum.
*   **Systematic Sample**: A sample drawn by selecting individuals systematically (every $k$-th person) after a random start.
*   **Undercoverage**: A sampling scheme that leaves out or underrepresents parts of the population.
*   **Voluntary Response Bias**: Bias introduced when individuals choose whether to participate in a sample.

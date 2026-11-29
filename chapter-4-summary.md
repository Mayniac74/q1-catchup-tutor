# Chapter 4 Study Guide & Tutor Reference: Understanding and Comparing Distributions

## 1. Core Principles of Comparing Distributions

Comparing quantitative distributions across multiple groups or time periods is a foundational task in statistical analysis. While examining a single variable reveals its overall shape, center, and spread, comparing distributions across categories allows analysts to discover associations, evaluate treatment efficacy, and detect structural patterns across sub-populations.

To make meaningful graphical and numerical comparisons, two fundamental rules must be strictly observed:

1. **The Common Scale Condition**: All groups must be displayed along the same physical and numerical scale. Graphing separate groups on independent or auto-scaled axes distorts visual proportions, misleading the viewer regarding relative centers and spreads.
2. **Explicit Comparative Framing**: Statistical descriptions of multiple groups must use comparative language (*higher than*, *more variable than*, *similarly right-skewed*) rather than listing isolated summaries group by group. Merely stating summary statistics for Group A and then separately for Group B without explicit comparative linkage fails the requirements of thorough statistical communication.

The table below outlines the primary graphical displays used to compare quantitative distributions across groups:

| Graphical Display | Optimal Group Capacity | Primary Structural Advantage | Key Limitations |
| :--- | :--- | :--- | :--- |
| **Side-by-Side Boxplots** | Large (5 to 20+ groups) | Outstanding display of medians, IQRs, symmetry, and outliers on a unified vertical or horizontal scale. | Conceals multimodal distribution fine-structure within the central 50% box. |
| **Back-to-Back Stemplots** | Exactly 2 groups | Retains raw data digits while displaying two opposing distributions along a shared central stem. | Unwieldy for sample sizes larger than 100 per group; limited to two groups. |
| **Grouped Histograms** | Small (2 to 4 groups) | Displays detailed shape and modality for each group. | Requires identical horizontal and vertical scales; consumes substantial visual space. |

---

## 2. Graphical Methods for Group Comparisons

### Side-by-Side (Parallel) Boxplots

Side-by-Side Boxplots place parallel boxplots along a single common axis, placing group labels along the perpendicular axis. Because boxplots summarize data using the 5-number summary and IQR fences, aligning them horizontally or vertically permits instant comparative evaluation of central tendencies, spread magnitudes, and outlier locations.

When reading comparative boxplots:
* **Center**: Compare the relative positions of the median lines inside the boxes.
* **Spread**: Compare the heights (or lengths) of the central boxes (IQRs) to evaluate middle-50% variation, and compare overall whisker-to-whisker spans (Ranges) for overall variability.
* **Skewness**: Observe the position of the median line relative to $Q_1$ and $Q_3$, and compare the relative lengths of the upper and lower whiskers.
* **Outliers**: Compare individual outlier points plotted beyond the $1.5 \times \text{IQR}$ fences.

### Back-to-Back Stem-and-Leaf Displays

A back-to-back stem-and-leaf plot uses a single central column of stems to serve two distributions simultaneously. Leaves for the first group extend to the left of the stem, while leaves for the second group extend to the right.

Below is a comparative stemplot of test scores from two different class periods:

```text
Second Period           Third Period
      Stem | Leaf
    2  6 4 |  6  | 
       0 |  7  | 6 8 9
   9 7 5 |  8  | 0 2 3 4 5 7
       1 |  9  | 1 2 4 5
  (Key: 4|6| means 64% in 2nd Period; |6|8 means 68% in 3rd Period)
```

Notice that for the group plotted to the left, leaves increase in magnitude as they extend leftward from the stem. This preserves individual data values while providing an immediate visual comparison of distribution shape and center.

### Grouped Histograms

When using histograms to compare two or more groups, the displays must be stacked vertically or aligned side-by-side with identical horizontal measurement scales and identical vertical relative frequency scales. Using percentage (relative frequency) scales is mandatory when group sample sizes ($n$) differ, preventing larger groups from visually dominating smaller groups simply due to higher raw counts.

---

## 3. Comparative Analysis Framework: Shape, Center, Spread, Outliers

When answering comparative prompts or tutoring students on group comparisons, every response must systematically address four key statistical dimensions using explicit comparative phrasing.

### The Comparative Protocol

1. **Shape**: Compare the modality (unimodal, bimodal, uniform) and symmetry/skewness of each group. State whether groups share similar overall shapes or if one group is skewed while another is symmetric.
2. **Center**: Compare central values directly using medians (if skewed or containing outliers) or means (if unimodal and symmetric). Use numerical values and explicit inequality statements (e.g., *"The median income for Group A (\$62,000) is substantially higher than the median income for Group B (\$45,000)"*).
3. **Spread**: Compare variability using IQRs or standard deviations. Address both the central spread (IQR) and total spread (range). State which group exhibits greater variability.
4. **Outliers and Features**: Identify any specific outliers or clusters in each group, specifying their group identity and numerical values.

The table below summarizes the appropriate comparative vocabulary for statistical descriptions:

| Dimension | Non-Comparative (Incorrect) | Comparative (Correct) |
| :--- | :--- | :--- |
| **Center** | *"Group 1 median is 50. Group 2 median is 65."* | *"Group 2 has a higher median (65) than Group 1 (50), indicating greater typical performance."* |
| **Spread** | *"Group 1 IQR is 12 and Group 2 IQR is 28."* | *"Group 2 exhibits broader variability than Group 1, as evidenced by its larger IQR (28 vs. 12)."* |
| **Shape** | *"Group 1 is right-skewed. Group 2 is symmetric."* | *"While Group 1 is skewed to the right, Group 2 displays a roughly symmetric distribution."* |

---

## 4. Displaying Data Over Time: Timeplots

When quantitative data are recorded sequentially over time (such as monthly temperatures, daily stock prices, or annual enrollment figures), displaying data in a standard histogram or boxplot discards the temporal order of observation. A **timeplot** graphs data against time to reveal temporal trends and dynamic behavior.

### Structure of a Timeplot

* **Horizontal Axis**: Time scale (hours, days, months, years).
* **Vertical Axis**: Quantitative variable of interest.
* **Plotting**: Individual observations are plotted as points and connected with line segments to highlight continuous movement over time.

### Key Visual Patterns in Timeplots

* **Trend**: A persistent, long-term upward or downward movement in the data over extended periods.
* **Seasonality**: Repeated, periodic fluctuations that recur at regular intervals (e.g., increased retail sales every December or higher wind speeds in winter months).
* **Cyclical Fluctuations**: Multi-year oscillations tied to broader economic or environmental cycles.
* **Step Changes**: Sudden, sharp shifts in level resulting from policy changes, interventions, or discrete structural events.

---

## 5. Investigating and Managing Outliers Across Groups

Outliers require careful investigation rather than automatic removal. When comparing groups, an observation that appears typical within the pooled overall dataset may stand out as an extreme outlier when evaluated within its specific subgroup.

### Outlier Decision Protocol

1. **Check for Errors**: Verify whether the outlier represents a data entry error, measurement malfunction, or miscoded category. Correct verified errors immediately.
2. **Investigate Context**: Determine whether the outlier represents a real, extraordinary event (e.g., extreme weather during Hurricane Irene, or an unusual high-speed hydraulic roller coaster like *Formula Rossa*).
3. **Group-Relative Context**: Evaluate whether the outlier is unusual relative to its specific group. A daily wind speed of 6 mph may be typical for February but represents an extreme high outlier for July.
4. **Dual Reporting**: If an outlier is valid and cannot be corrected, perform summary analyses both with and without the outlier included to demonstrate its exact influence on group means and standard deviations.

---

## 6. Common Pitfalls ("What Can Go Wrong?")

1. **Using Inconsistent Scales**: Graphing comparative groups on different vertical or horizontal axes leads to false conclusions regarding relative sizes, centers, and spreads.
2. **Listing Rather Than Comparing**: Summarizing each group in isolation without using comparative conjunctions and relative terms fails to address comparative research questions.
3. **Ignoring Subgroup Context**: Pooling distinct groups into a single histogram can obscure bimodal or multimodal structures created by underlying sub-population differences.
4. **Ignoring Time Order**: Summarizing time-series data solely with boxplots or histograms masks underlying trends, seasonal spikes, and historical shifts.
5. **Silently Dropping Outliers**: Deleting extreme data values to make plots look cleaner removes vital contextual information and distorts statistical findings.

---

## 7. Worked Tutor Scenarios, Review Quiz, and Key Glossary

### Worked Tutor Examples

#### Scenario A: Coffee Mug Heat Retention Test
A study evaluated four container types (CUPPS, Nissan, SIGG, Starbucks) by heating water to $180^\circ\text{F}$, sealing it in a container, and measuring the Temperature Change ($^\circ\text{F}$) after 30 minutes (smaller change means superior insulation).

The 5-number summaries ($^\circ\text{F}$) for temperature loss across the four mugs are:

| Container | Min | $Q_1$ | Median | $Q_3$ | Max | IQR |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **CUPPS** | 6.0 | 6.0 | 8.25 | 14.25 | 18.50 | 8.25 |
| **Nissan** | 0.0 | 1.0 | 2.00 | 4.50 | 7.00 | 3.50 |
| **SIGG** | 9.0 | 11.50 | 14.25 | 21.75 | 24.50 | 10.25 |
| **Starbucks**| 6.0 | 6.50 | 8.50 | 14.25 | 17.50 | 7.75 |

**Comparative Analysis**:
* **Center**: The Nissan mug demonstrated the best insulation performance with the lowest median temperature loss ($2.0^\circ\text{F}$), compared to CUPPS ($8.25^\circ\text{F}$), Starbucks ($8.50^\circ\text{F}$), and SIGG ($14.25^\circ\text{F}$).
* **Spread**: Nissan exhibited the most consistent heat retention with the smallest IQR ($3.5^\circ\text{F}$), whereas SIGG showed the greatest variability ($\text{IQR} = 10.25^\circ\text{F}$).
* **Shape**: All four distributions display slight right-skewness.

#### Scenario B: Roller Coaster Top Speeds (Steel vs. Wooden Track)
Top speeds of 225 steel-track and 32 wooden-track roller coasters were compared:
* **Steel Coasters**: $\text{Median} = 55.0\text{ mph}$, $\text{IQR} = 19.6\text{ mph}$, $\text{Min} = 4.5\text{ mph}$, $\text{Max} = 149.1\text{ mph}$. Multiple high-speed outliers (including *Formula Rossa* at 149.1 mph).
* **Wooden Coasters**: $\text{Median} = 55.95\text{ mph}$, $\text{IQR} = 9.1\text{ mph}$, $\text{Min} = 40.0\text{ mph}$, $\text{Max} = 78.4\text{ mph}$. No extreme outliers.

**Comparative Analysis**:
* **Center**: Wooden and steel coasters have nearly identical median top speeds ($\approx 55-56\text{ mph}$).
* **Spread**: Steel coasters exhibit far greater variability ($\text{IQR} = 19.6\text{ mph}$, $\text{Range} = 144.6\text{ mph}$) than wooden coasters ($\text{IQR} = 9.1\text{ mph}$, $\text{Range} = 38.4\text{ mph}$).
* **Outliers**: Steel coasters include extreme high-speed outliers driven by specialized hydraulic launch mechanisms that wooden coasters cannot support.

---

### Student Self-Check Quiz

#### Question 1
Why is it unacceptable to compare two groups using two histograms if one histogram has a horizontal axis ranging from 0 to 50 and the other ranges from 0 to 500?

#### Question 2
Two classes took the same exam. Class A has a median of 78% and an IQR of 6%. Class B has a median of 78% and an IQR of 18%. Contrast the performance of the two classes.

#### Question 3
What visual feature in a back-to-back stemplot indicates that one group has higher values overall than the other group?

#### Question 4
A student compares daily attendance at a theme park across 12 months using side-by-side boxplots and notices an outlier in October. What step should be taken before deciding to keep or delete this data point?

#### Question 5
How does a timeplot differ from a standard frequency histogram of the same quantitative variable?

---

### Quiz Answer Key

* **Answer 1**: Comparing histograms with different horizontal axis scales violates the Common Scale Condition. Visual comparisons of center, bin alignment, and spread become completely misleading when the physical scales do not match.
* **Answer 2**: While both classes achieved the same median score (78%), Class B displayed three times the variability in score spread ($\text{IQR} = 18\%$) compared to Class A ($\text{IQR} = 6\%$). Class A scored much more consistently around 78%, whereas Class B scores were more widely dispersed.
* **Answer 3**: The group with higher values overall will have its leaves concentrated heavily along the higher stem digits (towards the top or bottom, depending on stem order), whereas the lower group's leaves will cluster around lower stem digits.
* **Answer 4**: The student must investigate the contextual cause of the outlier (e.g., special Halloween event, weather closure, or data entry typo). If valid, it should be retained and noted; if an error, it should be corrected. It must never be deleted silently.
* **Answer 5**: A timeplot graphs quantitative data values in sequential order against time on the horizontal axis to reveal trends and temporal patterns. A histogram discards time order, grouping values into binned frequency counts to show distribution shape.

---

### Glossary of Key Terms

* **Back-to-Back Stemplot**: A stem-and-leaf display comparing two distributions using a single central column of stems with leaves extending to the left and right.
* **Common Scale Condition**: The requirement that comparative graphical displays share identical physical and numerical scale limits.
* **Comparative Language**: Words used to evaluate relative features between distributions (*higher*, *lower*, *more variable*, *similarly skewed*).
* **Parallel (Side-by-Side) Boxplots**: Two or more boxplots aligned along the same numerical scale to facilitate multi-group distribution comparisons.
* **Seasonality**: Periodic, predictable cycles observed in temporal data within regular intervals (e.g., monthly, quarterly).
* **Timeplot**: A graphical display of quantitative data plotted sequentially against time on the horizontal axis.
* **Trend**: Long-term upward or downward directional movement in time-series data.

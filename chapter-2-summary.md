# Chapter 2: Displaying and Describing Categorical Data — Tutor Reference & Study Guide

---

## 1. Core Framework & Fundamental Rules

When exploring categorical data, statistics relies on three cardinal rules: **Make a picture, make a picture, make a picture**. Visual displays reveal patterns, relationships, and unexpected anomalies that raw numerical tables hide.

Before constructing any graphic or statistical summary, students must verify the **Categorical Variable Condition**: the data must consist of counts or percentages of individuals falling into named, non-overlapping categories.

### The Area Principle
The most fundamental design rule for statistical graphics is the **Area Principle**:
> **Area Principle**: In a statistical display, each data value should be represented by an area that is directly proportional to the count or percentage it represents.

#### Common Violations of the Area Principle:
* **Pictograms**: Using 3D images or scaled icons (such as ships, dollar signs, or people) where both length and width scale simultaneously. If height triples, area increases by a factor of 9 ($3^2$), creating a severely exaggerated visual impression.
* **3D Pie Charts & Tilted Displays**: Tilting a pie chart distorts the front slices, making them appear significantly larger than back slices of equal percentage value.

---

## 2. Summarizing a Single Categorical Variable

A **distribution** of a categorical variable lists all possible categories alongside the frequency or relative frequency of cases in each category.

### Frequency and Relative Frequency Tables

| Metric | Definition | Form / Units | Purpose |
| :--- | :--- | :--- | :--- |
| **Frequency Table** | Lists category names alongside the raw count of cases in each category. | Absolute counts ($n$) | Shows exact sample size and category counts. |
| **Relative Frequency Table** | Lists category names alongside the proportion or percentage of total cases. | Percentages (%) or Decimals ($p$) | Enables fair comparisons across datasets of different sizes. |

### Graphical Displays for Single Categorical Variables

```
     BAR CHART                      PIE CHART
   ┌──┐    ┌──┐   ┌──┐            ┌───────────┐
   │  │    │  │   │  │           ╱   Slice 1   ╲
   │  │    │  │   │  │          │   (35%)   ╱   │
   └──┘    └──┘   └──┘           ╲        ╱    ╱
  Cat A   Cat B  Cat C            └───────────┘
  (Gaps between bars)            (Slices = 100%)
```

#### 1. Bar Charts
* **Structure**: Displays vertical or horizontal bars where the height or length of each bar represents the count (Frequency Bar Chart) or percentage (Relative Frequency Bar Chart) of cases.
* **Essential Feature**: Bars **must have spaces between them** to visually signal that the variable is categorical with discrete categories (unlike histograms for quantitative data where bars touch).

#### 2. Pie Charts
* **Structure**: Slices a circle into wedges whose area sizes are proportional to the fraction of the whole represented by each category.
* **Requirement**: The categories must represent non-overlapping parts of a single whole, and the sum of percentages must equal 100%. If respondents can select multiple options (e.g., "Which social media apps do you use?"), a pie chart is invalid.

---

## 3. Two Categorical Variables: Contingency Tables & Proportions

When examining the relationship between two categorical variables, data are organized into a **Contingency Table** (or cross-tabulation).

### Contingency Table Anatomy
Consider a classic survey of 1,008 adults evaluating interest in Super Bowl coverage by gender:

| Response | Men | Women | Total |
| :--- | :---: | :---: | :---: |
| **Game** | 279 | 200 | **479** |
| **Commercials** | 81 | 156 | **237** |
| **Won't Watch** | 132 | 160 | **292** |
| **Total** | **492** | **516** | **1,008** |

* **Cells**: The inner grid entries representing joint counts (e.g., 81 men interested primarily in commercials).
* **Margins**: The rightmost column and bottommost row containing variable totals.

### Distributions in Two-Way Tables

#### 1. Marginal Distribution
The frequency or relative frequency distribution of one variable alone, ignoring the secondary variable. Found exclusively in the **margins** of the table.
$$\text{Marginal \% for Commercials} = \frac{\text{Total Commercials}}{\text{Grand Total}} = \frac{237}{1008} \approx 23.5\%$$

#### 2. Conditional Distribution
The distribution of one variable while **restricting the Who** to a single specific category of the second variable.

$$\text{Conditional \% of Men interested in Commercials} = \frac{\text{Men \& Commercials}}{\text{Total Men}} = \frac{81}{492} \approx 16.5\%$$

$$\text{Conditional \% of Women interested in Commercials} = \frac{\text{Women \& Commercials}}{\text{Total Women}} = \frac{156}{516} \approx 30.2\%$$

### The "Percent of What?" Rule for Denominators

Tutors must train students to parse wording carefully to identify the correct denominator:

| Verbal Formulation | Target Proportion | Correct Formula | Example Calculation |
| :--- | :--- | :--- | :--- |
| **Overall Percentage** | Fraction of the entire sample | $\frac{\text{Cell Count}}{\text{Grand Total}}$ | $\frac{\text{Men \& Commercials}}{\text{Total Sample}} = \frac{81}{1008} \approx 8.0\%$ |
| **Row Percentage** | Fraction of a specific row group | $\frac{\text{Cell Count}}{\text{Row Total}}$ | $\frac{\text{Men \& Commercials}}{\text{Total Commercials}} = \frac{81}{237} \approx 34.2\%$ |
| **Column Percentage** | Fraction of a specific column group | $\frac{\text{Cell Count}}{\text{Column Total}}$ | $\frac{\text{Men \& Commercials}}{\text{Total Men}} = \frac{81}{492} \approx 16.5\%$ |

---

## 4. Comparing Conditional Distributions Graphically

To compare conditional distributions visually across groups, three major plot types are utilized:

```
  SIDE-BY-SIDE BAR CHART          SEGMENTED BAR CHART                MOSAIC PLOT
   100% ┌──┐ ┌──┐                 100% ┌───────┐┌───────┐          100% ┌───────────┐┌──┐
        │  │ │  │                      │Won't  ││Won't  │               │Won't      ││W │
    50% │  │ │  │                  50% ├───────┤├───────┤           50% ├───────────┼──┤
        └──┘ └──┘                      │Comm.  ││Comm.  │               │Comm.      ││C │
        Men  Women                     └───────┴───────┘                └───────────┴──┘
                                         Men     Women                     Men (492)  Women (516)
                                      (Equal width bars)               (Bar width = Group size)
```

### 1. Side-by-Side Bar Charts
* Displays bars for each conditional category grouped together by sub-population.
* **Caution**: Comparing raw counts in side-by-side bar charts can be misleading if group sample sizes are unequal. Always compare **relative frequencies (percentages)**.

### 2. Segmented Bar Charts (Stacked Bar Charts)
* Stacks conditional percentages inside a single bar for each group, reaching a total height of 100%.
* Allows immediate visual comparison of how the proportion of each outcome varies between groups.

### 3. Mosaic Plots
* A modified segmented bar chart where the **width of each column is proportional to the marginal size of that group**.
* **Area Representation**: The total area of each tile is directly proportional to the overall cell count across the entire dataset, adhering strictly to the Area Principle.

---

## 5. Statistical Independence vs. Association

A central analytical question in categorical data is whether two variables share a relationship.

### Definition of Statistical Independence
Two categorical variables are **independent** if the conditional distribution of one variable is identical (or nearly identical, accounting for sample variation) across all categories of the other variable.

$$\text{Variables } A \text{ and } B \text{ are Independent} \iff P(A \mid B_1) = P(A \mid B_2) = P(A \mid B_3) = P(A)$$

### Assessing Association
* **No Association (Independent)**: Knowing the category of Variable $B$ provides **no information** about the likelihood of outcomes for Variable $A$. On a segmented bar chart, all stacked segments align horizontally at identical percentage levels.
* **Association Present (Dependent)**: Conditional distributions differ significantly across groups. The proportion of outcomes changes depending on the category of the secondary variable.

---

## 6. Advanced Analytical Pitfall: Simpson's Paradox

**Simpson's Paradox** occurs when an apparent association between two variables is reversed or completely disappears when data are combined across subgroups.

### Conceptual Mechanism
Simpson's Paradox occurs because an unobserved **lurking/confounding variable** is strongly associated with both the explanatory variable and the response variable, combined with unequal distribution of sample sizes across subgroups.

### Classic Exemplar: Hospital Complications
Consider post-surgical outcome rates at two hospitals:

#### Combined Data (Misleading Aggregate)
* **Large Hospital**: 130 delayed discharges / 1,000 surgeries = **13.0% complication rate**
* **Small Hospital**: 30 delayed discharges / 300 surgeries = **10.0% complication rate**
* *Naive Conclusion*: Small Hospital appears to perform better.

#### Disaggregated Data by Surgery Severity (The Lurking Variable)

| Surgery Type | Large Hospital | Small Hospital |
| :--- | :--- | :--- |
| **Major Surgery** | $\frac{120 \text{ delayed}}{800 \text{ cases}} = \mathbf{15.0\%}$ | $\frac{10 \text{ delayed}}{50 \text{ cases}} = \mathbf{20.0\%}$ |
| **Minor Surgery** | $\frac{10 \text{ delayed}}{200 \text{ cases}} = \mathbf{5.0\%}$ | $\frac{20 \text{ delayed}}{250 \text{ cases}} = \mathbf{8.0\%}$ |

* **True Insight**: Large Hospital has a lower complication rate for **both** Major Surgery ($15\% < 20\%$) and Minor Surgery ($5\% < 8\%$).
* **Why the Paradox Happens**: Large Hospital handles a vastly higher proportion of high-risk Major Surgeries ($80\%$ of its caseload vs. $16.7\%$ at Small Hospital). Combining unequal subgroups pulls Large Hospital's overall average up.

---

## 7. Tutor Troubleshooting & Common Student Misconceptions

| Common Student Error | Root Misconception | Pedagogical Fix & Guidance |
| :--- | :--- | :--- |
| **Using a Histogram for Categorical Data** | Believing all bar graphs are histograms. | Remind students: Categorical data use **Bar Charts** with spaces between bars. Histograms require continuous quantitative data along a numerical axis. |
| **Incorrect Denominators** | Confusing "Percent of $X$ that are $Y$" with "Percent of $Y$ that are $X$". | Teach the "Restricting the Who" rule. The phrase following "Percent of..." defines the denominator. |
| **Summing Non-Mutually Exclusive Categories in Pie Charts** | Assuming any percentage data can form a pie chart. | Verify that categories do not overlap and sum to $100\%$. If survey items allow multiple selections, mandate a bar chart. |
| **Misinterpreting 3D Graphic Areas** | Falling for visual tricks in media graphics. | Apply the **Area Principle**: If visual area scales faster than data magnitude, the display is biased and invalid. |
| **Confusing Association with Causation** | Assuming an observed difference in conditional percentages proves cause. | Emphasize: Observational categorical associations do not prove causation due to potential confounding variables. |

---

## 8. Diagnostic Student Review & Practice Questions

### Section A: Conceptual & Calculation Questions

#### Question 1
A survey of 500 college students recorded their Major (STEM, Humanities, Business) and living arrangements (On-Campus, Off-Campus).

| Major | On-Campus | Off-Campus | Total |
| :--- | :---: | :---: | :---: |
| **STEM** | 120 | 80 | **200** |
| **Humanities** | 90 | 60 | **150** |
| **Business** | 90 | 60 | **150** |
| **Total** | **300** | **200** | **500** |

1. What is the marginal distribution of Major?
2. What percentage of STEM majors live On-Campus?
3. What percentage of On-Campus students are STEM majors?
4. Are Major and Living Arrangement independent? Explain mathematically.

#### Question 2
Explain why a 3D bar graph where the width, depth, and height of the bar all scale with data values violates the Area Principle.

---

### Section B: Answer Key & Tutor Explanations

#### Answer 1
1. **Marginal Distribution of Major**:
   $$\text{STEM} = \frac{200}{500} = 40.0\%, \quad \text{Humanities} = \frac{150}{500} = 30.0\%, \quad \text{Business} = \frac{150}{500} = 30.0\%$$
2. **STEM Majors On-Campus (Column % / Conditional Distribution given STEM)**:
   $$\frac{120}{200} = 60.0\%$$
3. **On-Campus Students who are STEM (Row % / Conditional Distribution given On-Campus)**:
   $$\frac{120}{300} = 40.0\%$$
4. **Independence Check**:
   $$\text{Conditional \% On-Campus for STEM} = \frac{120}{200} = 60.0\%$$
   $$\text{Conditional \% On-Campus for Humanities} = \frac{90}{150} = 60.0\%$$
   $$\text{Conditional \% On-Campus for Business} = \frac{90}{150} = 60.0\%$$
   $$\text{Marginal \% On-Campus Overall} = \frac{300}{500} = 60.0\%$$
   *Conclusion*: **Yes, Major and Living Arrangement are independent** because the conditional distribution of living arrangements is identical ($60\%$ On-Campus, $40\%$ Off-Campus) across all three majors and matches the overall marginal distribution.

#### Answer 2
*Explanation*: If a bar's height, width, and depth all double when data doubles, the volume increases by $2^3 = 8$ times, and the front-facing area increases by $2^2 = 4$ times. Because the visual area grows far faster than the true data proportion ($4 \times$ or $8 \times$ vs $2 \times$), it severely distorts visual perception and violates the Area Principle.

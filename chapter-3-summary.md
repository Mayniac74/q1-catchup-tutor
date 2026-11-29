# Chapter 3 Study Guide & Tutor Reference: Displaying and Summarizing Quantitative Data

## 1. Core Framework and the Quantitative Data Condition

Quantitative data consists of numerical values recorded with known units. Before constructing any statistical display or computing numerical summaries, analysts must verify the **Quantitative Data Condition**: the data values must represent quantitative measurements rather than categorical codes. When numbers serve merely as labels—such as zip codes, policy numbers, or social security numbers—quantitative displays like histograms and summary statistics like means are invalid.

Statistical analysis follows a structured three-step paradigm known as **Think, Show, Tell**:

1. **Think**: Identify the variable of interest, verify the Quantitative Data Condition, state the target question, and report the "W's" of the dataset (Who, What, When, Where, Why, and How).
2. **Show**: Select appropriate graphical displays (histograms, stem-and-leaf plots, dotplots, or boxplots) and calculate the corresponding numerical summaries of center and spread.
3. **Tell**: Interpret the findings in context. Describe the distribution's shape, center, spread, and any unusual features to answer the underlying question clearly.

A foundational rule of data analysis is to always visualize data first. A picture reveals patterns, central tendencies, spreads, and unexpected anomalies that raw numbers or basic summary tables conceal.

---

## 2. Graphical Displays for Quantitative Data

### Histograms

A histogram summarizes quantitative data by dividing the range of values into equal-width bins and counting the number of cases falling into each bin. The heights of the contiguous bars represent these bin counts (frequencies) or percentages (relative frequencies).

The table below summarizes the key operational differences between frequency and relative frequency histograms:

| Display Type | Vertical Axis | Horizontal Axis | Key Application |
| :--- | :--- | :--- | :--- |
| **Frequency Histogram** | Count of cases (Frequency) | Quantitative Variable Bins | Shows absolute distribution volume across bins. |
| **Relative Frequency Histogram** | Percentage of total cases (%) | Quantitative Variable Bins | Enables comparison between datasets of different sample sizes. |

Histograms differ fundamentally from bar charts. Bar charts display categorical data with spaces between bars to indicate separate categories. Histograms display quantitative data along a continuous scale where adjacent bars touch; gaps in a histogram indicate real intervals with no observed data. Bin width selection directly impacts display clarity: bins that are too wide conceal structural details, while bins that are too narrow create noisy, erratic spikes.

### Stem-and-Leaf Displays (Stemplots)

Stem-and-leaf displays show the distribution of a quantitative variable while retaining individual data values. Each numerical observation is split into a "stem" (the leading digit or digits) and a "leaf" (the trailing digit).

```text
Pulse Rates of 24 Women (beats per minute)
Stem | Leaf
  8  | 8 8
  8  | 0 0 0 0 4 4
  7  | 6 6 6 6
  7  | 2 2 2 2
  6  | 8 8 8 8
  6  | 0 4 4 4
  5  | 6
  (Key: 8|8 means 88 bpm)
```

Stemplots can be enhanced using split stems, where each stem digit is repeated to separate leaves into intervals of 0–4 and 5–9. When working with numbers containing three or more digits, values are truncated or rounded to two significant digits before plotting.

### Dotplots

A dotplot places a simple dot along an axis for each observation in the dataset. Dotplots function like horizontal histograms constructed from stacked dots. They are especially useful for smaller datasets or for identifying precise data clusters, such as historical winning times in athletic events.

---

## 3. Describing the Shape of a Distribution

When describing any quantitative distribution, four key attributes must be reported: **Shape**, **Center**, **Spread**, and **Unusual Features**.

### Modality

Modality describes the number of major humps or peaks in a distribution's display:

* **Unimodal**: A distribution with one major peak.
* **Bimodal**: A distribution with two distinct peaks.
* **Multimodal**: A distribution with three or more peaks.
* **Uniform**: A distribution where bin heights are approximately equal, presenting no obvious peak.

Bimodal distributions often indicate that the data combine two distinct sub-populations. For example, race finishing times exhibit a bimodal shape when different weather or course conditions exist across groups.

### Symmetry and Skewness

A distribution is **symmetric** if folding its display along a vertical center line results in matching left and right halves. If a distribution is non-symmetric, it possesses a longer tail on one side:

* **Skewed Right (Positively Skewed)**: The right tail extends further out toward higher values.
* **Skewed Left (Negatively Skewed)**: The left tail extends further out toward lower values.

### Unusual Features

Unusual features highlight data points or structural patterns that warrant special attention:

* **Outliers**: Extreme values standing far away from the body of the distribution. Outliers can represent data entry errors or exceptional phenomena.
* **Gaps**: Spaces along the quantitative axis where no data values occur, separating clusters.

---

## 4. Resistant Summaries of Center and Spread (Skewed or Outlier Data)

When data are skewed or contain outliers, robust (resistant) summary statistics must be used because extreme values do not distort them.

### The Median

The median ($Me$) is the middle value of an ordered dataset, splitting the observations into two equal halves so that 50% fall at or below it and 50% fall at or above it.

For an ordered dataset of size $n$:

$$\text{Position of Median} = \frac{n + 1}{2}$$

* If $n$ is odd, the median is the single value located at position $\frac{n+1}{2}$.
* If $n$ is even, the median is the average of the two middle values at positions $\frac{n}{2}$ and $\frac{n}{2} + 1$.

### Range and Interquartile Range (IQR)

The **Range** measures total dataset span:

$$\text{Range} = \text{Max} - \text{Min}$$

Range is sensitive to extreme values, making it an unreliable sole measure of spread.

The **Interquartile Range (IQR)** measures the span of the middle 50% of the data, defined as the distance between the first quartile ($Q_1$, 25th percentile) and the third quartile ($Q_3$, 75th percentile):

$$\text{IQR} = Q_3 - Q_1$$

Quartiles divide an ordered dataset into four quarters. $Q_1$ is the median of the lower half of the data, and $Q_3$ is the median of the upper half. The IQR is resistant to outliers and skewness.

---

## 5. The 5-Number Summary and Boxplots

### The 5-Number Summary

The 5-number summary provides a comprehensive snapshot of a distribution using five key values:

$$\text{5-Number Summary} = (\text{Min}, Q_1, \text{Median}, Q_3, \text{Max})$$

### Boxplot Construction Algorithm

A boxplot graphically displays the 5-number summary and highlights potential outliers:

1. **Draw Central Box**: Construct a rectangle spanning from $Q_1$ to $Q_3$. Draw a line inside the box at the Median.
2. **Calculate Fences**:
   $$\text{Upper Fence} = Q_3 + 1.5 \times \text{IQR}$$
   $$\text{Lower Fence} = Q_1 - 1.5 \times \text{IQR}$$
   *(Note: Fences are internal boundaries used only for construction and are not drawn on the final plot).*
3. **Draw Whiskers**: Extend whisker lines from the edges of the box ($Q_1$ and $Q_3$) outward to the extreme data values that fall *within* the fences.
4. **Plot Outliers**: Any data value falling beyond either fence is plotted individually as a separate dot or asterisk.

```text
Boxplot Structural Layout:
       Lower Fence                              Upper Fence
       (Q1 - 1.5*IQR)                           (Q3 + 1.5*IQR)
  o        |--------[  Q1  |  Median  |  Q3  ]--------|         o
Outlier           Whisker      Box       Whisker          Outlier
```

---

## 6. Non-Resistant Summaries of Center and Spread (Symmetric Data)

When a distribution is unimodal and symmetric without outliers, non-resistant summary statistics are used because they incorporate precise numerical values from all data points.

### The Mean ($\bar{y}$)

The mean is the arithmetic average of all data values, representing the physical balancing point of the histogram:

$$\bar{y} = \frac{\sum y}{n}$$

Because the mean sums all values, extreme outliers or strong skewness pull the mean heavily in their direction.

### Variance ($s^2$) and Standard Deviation ($s$)

The standard deviation measures average distance of observations from the mean.

$$\text{Sample Variance}: s^2 = \frac{\sum (y - \bar{y})^2}{n - 1}$$

$$\text{Sample Standard Deviation}: s = \sqrt{\frac{\sum (y - \bar{y})^2}{n - 1}}$$

The denominator $n - 1$ represents degrees of freedom correction for sample estimating. Standard deviation retains the original units of measurement. Like the mean, both variance and standard deviation are non-resistant and distorted by outliers.

---

## 7. Selecting Summary Statistics: The Diagnostic Protocol

Selecting statistics depends directly on distribution shape and the presence of unusual features.

The matrix below maps distribution characteristics to their appropriate summary statistics:

| Distribution Condition | Center Statistic | Spread Statistic | Rationale |
| :--- | :--- | :--- | :--- |
| **Skewed or Outliers Present** | Median | Interquartile Range (IQR) | Resistant statistics reflect typical behavior without outlier distortion. |
| **Unimodal, Symmetric, No Outliers** | Mean ($\bar{y}$) | Standard Deviation ($s$) | Utilizes full numeric precision when data are well-behaved. |

### Summary Rules

* Always pair Median with IQR.
* Always pair Mean with Standard Deviation.
* When reporting summaries, include units of measurement and sample size $n$.
* If data exhibit multiple modes, analyze and report sub-groups separately.

---

## 8. Common Pitfalls ("What Can Go Wrong?")

1. **Plotting Categorical Data in a Histogram**: Never draw a histogram for categorical codes. Use a bar chart instead.
2. **Confusing Bar Charts and Histograms**: Bar charts have category gaps; histograms have contiguous bins representing quantitative continuous scales.
3. **Inappropriate Bin Widths**: Avoid overly broad bins that hide features or overly narrow bins that create artificial noise.
4. **False Precision**: Do not report summary statistics to excess decimal places. Report one or two more decimal places than original data.
5. **Computing Summary Statistics on Categorical Codes**: Means of zip codes or social security numbers are invalid.
6. **Forgetting to Sort Data**: Always order data before identifying median or quartiles.
7. **Ignoring Outliers**: Never silently delete outliers; investigate their origin.

---

## 9. Tutor Review Scenarios, Quiz, and Key Glossary

### Worked Tutor Examples

#### Scenario A: Titanic Crew Ages ($n = 891$)
* **Data**: $\text{Min} = 14$, $Q_1 = 25$, $\text{Median} = 31$, $Q_3 = 38$, $\text{Max} = 63$, $\text{IQR} = 13$.
* **Fences Calculation**:
  $$\text{Upper Fence} = 38 + 1.5(13) = 57.5$$
  $$\text{Lower Fence} = 25 - 1.5(13) = 5.5$$
* **Outlier Analysis**: Crew members aged 58, 59, 62, and 63 fall above the upper fence of 57.5 and are classified as outliers.

#### Scenario B: Flight Cancellations Percentages
* **Data**: Monthly percentage of cancelled flights ($1994–2019$). Distribution is strongly right-skewed with extreme outliers (e.g., September 2001 following 9/11 at $>20\%$).
* **Decision**: Report Median ($1.65\%$) and IQR ($1.09\%$) rather than Mean ($1.85\%$) and Standard Deviation ($2.45\%$) because outliers inflate the mean and standard deviation.

---

### Student Self-Check Quiz

#### Question 1
Why is the median preferred over the mean for describing central tendency of home prices in a city?

#### Question 2
A dataset of 25 test scores has $Q_1 = 68$ and $Q_3 = 88$. Calculate the IQR and determine the upper fence boundary for outliers.

#### Question 3
If a distribution is right-skewed, how do the mean and median compare?

#### Question 4
What is the difference between a histogram and a stem-and-leaf plot?

#### Question 5
Calculate the sample mean and sample standard deviation of the following five numbers: $4, 8, 6, 5, 7$.

---

### Quiz Answer Key

* **Answer 1**: Home prices are right-skewed with high-end outliers. The median is resistant to extreme prices, whereas the mean is pulled upward, overstating typical home values.
* **Answer 2**: $\text{IQR} = 88 - 68 = 20$. Upper Fence $= 88 + 1.5(20) = 118$.
* **Answer 3**: The mean is greater than the median ($\bar{y} > Me$) because extreme high values pull the balancing point to the right.
* **Answer 4**: A histogram groups data into bin counts without displaying individual data values. A stem-and-leaf plot shows distribution shape while preserving individual numerical values.
* **Answer 5**:
  * Sum $= 30 \implies \bar{y} = \frac{30}{5} = 6.0$.
  * Deviations $(y - \bar{y})$: $-2, +2, 0, -1, +1$.
  * Squared Deviations: $4, 4, 0, 1, 1 \implies \sum (y - \bar{y})^2 = 10$.
  * Variance $s^2 = \frac{10}{5 - 1} = 2.5$.
  * Standard Deviation $s = \sqrt{2.5} \approx 1.58$.

---

### Glossary of Key Terms

* **5-Number Summary**: A summary consisting of Minimum, $Q_1$, Median, $Q_3$, and Maximum.
* **Bimodal**: A distribution with two prominent peaks.
* **Boxplot**: Graphical display of the 5-number summary using a central box and whiskers.
* **Histogram**: Graph of quantitative data with contiguous equal-width bins and frequency heights.
* **Interquartile Range (IQR)**: Difference between upper and lower quartiles ($Q_3 - Q_1$).
* **Mean ($\bar{y}$)**: Arithmetic average and balancing point of a quantitative distribution.
* **Median**: Middle observation dividing ordered dataset into two equal halves.
* **Outlier**: An observation falling far outside the overall pattern of the distribution.
* **Quantitative Data Condition**: Requirement that data are numerical measurements with units.
* **Resistant Statistic**: Summary statistic insensitive to extreme values or skewness.
* **Skewness**: Direction of the longer tail in a non-symmetric distribution (left or right).
* **Standard Deviation ($s$)**: Square root of variance, measuring average distance from the mean.
* **Stem-and-Leaf Display**: Graphical display showing shape while preserving individual data digits.
* **Unimodal**: Distribution with a single prominent peak.

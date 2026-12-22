A weather app says today's air index is 124 and colours it orange. That number is not a dust concentration. It is an air quality index, AQI, converted from concentration to a common scale so that warnings are easy to give. This chapter converts fine dust, PM2.5, to AQI, looks at why twice the AQI does not mean twice the dust and reads a map of monitoring stations. The station data are invented. [Air quality index, English Wikipedia](https://en.wikipedia.org/wiki/Air_quality_index)

## From concentration to index

PM2.5 means particles 2.5 micrometres or less in diameter. Concentration is measured in micrograms per cubic metre (µg/m³), averaged over 24 hours. This is the part of the US Environmental Protection Agency (EPA) table used in the chapter:

| PM2.5 (µg/m³) | AQI | Level |
| --- | --- | --- |
| 0.0–9.0 | 0–50 | Good |
| 9.1–35.4 | 51–100 | Moderate |
| 35.5–55.4 | 101–150 | Unhealthy for sensitive groups |
| 55.5–125.4 | 151–200 | Unhealthy |

Within each row, AQI rises evenly with concentration. For 45.0 µg/m³, in the third row: AQI = 101 + (150 − 101) × (45.0 − 35.5) / (55.4 − 35.5) ≈ 124.

Countries can set their own thresholds. In Vietnam’s VN_AQI table, PM2.5 at 25, 50 and 80 µg/m³ corresponds to an index of 50, 100 and 150. For the same 45.0 µg/m³, that interpolation gives 50 + 50 × (45 − 25) / 25 = 90, while the American table gives 124. [Decision 1459/QĐ-TCMT on calculating VN_AQI, in Vietnamese](https://cem.gov.vn/storage/news_file_attach/QD%201459%20TCMT%20ngay%2012.11.2019%20AQI.pdf) The EPA has also changed its thresholds over time. Before comparing two AQI figures, check that they use the same table.

## An uneven scale and a map of stations

AQI 50 corresponds to 9.0 µg/m³ and AQI 100 to 35.4 µg/m³. The index doubles but the concentration is nearly 4 times higher. AQI is therefore good for health warnings, but to say how many times the dust has increased you need the concentration.

Air maps often colour a whole city from a few stations. The areas in between are interpolated, not measured. A station beside a main road tells you about the air near that road, which may not hold for a park 2 km away. Before trusting the colour over your own area, find the nearest station and see where it stands and when it measured.

### Exercise G25-E1 · Two stations

Station A measures 20.0 µg/m³ and station B 90.0 µg/m³, both 24-hour averages. Calculate the AQI at each from the table and name the level.

<details>
<summary>Solution G25-E1</summary>

Station A is in the second row: 51 + 49 × (20.0 − 9.1) / 26.3 ≈ 71, moderate. Station B is in the fourth row: 151 + 49 × (90.0 − 55.5) / 69.9 ≈ 175, unhealthy. The concentration at B is 4.5 times that at A, but its AQI is only about 2.5 times higher.

</details>

### Exercise G25-E2 · “Twice as polluted”

A newspaper writes: “AQI rose from 50 to 100, so the air is twice as polluted as yesterday.” Correct the sentence.

<details>
<summary>Solution G25-E2</summary>

“AQI rose from 50 to 100, which means PM2.5 rose from about 9 to about 35 µg/m³, nearly four times as much.” The original applies multiplication to an uneven scale. With AQI, talk only about levels and the advice that goes with them. To say how many times, use the concentration.

</details>

### Exercise G25-E3 · Which average comes first?

In one day the concentration is 10 µg/m³ for the first 12 hours and 60 µg/m³ for the next 12. Find the AQI in two ways: average the concentrations and then convert, and convert each half-day and then average the AQIs. Which fits the definition?

<details>
<summary>Solution G25-E3</summary>

First way: the average is (10 + 60) / 2 = 35 µg/m³, so AQI = 51 + 49 × (35.0 − 9.1) / 26.3 ≈ 99, moderate. Second way: 10 µg/m³ gives about 53 and 60 µg/m³ about 154, averaging about 103, which is already the next level. The table is defined on the 24-hour average concentration, so the first way is right. The two differ because the scale is uneven. But the 99 also hides 12 very dusty hours. Anyone who needs to avoid dust should look at hourly data too.

</details>

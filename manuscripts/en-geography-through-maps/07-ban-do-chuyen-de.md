A choropleth map shades areas by an indicator, such as population density or the share of households with internet access. Dark colours make a strong impression, so the wrong indicator or the wrong class breaks can mislead the viewer. This chapter checks a map shaded by absolute numbers, converts it to rates, and looks at how the class breaks change the picture. The data are simulated. [Choropleth map, English Wikipedia](https://en.wikipedia.org/wiki/Choropleth_map)

## Absolute numbers or rates

Four hypothetical districts have the following numbers of disease cases in a year. East district: 300 cases, 150,000 residents. West district: 120 cases, 30,000 residents. South district: 200 cases, 200,000 residents. North district: 60 cases, 40,000 residents. Shaded by number of cases, East is the darkest. Per 10,000 residents: East 20, West 40, South 10, North 15. West has the highest rate even though it has fewer cases than East. A choropleth map should use rates or densities, because large or populous areas naturally have large numbers.

## Colour classes

With the four rates 10, 15, 20 and 40, two classes split at a break of 18 give East and West the same dark colour. A split at 30 makes only West dark. Both ways are correct with respect to the data, but they tell two different stories. A good map states the break for each class in the legend and gives the reason for choosing the breaks.

### Exercise G07-E1 · Calculating a rate

Add Central district with 90 cases among 60,000 residents. What is its rate per 10,000 residents, and where does it rank among the five districts?

<details>
<summary>Solution G07-E1</summary>

90 / 60,000 × 10,000 = 15. It ties with North district, ranks behind West and East, and above South.

</details>

### Exercise G07-E2 · Small district, small numbers

West district has 30,000 residents. The next year, cases fall from 120 to 90. How much does the rate change, and why do small districts fluctuate so much?

<details>
<summary>Solution G07-E2</summary>

From 40 to 30 per 10,000 residents, a drop of 10 units caused by only 30 cases. In a district with few residents, a change of a few cases makes the rate jump sharply. You can combine several years or report a confidence interval when you compare.

</details>

### Exercise G07-E3 · An incomplete legend

A map has only a “low – high” colour scale with no numbers. Suggest three pieces of information to add.

<details>
<summary>Solution G07-E3</summary>

The indicator being shaded and its unit, such as “cases per 10,000 residents”. The break for each colour class. The year and the data source. Without these three pieces of information, the viewer cannot check the map.

</details>

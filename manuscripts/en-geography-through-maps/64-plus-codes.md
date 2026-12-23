“My house is behind the banyan tree, across the culvert, ask for Mrs Sáu.” Neighbours understand; an ambulance does not. Many lanes in the world have no name. Plus Codes, published in 2014, turn coordinates into a short string of letters and digits that every place has. This chapter opens the string to see what is inside, and looks for the spots where it can lead us astray. [Open Location Code, English Wikipedia](https://en.wikipedia.org/wiki/Open_Location_Code)

## Divide by twenty, and again

Cover the Earth with cells of 20° × 20°. Divide each into 20 × 20 smaller cells, and go on in the same way. Each division needs two characters: one for latitude, one for longitude. With 20 rows and 20 columns, 20 characters are needed:

2 3 4 5 6 7 8 9 C F G H J M P Q R V W X

There are no vowels, so that a code does not happen to spell a word. Characters that are easily confused are left out too, such as 0 and O, or 1 and I.

| Characters | Side of cell | Near the equator |
| ---: | ---: | ---: |
| 2 | 20° | 2,200 km |
| 4 | 1° | 110 km |
| 6 | 0.05° | 5.6 km |
| 8 | 0.0025° | 280 m |
| 10 | 0.000125° | 14 m |

The + always follows the eighth character. A point in central Hanoi, 21.0288° N, 105.8523° E, has the code **7PH72VH2+GW**. Once we know that we are in Hanoi, the first four characters can go: **2VH2+GW Hanoi**.

### Exercise G64-E1 · How wide is your cell?

Calculate the size of a ten-character cell in Hanoi in both directions. Take 1° of latitude ≈ 111.3 km and cos 21° ≈ 0.934. Is it enough to find a house? What about a room on the fifth floor?

<details>
<summary>Solution G64-E1</summary>

North–south: 0.000125 × 111,300 ≈ 13.9 m. East–west: 13.9 × 0.934 ≈ 13.0 m.

It is enough to reach the right gate of most houses, but two narrow town houses 4 m wide may share a cell. An eleventh character brings the cell down to about 3 m.

The code says nothing about height. A room on the fifth floor and one in the basement have the same code. So “floor 5, room 502” still has to be written. The code adds to directions; it does not quite replace them.

</details>

### Exercise G64-E2 · One wrong character

In the code 7PH72VH2+GW, change the second H to J, giving 7PH72VJ2+GW; or change the first H to J, giving 7PJ72VH2+GW. How far does the point move each time, and in which direction? Which error is more dangerous, and which is easier to notice?

<details>
<summary>Solution G64-E2</summary>

Characters in odd places (1st, 3rd, 5th, 7th, 9th) give latitude. J comes just after H in the list, so the point moves one step north.

The second H is the seventh character: one step is 0.0025°, about 280 m. The first H is the third character: one step is 1°, about 111 km.

An error of 111 km sounds worse but is easy to see: the map jumps to another province. With an error of 280 m the courier still finds a house there, and knocks. Small errors often slip through the net for longer. To guard against them, read the code back to the other person and add a landmark that can be seen, such as “green gate beside the bookshop”.

</details>

### Exercise G64-E3 · Neighbours with different codes

Two points, A (20.9999° N, 105.8501° E) and B (21.0001° N, 105.8501° E), have the codes 7PG7XVX2+X2 and 7PH72V22+22. How far apart are they? Use this to mend the sentence: “Similar codes are close together, different codes are far apart.” Then name one thing to think about before posting the code of your home online.

<details>
<summary>Solution G64-E3</summary>

The latitudes differ by 0.0002°, about 22 m. Yet the codes differ from the third character on, because the 21° line runs between the two points. It is like 23:59 and 00:01: two minutes apart, and a different day.

Mended: “Two codes that share many first characters are certainly close. With two different codes we cannot tell: turn them into coordinates and then calculate the distance.” So do not look for neighbours by comparing letters.

On privacy: a full code points to a single cell of about 14 m, almost a house number. Do not post it in public together with your name and photograph. If it is enough to show the area, use a shorter code: six characters, written 7PH72V00+, give only a cell more than 5 km wide.

</details>

# Discovering Exoplanets Using Time Series Analysis In the vast expanse of space, thousands of exoplanets --- planets
orbiting stars beyond our solar system --- have been discovered. One of
the...

::::::::::::::::::::### Discovering Exoplanets Using Time Series Analysis 

There are thousands of exoplanets orbiting stars beyond our solar
system. One of the most fascinating methods astronomers use to detect
these celestial bodies is analyzing the tiny fluctuations in light
emitted by distant stars. 

The most common technique for detecting exoplanets is called the transit
method. It uses the periodic dimming of a star's light when a planet
passes, or "transits," in front of it. This dimming causes a dip in the
star's observed brightness, creating a unique pattern in the light
curve --- a time series representation of the star's brightness over
time.

\


<figcaption><a
href="https://assets.science.nasa.gov/dynamicimage/assets/science/astro/exo-explore/2023/09/656348main_ToV_transit_diag.jpg"
class="markup--anchor markup--figure-anchor"
data-href="https://assets.science.nasa.gov/dynamicimage/assets/science/astro/exo-explore/2023/09/656348main_ToV_transit_diag.jpg"
rel="noopener" target="_blank">Image from NASA</a></figcaption>


\

\

### Key Characteristics of Transit Light Curves:
1.  [**Depth of the Dip**: Indicates the size of the planet relative to
    the star. A larger planet blocks more light, resulting in a deeper
    dip.]
2.  [**Duration of the Transit**: Provides insights into the orbital
    speed and distance of the planet from its star.]
3.  [**Repetition of the Signal**: Suggests the orbital period of the
    planet.]
::::### 2. A Time Series Approach to Light Curve Analysis 

Time series analysis is central to detecting and interpreting these
light curves. Here's how it works:

### Data Collection
Space telescopes like **Kepler**, **TESS**, and the upcoming **James
Webb Space Telescope (JWST)** continuously monitor stars, capturing
light intensity measurements over time. These raw measurements form the
basis of the light curve.

**NASA:**
[https://go.nasa.gov/3O2fmk6](https://go.nasa.gov/3O2fmk6)

**Mikulski Archive:**
[https://bit.ly/3xA7iBM](https://bit.ly/3xA7iBM)

**Kaggle:**
[https://bit.ly/3HHvpBM](https://bit.ly/3HHvpBM)

**My version of the data:**
[**https://bit.ly/find-exoplanets**](https://bit.ly/find-exoplanets)

The Kaggle data has 5,087 rows of observations. 3,197 columns of flux
(power of light) values over time. It finds 37 with exoplanets so it is
a highly imbalanced dataset. 

In my version, I used **AWS Data Wrangler to** reduce the number of
columns and Principal component analysis to deduce the dementionalrity.
I used Synthetic minority oversampling technique (SMOTE) to resamle and
balance the data. 

\

### Data Preprocessing
Astronomical data is often noisy due to:

- Instrumental errors
- Variability in the star's own brightness
- External interferences (e.g., cosmic rays)

To address these issues, preprocessing steps include:

- **Outlier removal**: Eliminating extreme values caused by
  noise.
- **Smoothing**: Applying moving averages or other filters to reduce
  noise.
- **Normalization**: Adjusting the data to a consistent scale for
  comparison.

### Identifying Periodic Signals
The hallmark of a planetary transit is a periodic dip in brightness.
Techniques like **Fourier transforms** and **Lomb-Scargle periodograms**
are used to identify these periodic patterns.
::::### Analyzing Light Curves 

Let's analyze a sample light curve dataset from the **Kepler Space
Telescope** to identify potential exoplanet transits.


<figcaption>My version of the animation from <a
href="https://avanderburg.github.io/tutorial/tutorial2.html"
class="markup--anchor markup--figure-anchor"
data-href="https://avanderburg.github.io/tutorial/tutorial2.html"
rel="noopener" target="_blank">Jason Eastman</a> (made with
matplotlib!)</figcaption>


\

### Importing and Visualizing the Data



### Identifying Dips in Brightness
Using `find_peaks` from SciPy, we can
detect the dips corresponding to potential transits.



### Estimating Orbital Period
To estimate the orbital period of the exoplanet, calculate the time
difference between consecutive transits.


::::### 4. Advanced Techniques: Machine Learning for Transit Detection 

While traditional methods rely on manual or semi-automated techniques,
machine learning models have revolutionized exoplanet detection. Neural
networks, like those used in Google's *AstroNet*, can analyze vast
amounts of light curve data to identify transits more efficiently and
accurately.

### Example Workflow:
1.  [**Feature Extraction**: Time series features (e.g., periodicity,
    amplitude) are computed.]
2.  [**Training a Model**: A convolutional neural network (CNN) is
    trained on labeled light curves (transit vs. non-transit).]
3.  [**Prediction**: The model identifies potential transits in new
    datasets.]
::::### 5. Insights Gained from Time Series Analysis 

Through time series analysis, astronomers have:

- Discovered thousands of exoplanets, including Earth-like planets in
  habitable zones.
- Determined planetary sizes, orbital periods, and even atmospheric
  compositions.
- Studied star-planet interactions, revealing new insights into
  planetary system evolution.
::::### Conclusion 

Exoplanet discovery shows that time series analysis can help solve
cosmic mysteries. By examining fluctuations in light, we can infer the
existence of worlds light-years away. This method expands our
understanding of the universe and demonstrates how time series
techniques can solve complex problems across domains.

\
::::::::::::::::::::::::::::[View original.](https://medium.com/p/17b4f10d4e2e)

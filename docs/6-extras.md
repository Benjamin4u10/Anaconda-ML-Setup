# 6. Extras

## Jupyter Notebook

A notebook runs code piece by piece in the web browser and shows charts on the page. With `(ml)` active and the prompt in the repo folder, run:

```bat
jupyter notebook
```

A browser tab opens. Click **New > Python 3**, type `%run train_model.py` in the first cell, and press **Shift+Enter**. To close the notebook, press **Ctrl+C** in Anaconda Prompt.

## Spyder editor

Spyder is a code editor with a run button; many people find it easier than Notepad. Install it once into the `ml` environment, then start it:

```bat
conda install -c conda-forge spyder
spyder
```

Open `train_model.py` and press **F5** to run it.

## GIS packages

To read and write GeoTIFF rasters and shapefiles in Python, add these packages to the `ml` environment once:

```bat
conda install -c conda-forge geopandas rasterio
```

## A separate environment for another project

Give each project its own environment, so the `ml` environment keeps working:

```bat
conda create -n project2 -c conda-forge python=3.11 scikit-learn xgboost pandas matplotlib
conda activate project2
```

Useful commands:

| Command | What it does |
|---|---|
| `conda env list` | Lists all environments |
| `conda list` | Lists the packages in the active environment |
| `conda deactivate` | Leaves the active environment |
| `conda env remove -n project2` | Deletes an environment |

## Spatial data: test fairly

When the samples are places on a map, a random 30% test makes the model look better than it is. Each test point has neighbours a few metres away that were in the training set and look almost the same, so the model can simply copy them. For map data, also test fairly:

- **Spatial block test.** Hold back whole areas at once, for example blocks of 5 km by 5 km, so no test point has a close neighbour in training.
- **Coordinates-only comparison.** Train a model on nothing but the coordinates and compare its score with the real model's. The gap shows how much of the score comes from location alone.

**Problems?** See [Troubleshooting](troubleshooting.md).

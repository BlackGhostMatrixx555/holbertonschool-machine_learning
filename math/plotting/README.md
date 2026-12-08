# Plotting

Introduction to data visualization using NumPy and Matplotlib.

## Tasks

| File | Description |
| --- | --- |
| [0-line.py](0-line.py) | Cubic line graph |
| [1-scatter.py](1-scatter.py) | Height and weight scatter plot |
| [2-change_scale.py](2-change_scale.py) | Carbon-14 decay on a logarithmic scale |
| [3-two.py](3-two.py) | Comparison of radioactive decay curves |
| [4-frequency.py](4-frequency.py) | Histogram of student grades |
| [5-all_in_one.py](5-all_in_one.py) | Five plots in a 3 by 2 grid |
| [6-bars.py](6-bars.py) | Stacked fruit bar chart |

## Requirements

- Ubuntu 20.04 LTS
- Python 3.9
- NumPy 1.25.2
- Matplotlib 3.8.3
- Pillow 10.3.0
- pycodestyle 2.11.1

Install dependencies in a Python 3.9 virtual environment:

```bash
python3 -m pip install numpy==1.25.2 matplotlib==3.8.3 Pillow==10.3.0 pycodestyle==2.11.1
```

Run an exercise from this directory:

```bash
python3 -c "__import__('0-line').line()"
python3 -c "__import__('5-all_in_one').all_in_one()"
pycodestyle *.py
```

The functions display figures using `plt.show()`. A graphical backend is needed for interactive display. This project also requires a manual QA review.

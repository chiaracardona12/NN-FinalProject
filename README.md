# Battery RUL Prediction

ECE 590 – Neural Networks  
University of Maine, Fall 2026  
Chiara Sofía Cardona

## Project

Remaining Useful Life (RUL) prediction of lithium-ion batteries using
GRU and Transformer models, and comparison with two baseline models.

## Dataset

The dataset is not included in this repository.
Download `SeversonBattery.mat` from:

https://github.com/WenPengfei0823/PINN-Battery-Prognostics

Place the file in the main project folder.

## How to run

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the notebooks in numerical order (01 to 07).

To explore the saved validation results without training the models
again, run `07_GRU_Transformer_Comparison.ipynb` directly.

## Pending work

- ODE-RNN implementation
- Final evaluation on the test set
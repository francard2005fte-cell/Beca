import pandas as pd

df = pd.DataFrame({
    "Longitud": longitud,
    "Phi": phi
})

df.to_csv("nuevo.csv", index=False)
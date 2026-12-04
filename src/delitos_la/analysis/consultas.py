# Define una función llamada top_delitos que filtra las filas de un sexo, las ordena de mayor a menor
# número de delitos y entrega las primeras n.
# Los parámetros de esta función son: df (tabla con sexo_vic y n_delitos); sexo ("F" o "M")
# y n (número de delitos a mostrar; por defecto 3). 
def top_delitos(df, sexo, n=3):
    return (df[df["sexo_vic"] == sexo]
            .sort_values("n_delitos", ascending=False)
            .head(n))


# Define una función llamada areas_50 que filtra las áreas de un sexo, las ordena de mayor a menor número
# de delitos, calcula su porcentaje y porcentaje acumulado, y marca las que concentran el 50%.
# Los parámetros de esta función son: df (tabla con sexo_vic y n_delitos) y sexo ("F" o "M").
def areas_50(df, sexo):
    datos = (df[df["sexo_vic"] == sexo]
             .sort_values("n_delitos", ascending=False)
             .reset_index(drop=True))
    datos["pct"] = 100 * datos["n_delitos"] / datos["n_delitos"].sum()
    datos["pct_acum"] = datos["pct"].cumsum()
    datos["grupo_50"] = (datos["pct_acum"] - datos["pct"]) < 50
    return datos
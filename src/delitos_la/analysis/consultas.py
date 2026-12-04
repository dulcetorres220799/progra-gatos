#Define una función llamada top_delitos que recibe una tabla de datos, el sexo de las víctimas y un número
# filtra las filas de cada sexo, luego ordena de mayor a menor número de delitos 
# y entrega las primeras n. 

def top_delitos(df, sexo, n=3):
    return (df[df["sexo_vic"] == sexo]
            .sort_values("n_delitos", ascending=False)
            .head(n))



#Define una función llamada areas_50 que recibe una tabla de datos y el sexo de las víctimas, 
# crea una nueva tabla llamada datos en donde filtres por los sexos solicitados, luego ordena de mayor a menor número de delitos y reinicia el índice
# calcula el porcentaje de delitos de cada area y su porcentaje acumulado e identifica las areas para alcanzar el 50% de los delitos
# clasifica las areas en "concentran el 50%" y el "resto"

def areas_50(df, sexo):
    datos = (df[df["sexo_vic"] == sexo]
             .sort_values("n_delitos", ascending=False)
             .reset_index(drop=True))
    datos["pct"] = 100 * datos["n_delitos"] / datos["n_delitos"].sum()
    datos["pct_acum"] = datos["pct"].cumsum()
    datos["grupo_50"] = (datos["pct_acum"] - datos["pct"]) < 50
    datos["grupo"] = datos["grupo_50"].map({True: "Concentran el 50 %", False: "Resto"})
    return datos
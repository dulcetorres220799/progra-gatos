#Define una función llamada top_delitos que recibe una tabla, un sexo y un número
# filtra las filas de ese sexo, las ordena de mayor a menor número de delitos 
# y entrega las primeras n. 

def top_delitos(df, sexo, n=3):
    return (df[df["sexo_vic"] == sexo]
            .sort_values("n_delitos", ascending=False)
            .head(n))
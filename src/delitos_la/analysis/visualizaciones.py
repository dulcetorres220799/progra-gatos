import matplotlib.pyplot as plt
import seaborn as sns

# GRAFICAR CONCENTRACION
# Define una función llamada graficar_concentracion que dibuja dos mapas de calor (mujeres y hombres)
# y marca en rojo las áreas que concentran el 50% de los delitos.
# Los parámetros de esta función son: df_muj y df_hom (tablas que entrega areas_50, con nom_area,
# grupo_50 y pct_acum); titulo_muj, titulo_hom y titulo_general (títulos); nota (texto al pie);
# ruta (archivo .png donde se guarda); figsize (tamaño de la figura) y fontsize (tamaño de los títulos).
def graficar_concentracion(df_muj, df_hom, titulo_muj, titulo_hom,
                           titulo_general, nota, ruta, figsize=(9, 8),
                           fontsize=None):

    # Dos colores de la paleta del mapa de calor
    colores = sns.color_palette("YlOrRd", 5)
    colores_grupo = [colores[1], colores[4]]

    fig, axes = plt.subplots(1, 2, figsize=figsize)

    # Panel izquierdo: mujeres
    sns.heatmap(df_muj.set_index("nom_area")[["grupo_50"]].astype(int),
                cmap=colores_grupo, vmin=0, vmax=1, cbar=False,
                annot=df_muj[["pct_acum"]].to_numpy(), fmt=".1f",
                linewidths=0.5, linecolor="white",
                xticklabels=["% acumulado"], ax=axes[0])

    axes[0].set_title(titulo_muj, fontsize=fontsize)
    axes[0].set_ylabel("")
    axes[0].tick_params(axis="y", rotation=0)

    # Panel derecho: hombres
    sns.heatmap(df_hom.set_index("nom_area")[["grupo_50"]].astype(int),
                cmap=colores_grupo, vmin=0, vmax=1, cbar=False,
                annot=df_hom[["pct_acum"]].to_numpy(), fmt=".1f",
                linewidths=0.5, linecolor="white",
                xticklabels=["% acumulado"], ax=axes[1])

    axes[1].set_title(titulo_hom, fontsize=fontsize)
    axes[1].set_ylabel("")
    axes[1].tick_params(axis="y", rotation=0)

    # Título general, nota y fuente
    fig.suptitle(titulo_general)
    fig.text(0.01, -0.04, nota, fontsize=8)

    # Ajustar, guardar y mostrar la gráfica
    fig.tight_layout()
    fig.savefig(ruta, dpi=160, bbox_inches="tight")
    plt.show()


# GRAFICAR DIA HORA
# Define una función llamada graficar_dia_hora que dibuja dos mapas de calor (mujeres y hombres)
# de delitos por día de la semana y hora, con la misma escala de color.
# Los parámetros de esta función son: tabla_muj y tabla_hom (tablas con días en filas y horas en columnas);
# delito_muj y delito_hom (delito en el título de cada panel); titulo_general (título);
# nota (texto al pie) y ruta (archivo .png donde se guarda).
def graficar_dia_hora(tabla_muj, tabla_hom, delito_muj,
                     delito_hom, titulo_general, nota, ruta):

    # Misma escala de color en ambos paneles
    vmax = max(tabla_muj.max().max(), tabla_hom.max().max())

    fig, axes = plt.subplots(2, 1, figsize=(14, 7), sharex=True)

    # Panel superior: mujeres
    sns.heatmap(tabla_muj, cmap="YlOrRd", vmin=0,
                vmax=vmax, linewidths=0.5,
                cbar_kws={"label": "Número de delitos"},
                ax=axes[0])

    axes[0].set_title(f"Víctimas: Mujeres — {delito_muj}")
    axes[0].set_xlabel("")
    axes[0].set_ylabel("Día de la semana")
    axes[0].tick_params(axis="y", rotation=0)

    # Panel inferior: hombres
    sns.heatmap(tabla_hom, cmap="YlOrRd", vmin=0,
                vmax=vmax, linewidths=0.5,
                cbar_kws={"label": "Número de delitos"},
                ax=axes[1])

    axes[1].set_title(f"Víctimas: Hombres — {delito_hom}")
    axes[1].set_xlabel("Hora del día (0 = medianoche)")
    axes[1].set_ylabel("Día de la semana")
    axes[1].tick_params(axis="y", rotation=0)

    # Título general, nota y fuente
    fig.suptitle(titulo_general)
    fig.text(0.01, -0.03, nota, fontsize=8)

    # Ajustar, guardar y mostrar la gráfica
    fig.tight_layout()
    fig.savefig(ruta, dpi=160, bbox_inches="tight")
    plt.show()


# GRAFICAR EVOLUCION
# Define una función llamada graficar_evolucion que dibuja dos gráficas de líneas (mujeres y hombres)
# con el número de delitos por año, una línea por tipo de delito.
# Los parámetros de esta función son: anio_muj y anio_hom (tablas con anio, n_delitos y delito);
# anios (años del eje horizontal); titulo_general (título); nota (texto al pie)
# y ruta (archivo .png donde se guarda).
def graficar_evolucion(anio_muj, anio_hom, anios,
                       titulo_general, nota, ruta):

    fig, axes = plt.subplots(2, 1, figsize=(10, 7),
                             sharex=True, sharey=True)

    # Panel mujeres
    sns.lineplot(data=anio_muj, x="anio", y="n_delitos", hue="delito",
                 marker="o", errorbar=None, ax=axes[0])

    axes[0].set_title("Víctimas: Mujeres")
    axes[0].set_ylabel("")
    sns.move_legend(axes[0], "upper left",
                    bbox_to_anchor=(1.01, 1), title="Tipo de delito")

    # Panel hombres
    sns.lineplot(data=anio_hom, x="anio", y="n_delitos", hue="delito",
                 marker="o", errorbar=None, ax=axes[1])

    axes[1].set_title("Víctimas: Hombres")
    axes[1].set_xlabel("Año de ocurrencia")
    axes[1].set_ylabel("")
    sns.move_legend(axes[1], "upper left",
                    bbox_to_anchor=(1.01, 1), title="Tipo de delito")

    # Configuración de los ejes
    axes[1].set_xticks(anios)
    axes[1].yaxis.set_major_formatter("{x:,.0f}")
    axes[1].set_ylim(bottom=0)

    # Título general, nota y fuente
    fig.suptitle(titulo_general)
    fig.supylabel("Número de delitos registrados")
    fig.text(0.01, -0.03, nota, fontsize=8)

    # Ajustar, guardar y mostrar la gráfica
    fig.tight_layout()
    fig.savefig(ruta, dpi=160, bbox_inches="tight")
    plt.show()


# GRAFICAR TOP DELIOS
# Define una función llamada graficar_top_delitos que dibuja dos gráficas de barras (mujeres y hombres)
# con los delitos más frecuentes y su número de registros.
# Los parámetros de esta función son: df_muj y df_hom (tablas que entrega top_delitos, con delito
# y n_delitos); titulo_general (título); nota (texto al pie) y ruta (archivo .png donde se guarda).
def graficar_top_delitos(df_muj, df_hom, titulo_general, nota, ruta):

    fig, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True)

    # Panel superior: mujeres
    sns.barplot(data=df_muj, x="n_delitos", y="delito", ax=axes[0])
    axes[0].set_title("Víctimas: Mujeres")
    axes[0].set_ylabel("")
    axes[0].bar_label(axes[0].containers[0], fmt="{:,.0f}", padding=3)

    # Panel inferior: hombres
    sns.barplot(data=df_hom, x="n_delitos", y="delito", ax=axes[1])
    axes[1].set_title("Víctimas: Hombres")
    axes[1].set_ylabel("")
    axes[1].set_xlabel("Número de delitos registrados")
    axes[1].bar_label(axes[1].containers[0], fmt="{:,.0f}", padding=3)

    # Eje X: separador de miles y espacio extra para las cifras
    limite = max(df_muj["n_delitos"].max(), df_hom["n_delitos"].max()) * 1.15
    axes[1].set_xlim(0, limite)
    axes[1].xaxis.set_major_formatter("{x:,.0f}")

    # Título general, nota y fuente
    fig.suptitle(titulo_general)
    fig.supylabel("Tipo de delito")
    fig.text(0.01, -0.03, nota, fontsize=8)

    # Ajustar, guardar y mostrar la gráfica
    fig.tight_layout()
    fig.savefig(ruta, dpi=160, bbox_inches="tight")
    plt.show()
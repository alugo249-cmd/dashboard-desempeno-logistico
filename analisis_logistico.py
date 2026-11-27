import pandas as pd
df=pd.read_csv("datos_pedidos_ficticios.csv")
print("Pedidos:",len(df))
print("Entregas a tiempo:",f'{df.entrega_a_tiempo.mean():.1%}')
print("Pedidos completos:",f'{df.pedido_completo.mean():.1%}')
print("OTIF:",f'{(df.entrega_a_tiempo*df.pedido_completo).mean():.1%}')
print("Ciclo promedio:",round(df.dias_ciclo.mean(),2),"días")
print(df.groupby("zona").entrega_a_tiempo.mean().sort_values())

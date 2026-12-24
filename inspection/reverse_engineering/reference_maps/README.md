# Mapas anotados das referências (não versionados)

O repositório é público e as referências não têm autorização de publicação (RG-009), por isso os mapas
com pixels das referências **não** são commitados. Versionamos só as coordenadas
([marcos](../../../engineering/measurements/landmarks_2d.csv) e
[caixas de região](../../../engineering/measurements/region_boxes_2d.csv)) e o gerador.

Para recriar os 12 mapas e as 3 comparações referência × V2 numa pasta fora do repositório, tendo os arquivos originais:

```
python3 scripts/es03/make_reference_maps.py --refs <pasta das referências> --out <pasta privada>
```

O script reconhece cada referência pelo SHA-256 registrado em `master_spec.json`, apenas recorta,
amplia, desenha caixas e pontos, põe imagens lado a lado, e recusa uma saída dentro do repositório. Requer Pillow.

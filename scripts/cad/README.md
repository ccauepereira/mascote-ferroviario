# CAD-00

Executar da raiz. Use um diretório de saída isolado para uma segunda geração. Os scripts criam apenas objetos CAD00 e não abrem malhas do mascote.

```sh
mkdir -p blender/parts/cad00 fabrication/tests/cad00/renders fabrication/tests/cad00/exports
blender -b -t 4 --python-exit-code 1 -P scripts/cad/build.py -- --out . --probe
blender -b -t 4 --python-exit-code 1 -P scripts/cad/build.py -- --out .
blender -b -t 4 --python-exit-code 1 -P scripts/cad/validate.py -- .
blender -b -t 4 blender/parts/cad00/cad00_coupons.blend --python-exit-code 1 -P scripts/cad/export_3mf.py -- fabrication/tests/cad00/exports/cad00_multiobjeto.3mf
```

Use `--variant R_D3_C010` na geração para salvar só a variante solicitada. O catálogo completo com IDs está em [measurements.json](../../fabrication/tests/cad00/measurements.json). R indica circular, D face plana, K chaveta, P plaquinha e T texto. C indica centésimos de milímetro de folga radial em pinos ou lateral por lado em plaquinhas. A indica graus em torno de Z. Z indica centésimos de milímetro da profundidade do rebaixo. S indica centésimos de milímetro do traço nominal. O diâmetro do alojamento circular é o diâmetro do pino mais duas folgas radiais.

O exportador grava 3MF Core em ZIP/OPC com quatro malhas, nomes e propriedades de cor. O leitor externo é executado quando lib3mf está disponível. A auditoria vetorial opcional usa svgpathtools e recebe o caminho privado como argumento. Mantenha a saída SVG e a auditoria detalhada fora do repositório. Veja o [relatório](../../reports/cad_00.md).

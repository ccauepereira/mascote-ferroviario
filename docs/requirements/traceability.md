# Rastreabilidade inicial

PENDING identifica vínculo ou evidência ainda não demonstrados. V2 refere-se a 812f71f e o estado de aprovação inclui c995ce6. O estado parcial cobre somente evidência do blockout, não o aceite de todos os critérios de G2–G4.

| Requisito | Referência e região | Componente / script | Teste e evidência | Agente | Gate | Estado |
| --- | --- | --- | --- | --- | --- | --- |
| RF-001 | ES-01; Geometria | blender/blockout/mascote_blockout_v02.blend; scripts/validate_blockout_v02.py | reports/blockout_v02_validation.md; inspection/blockout_v02/ | Claude | G1 | parcial |
| RF-002 | ES-01; Versionamento | PENDING | PENDING | PENDING | G1 | parcial |
| RF-003 | ES-01; Refino regional | PENDING | PENDING | PENDING | G2 | parcial |
| RF-004 | ES-01; Renderização | blender/blockout/mascote_blockout_v02.blend; scripts/validate_blockout_v02.py | reports/blockout_v02_validation.md; inspection/blockout_v02/ | Claude | G1 | parcial |
| RF-005 | ES-01; Medições | blender/blockout/mascote_blockout_v02.blend; scripts/validate_blockout_v02.py | reports/blockout_v02_validation.md; inspection/blockout_v02/ | Claude | G1 | parcial |
| RF-006 | ES-01; Comparação | blender/blockout/mascote_blockout_v02.blend; scripts/validate_blockout_v02.py | reports/blockout_v02_validation.md; inspection/blockout_v02/ | Claude | G1 | parcial |
| RF-007 | ES-01; Referências | PENDING | PENDING | PENDING | G1 | parcial |
| RF-008 | ES-01; Multipartes | PENDING | PENDING | PENDING | G3 | pendente |
| RF-009 | ES-01; Conectores | PENDING | PENDING | PENDING | G3 | pendente |
| RF-010 | ES-01; Validação | PENDING | PENDING | PENDING | G3 | parcial |
| RF-011 | ES-01; Exportação | PENDING | PENDING | PENDING | G4 | pendente |
| RF-012 | ES-01; Handoff | PENDING | PENDING | PENDING | G1 | parcial |
| RF-013 | ES-01; Contratos estruturados | PENDING | PENDING | PENDING | G2 | pendente |
| RF-014 | ES-01; Revisão multiagente | PENDING | PENDING | PENDING | G2 | parcial |
| RNF-001 | ES-01; Fidelidade | PENDING | PENDING | PENDING | G2 | parcial |
| RNF-002 | ES-01; Reprodutibilidade | PENDING | PENDING | PENDING | G2 | parcial |
| RNF-003 | ES-01; Manutenibilidade | PENDING | PENDING | PENDING | G2 | parcial |
| RNF-004 | ES-01; Testabilidade | PENDING | PENDING | PENDING | G2 | parcial |
| RNF-005 | ES-01; Rastreabilidade | PENDING | PENDING | PENDING | G2 | parcial |
| RNF-006 | ES-01; Compatibilidade | PENDING | PENDING | PENDING | G2 | pendente |
| RNF-007 | ES-01; Integridade | PENDING | PENDING | PENDING | G2 | pendente |
| RNF-008 | ES-01; Economia | PENDING | PENDING | PENDING | G2 | pendente |
| RNF-009 | ES-01; Interoperabilidade | PENDING | PENDING | PENDING | G4 | pendente |
| RNF-010 | ES-01; Portabilidade | PENDING | PENDING | PENDING | G2 | parcial |
| RNF-011 | ES-01; Confiabilidade | PENDING | PENDING | PENDING | G2 | pendente |
| RNF-012 | ES-01; Segurança das alterações | PENDING | PENDING | PENDING | G2 | parcial |
| RNF-013 | ES-01; Qualidade geométrica | blender/blockout/mascote_blockout_v02.blend; scripts/validate_blockout_v02.py | reports/blockout_v02_validation.md; inspection/blockout_v02/ | Claude | G3 | parcial |
| RNF-014 | ES-01; Qualidade de fabricação | PENDING | PENDING | PENDING | G4 | pendente |
| RA-001 | REF-002/003; Crânio e crista | Cabeça • focinho e mandíbula / scripts/v02_anatomy.py | reports/claude_g1_review.md; inspection/blockout_v02/ | Claude | G2 | parcial |
| RA-002 | REF-002/003; Focinho e narinas | Cabeça • focinho e mandíbula / scripts/v02_anatomy.py | reports/claude_g1_review.md; inspection/blockout_v02/ | Claude | G2 | parcial |
| RA-003 | REF-002/003; Olhos e órbitas | Cabeça • focinho e mandíbula; Olho D/E / scripts/v02_anatomy.py | reports/claude_g1_review.md; inspection/blockout_v02/ | Claude | G2 | parcial |
| RA-004 | REF-002/003; Mandíbula | Cabeça • focinho e mandíbula / scripts/v02_anatomy.py | reports/claude_g1_review.md; inspection/blockout_v02/ | Claude | G2 | parcial |
| RA-005 | REF-002/003; Cavidade e gengivas | Cabeça • focinho e mandíbula / scripts/v02_anatomy.py | PENDING | PENDING | G2 | pendente |
| RA-006 | REF-002/003; Dentes obrigatórios | PENDING / PENDING | PENDING | PENDING | G2 | pendente |
| RA-007 | REF-002/003; Pescoço | Cabeça • focinho e mandíbula; Camisa • caixa torácica / scripts/v02_anatomy.py | reports/claude_g1_review.md; inspection/blockout_v02/ | Claude | G2 | parcial |
| RA-008 | REF-002/003; Deltoide e braço | Braço D/E; Camisa • caixa torácica / scripts/v02_anatomy.py | reports/claude_g1_review.md; inspection/blockout_v02/ | Claude | G2 | parcial |
| RA-009 | REF-002/003; Antebraço | Braço D/E / scripts/v02_anatomy.py | reports/claude_g1_review.md; inspection/blockout_v02/ | Claude | G2 | parcial |
| RA-010 | REF-002/003; Mãos | Punho fechado D/E / scripts/v02_anatomy.py | reports/claude_g1_review.md; inspection/blockout_v02/ | Claude | G2 | parcial |
| RA-011 | REF-002/003; Pernas | Perna D/E / PENDING | PENDING | PENDING | G2 | pendente |
| RA-012 | REF-002/003; Panturrilhas | Perna D/E; Meião D/E / PENDING | PENDING | PENDING | G2 | pendente |
| RA-013 | REF-002/003; Camisa | Camisa • caixa torácica / scripts/v02_anatomy.py | PENDING | PENDING | G2 | pendente |
| RA-014 | REF-002/003; Shorts | Shorts • pelve e coxas / scripts/v02_anatomy.py | PENDING | PENDING | G2 | pendente |
| RA-015 | REF-002/003; Meiões | Meião D/E / PENDING | PENDING | PENDING | G2 | pendente |
| RA-016 | REF-002/003; Chuteiras | Chuteira D/E / PENDING | PENDING | PENDING | G2 | pendente |
| RA-017 | REF-002/003; Cauda | Cauda / scripts/v02_anatomy.py | reports/claude_g1_review.md; inspection/blockout_v02/ | Claude | G2 | parcial |
| RM-001 | ES-01; Escala | blender/blockout/mascote_blockout_v02.blend; scripts/validate_blockout_v02.py | reports/blockout_v02_validation.md; inspection/blockout_v02/ | Claude | G4 | parcial |
| RM-002 | ES-01; Material | PENDING | PENDING | PENDING | G4 | pendente |
| RM-003 | ES-01; Espessura | PENDING | PENDING | PENDING | G3 | pendente |
| RM-004 | ES-01; Sólidos | PENDING | PENDING | PENDING | G3 | parcial |
| RM-005 | ES-01; Orientação e suportes | PENDING | PENDING | PENDING | G3 | pendente |
| RM-006 | ES-01; Divisão | PENDING | PENDING | PENDING | G3 | pendente |
| RM-007 | ES-01; Encaixes | PENDING | PENDING | PENDING | G3 | pendente |
| RM-008 | ES-01; Resistência | PENDING | PENDING | PENDING | G4 | pendente |
| RM-009 | ES-01; Colagem | PENDING | PENDING | PENDING | G4 | pendente |
| RM-010 | ES-01; Cores | PENDING | PENDING | PENDING | G4 | pendente |
| RM-011 | ES-01; Estabilidade | PENDING | PENDING | PENDING | G4 | pendente |
| RM-012 | ES-01; Compatibilidade física | PENDING | PENDING | PENDING | G4 | pendente |
| RM-013 | ES-01; Fatiamento e ensaios | PENDING | PENDING | PENDING | G4 | pendente |
| RM-014 | ES-01; Arquivos | PENDING | PENDING | PENDING | G4 | pendente |
| RG-001 | ES-01; Origem | PENDING | PENDING | PENDING | G1 | parcial |
| RG-002 | ES-01; Preservação | PENDING | PENDING | PENDING | G1 | parcial |
| RG-003 | ES-01; Escopo | PENDING | PENDING | PENDING | G2 | parcial |
| RG-004 | ES-01; Evidência | PENDING | PENDING | PENDING | G2 | parcial |
| RG-005 | ES-01; Handoff | PENDING | PENDING | PENDING | G2 | parcial |
| RG-006 | ES-01; Concorrência | PENDING | PENDING | PENDING | G2 | pendente |
| RG-007 | ES-01; Testemunho | PENDING | PENDING | PENDING | G2 | parcial |
| RG-008 | ES-01; Autoridade estética | PENDING | PENDING | PENDING | G1 | parcial |
| RG-009 | ES-01; Referências | PENDING | PENDING | PENDING | G1 | parcial |
| RG-010 | ES-01; Mudança de requisitos | PENDING | PENDING | PENDING | G2 | pendente |
| RG-011 | ES-01; Papéis | PENDING | PENDING | PENDING | G2 | parcial |

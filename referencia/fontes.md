# Fontes oficiais e cópias locais

Repositório de referência: [validador-xml-fiscal](https://github.com/damianrey/validador-xml-fiscal), usado a partir de um clone local (abaixo, `REPO`).
Documentos de terceiros baixados pelo usuário: `REPO/dados_moc/` (no .gitignore, não redistribuir).
**Downloads exigem permissão explícita do usuário**: diga arquivo, origem e tamanho; em geral ele baixa à mão.

## Onde cada coisa é publicada

| O quê | Onde | Formato |
|---|---|---|
| Schemas NF-e/NFC-e (PL_xxx.zip), NTs, MOC | Portal Nacional da NF-e (www.nfe.fazenda.gov.br/portal), Documentos | zip com XSD; PDF |
| Schemas e NTs do CT-e | Portal do CT-e (Documentos) | zip com XSD; PDF |
| cClassTrib, CST IBS/CBS, cCredPres | Informes Técnicos "IT 2025.002" no Portal NF-e | xlsx (abas por tabela) |
| NCM vigente/futura | Portal Único Siscomex, classificação fiscal | JSON e xlsx (`Tabela_NCM_Vigente_AAAAMMDD.json`) |
| NCM × uTrib para exportação | Siscomex | xlsx (vigência 2021-10-01) |
| Municípios IBGE | `https://servicodados.ibge.gov.br/api/v1/localidades/municipios` | JSON (API pública) |
| Imposto Seletivo (tabelas dos Anexos I/II) | ainda "a ser publicada" (dez/2026) | — |
| Combustíveis monofásicos (adRem, pBioObrig, ANP) | não localizada pública (dez/2026) | — |
| cBenef por UF, CEST, CFOP com indicadores (indRetor, indRemes, indComb) | tabelas de apoio do Portal NF-e / Confaz | não embutidas no REPO |

## Cópias locais (REPO/dados_moc)

- `Manual de Orientação ao Contribuinte - MOC - versão 7.0 - NF-e e NFC-e.pdf`, `ANEXO I - Leiaute e Regra de Validação - NF-e e NFC-e.pdf` (regras e códigos), `MOC_Anexo_II_DANFE.pdf` (medidas em `danfe-medidas.md`).
- `anexo1.txt`: Anexo I já extraído para texto.
- NTs: 2025.002 v1.61 (RTC, a principal), 2026.005 (Simples Nacional RTC), 2026.006 (vinculação de pagamento), 2026.007 (NF-e sem IE / contribuinte exclusivo IBS/CBS), 2026.008 (valor líquido), 2026.009 (CFOP), 2026.010 (DANFE RTC), 2026.011 (eventos RTC), 2026.001 (PAA), 2026.002/003 (DANFE simplificado), 2026.004 (CNPJ alfa no schema), 2025.001 (QR Code NFC-e v3), 2024.003 (agro), 2023.002/003, 2021.003 (GTIN), 2018.005, 2014.001 (EPEC), 2014.002 (distribuição DF-e, CNPJ alfa).
- `Tabela IT 2025.002 v.1.71 - cClassTrib.xlsx`, `IT 2025.002 v.1.70 - cCredPres.xlsx`.
- `Tabela_NCM_*_20261213.json/xlsx` (Vigente e SUBITEM; a "Futura" veio vazia), tabela NCM×uTrib 2021.
- `PL_010i_v1.02.zip` (idêntico byte a byte ao pacote da NT 2025.002 v1.60).

## Já processado no REPO (reaproveitar antes de reprocessar)

- `base_embutida/schemas/`: PL_010h_v1.03, PL_010i_v1.02 (NF-e com RTC), PL_CTe_400_NT2026_004_RTC_v1.01.
- `base_embutida/tabelas/*.csv` + `fontes.json` (fonte/vigência por tabela): uf, municipios, ncm, ncm_utrib_exportacao, cst_ibscbs, cclasstrib, cred_pres. Gerado `base_embutida/tabelas.db` (SQLite) por `tools/gerar_tabelas_db.py`.
  - `cclasstrib.csv`: cclasstrib, cst, nome, tipo_aliquota, predibs, predcbs, ind_gtribregular, ind_gcredpresoper, ind_gmonopadrao, ind_gmonoreten, ind_gmonoret, ind_gpbiodiferenca, ind_gestornocred, tprbsn, tpdoacao, inicio, fim, indnfe, indnfce.
  - `cred_pres.csv`: ccredpres, descricao, apropria_nf, inddeduzcredpres, ind_gcbscredpres, ind_gibscredpres, cclasstrib_ref, inddecpag, indnfe, indnfce.
- `tools/importar_tabelas_rtc.py PASTA`: planilhas IT 2025.002 → CSV (sem openpyxl, usa `xlsx_simples`).
- `base_embutida/rejeicoes/nfe.json`: catálogo de **971 códigos** de rejeição (MOC 7.0 Anexo I + NTs 2025.001, 2025.002, 2026.002, 2026.007, 2026.008). Cada ocorrência: codigo, campo (id da regra, ex. `UB12-10`), mensagem, modelo, regra (texto), aplic, pagina, fonte, versao, arquivo; `classe` = offline/online/servico (heurística).
- `docs/superpowers/specs/2026-12-12-rejeicoes-moc7-levantamento.md`: tabela código × mensagem × fonte × classe × implementado.
- `src/validador/regras/nfe/*.py`: ~490 rejeições já implementadas como funções testadas (cada uma cita a fonte). Consulte antes de reimplementar uma regra.
- `tests/fabrica.py::montar_nfe(...)`: gerador de NF-e sintética para testes.

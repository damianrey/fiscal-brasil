---
name: fiscal-brasil
description: Use when a project touches Brazilian tax documents or tax rules - NF-e, NFC-e, CT-e, DANFE, SEFAZ rejection codes (cStat/rejeição), XSD schemas (PL_xxx), Notas Técnicas (NT), MOC, chave de acesso, CNPJ alfanumérico, ICMS/IPI/PIS/COFINS, Reforma Tributária (IBS, CBS, Imposto Seletivo, cClassTrib, CST IBS/CBS, crédito presumido, monofásico), NCM/CFOP/CEST tables, XML signature (XMLDSig) or validating/generating fiscal XML.
---

# Fiscal Brasil (NF-e / NFC-e / CT-e / Reforma Tributária)

## Princípio

**Toda afirmação fiscal vem de uma fonte oficial versionada: XSD do PL, NT (versão + id da regra) ou MOC.** Memória de modelo acerta muito, mas erra justo nos nomes de campo e nas datas, e a SEFAZ rejeita por um caractere. Confira no XSD/NT antes de codar e cite a fonte no código.

Material de referência já levantado (não refaça):
- `referencia/fontes.md`: onde cada documento/tabela é publicado, cópias locais (pasta `dados_moc/` do repositório de referência, fora do Git), tabelas já convertidas, catálogo de 971 rejeições.
- `referencia/leiaute-nfe-rtc.md`: árvore oficial de `IBSCBS`, `IS`, `IBSCBSTot` e campos novos de ide/prod/det/total (PL_010i_v1.02).
- `referencia/danfe-medidas.md`: medidas do DANFE retrato (MOC Anexo II).
- `scripts/arvore_xsd.py <elemento> <pasta_PL>`: árvore de qualquer elemento de um PL (lxml).
- `scripts/digitos.py`: DV da chave, CNPJ (numérico e alfanumérico) e CPF.
- `scripts/xlsx_simples.py`: lê as planilhas oficiais (.xlsx) sem openpyxl.

Os dados (PLs, CSVs, catálogo de rejeições, PDFs) ficam no repositório de referência [validador-xml-fiscal](https://github.com/damianrey/validador-xml-fiscal) (clone local), não na skill. Num projeto novo, **copie** os arquivos necessários para dentro dele, junto com a fonte e a vigência (`fontes.json`). Não aponte para o caminho do outro repositório em código de produção.

## Antes de escrever uma regra ou um campo

1. **Nome e caminho do campo**: rode `python scripts/arvore_xsd.py <campo> <pasta_PL>`. Não escreva XPath de memória. Nomes iguais mudam de filhos conforme o grupo (ver Armadilhas).
2. **Texto da regra**: procure o código no catálogo `base_embutida/rejeicoes/nfe.json` do repositório de referência e leia a regra inteira na NT/MOC. O texto do catálogo pode estar truncado (colunas do PDF). **A prosa da NT também erra nomes de campo** (ex.: a W59f-10/1176 fala em `gEstornoCred/vIBS`, que não existe): o XSD do PL é a fonte de verdade para nomes; a NT, para a lógica e a tolerância.
3. **Já existe?** Procure o código em `validador-xml-fiscal/src/validador/regras/nfe/` (`grep '"1234"'`).
4. **Vigência**: a regra vale a partir da data de produção da NT, avaliada pela `dhEmi` do documento, não pela data de hoje.
5. **Teste**: um XML que dispara e um que não dispara, com XML sintético. Nunca XML real de cliente no repositório.

## Referência rápida

**Chave de acesso (44)**: cUF(2) AAMM(4) CNPJ/CPF(14) mod(2) série(3) nNF(9) tpEmis(1) cNF(8) cDV(1). DV módulo 11, pesos 2..9 da direita para a esquerda, resto 0/1 → 0. Série 910–969 = emitente CPF (CPF nas 11 últimas posições do campo de 14). tpEmis=3 (NFF): 5º dígito do nNF diz 1=CNPJ, 2=CPF.

**CNPJ alfanumérico** (NT 2026.004, a partir de jul/2026): 12 posições `[0-9A-Z]` + 2 DV numéricos; valor do caractere = `ord(c) - 48` (A=17 … Z=42); mesmo módulo 11. A regex `\d{14}` passa a recusar CNPJ válido.

**Modelos**: 55 NF-e, 65 NFC-e, 57 CT-e, 67 CT-e OS, 58 MDF-e. Namespaces `http://www.portalfiscal.inf.br/nfe` e `.../cte`. Layout atual 4.00.

**cUF**: 11 RO, 12 AC, 13 AM, 14 RR, 15 PA, 16 AP, 17 TO, 21 MA, 22 PI, 23 CE, 24 RN, 25 PB, 26 PE, 27 AL, 28 SE, 29 BA, 31 MG, 32 ES, 33 RJ, 35 SP, 41 PR, 42 SC, 43 RS, 50 MS, 51 MT, 52 GO, 53 DF (99 = exterior em tabelas de UF).

**Assinatura**: XMLDSig enveloped, C14N 1.0, `Reference URI="#NFe<chave>"`; digest divergente = XML alterado depois de assinado. `protNFe/infProt/digVal` = DigestValue da assinatura.

**Reforma Tributária** (LC 214/2025; confirme as alíquotas na lei e nas resoluções):
- 2026: teste, CBS 0,9% e IBS 0,1%.
- 2027: CBS plena, PIS/Cofins extintos, Imposto Seletivo começa. **Regras de validação RTC da NF-e em produção a partir de 2027-01-01** (algumas com datas próprias na NT, ex. 1137 em 26/04/2027, 1281 em 01/03/2027).
- 2029–2032: IBS sobe e ICMS/ISS caem 10% ao ano.
- 2033: ICMS/ISS extintos.

**Monofásico de combustíveis** (NT 2025.002 v1.61): o IBS é ad valorem até 2028 e ad rem a partir de 2029. A CBS é ad valorem até 2026 e ad rem a partir de 2027. Grupos `gIBSMonoAdRem`/`gIBSMonoAdValorem`/`gCBSMonoAdRem`/`gCBSMonoAdValorem`, subgrupos `gMonoPadrao`, `gMonoReten`, `gMonoRet`, `gpBioDiferenca`.

**Tabelas da RTC**: `cClassTrib` define quais grupos são obrigatórios ou proibidos. Use as colunas `ind_gTribRegular`, `ind_gCredPresOper`, `ind_gMono*` e `ind_gEstornoCred`, e as colunas de percentual de redução `pRedIBS`/`pRedCBS`. O `CST` define `ind_gRed`, `ind_gDif` etc. O `cCredPres` define quais grupos IBS/CBS de crédito presumido valem e se exige `xDecPag`. Todas vêm em xlsx do IT 2025.002 e mudam de versão com frequência; guarde a versão e a vigência de cada uma.

## Armadilhas reais (todas já custaram retrabalho)

| Armadilha | Certo |
|---|---|
| `gEstornoCred` do item com `vIBS`/`vCBS` | `vIBSEstCred`, `vCBSEstCred`, `dPerda` (item); total idem sem dPerda |
| `tpOperGov` em `ide` | `ide/gCompraGov/tpOperGov` (com tpEnteGov, pRedutor, refDFeAnt) |
| `gPagAntecipado` tem um formato só | em `ide`: `refNFe[1..99]`; em `det`: `gRefNFe[1..99]/refNFe` |
| `tpCredPresIBSZFM` dentro de IBSCBS | é `prod/tpCredPresIBSZFM` (I05k); o grupo `IBSCBS/gCredPresIBSZFM` também tem um |
| `gTribRegular` direto em IBSCBS | `IBSCBS/gIBSCBS/gTribRegular` |
| `gALCZFMCBS` em IBSCBS | `IBSCBS/gIBSCBS/gCBS/gALCZFMCBS` |
| Total do monofásico | `IBSCBSTot/gMono`; por item `vTotIBSMonoItem`/`vTotCBSMonoItem` |
| Total de crédito presumido | `IBSCBSTot/gIBS/vCredPres` e `gCBS/vCredPres` = soma de `IBSCBS/gCredPresOper/g(IBS|CBS)CredPres/vCredPres` |
| Somar só `vCredPres` | o total também tem `vCredPresCondSus` (crédito em condição suspensiva), somado à parte a partir do mesmo campo dos itens |
| `pdftotext -layout` no MOC/NT | as colunas (campo · regra · código · mensagem) se embaralham entre linhas vizinhas: código de uma regra cola na mensagem de outra. Confira cada código no PDF antes de implementar; o texto de regra longa pode vir truncado |
| Teste RTC com `dhEmi` de 2026 | a regra não roda (vigência 2027); use `dhEmi` 2027-02-10 (monofásico ad rem: 2029) |
| Teste com `competApur`/datas comparadas a "hoje" | datas no futuro relativo a hoje mudam o resultado com o tempo; use meses passados |
| PLs novos sem `procNFe`/`enviNFe` | os PLs recentes de NF-e não trazem `procNFe_v4.00.xsd` e `enviNFe_v4.00.xsd`; copiar do PL anterior |
| Python do sistema sem lxml | usar o venv do projeto |

## Decisões de projeto do validador

- Falso positivo de rejeição é o pior defeito: regra sem fonte oficial clara não recebe código SEFAZ, vira AVISO sem código.
- Regra "a critério da UF" ou "implementação opcional": aplicar mostrando a fonte, ou deixar como aviso, conforme o projeto. Pergunte ao usuário se o projeto não disser.
- Regra que depende de dado que só a SEFAZ tem (cadastro, duplicidade, situação, prazo, consulta a outro documento, CSC) fica fora do escopo offline.
- Regra que depende de tabela ausente não emite achado (não chute).
- Tudo offline. XMLs de clientes não saem da máquina e não entram no Git.

## Erros comuns

- Implementar a partir da mensagem curta do código, sem ler a regra (exceções mudam tudo: devolução finNFe=4, CFOP de retorno, NFC-e, tpNFCredito/tpNFDebito).
- Comparar decimais sem a tolerância da regra (0,01 por item é o usual; algumas aceitam 0,04 ou mais).
- Usar `float` para valores: use `Decimal`.
- Achar que um código de rejeição vale para NF-e e NFC-e sem olhar a coluna Modelo.

# fiscal-brasil

Skill para o [Claude Code](https://docs.claude.com/en/docs/claude-code) sobre documentos fiscais eletrônicos brasileiros: NF-e, NFC-e, CT-e, DANFE, rejeições da SEFAZ e Reforma Tributária (IBS, CBS e Imposto Seletivo).

O princípio da skill é que toda afirmação fiscal precisa vir de uma fonte oficial versionada: o XSD do PL, a Nota Técnica (versão e id da regra) ou o MOC. Modelos de IA acertam muito de memória, mas erram justamente em nomes de campo e datas de vigência, e a SEFAZ rejeita por um caractere.

## O que tem aqui

- `SKILL.md`: como consultar as fontes antes de escrever uma regra, referência rápida (chave de acesso, CNPJ alfanumérico, cUF, assinatura XMLDSig, cronograma da Reforma Tributária) e uma tabela de armadilhas reais dos leiautes da RTC.
- `referencia/fontes.md`: onde cada documento e tabela oficial é publicado.
- `referencia/leiaute-nfe-rtc.md`: árvore oficial dos grupos `IBSCBS`, `IS` e `IBSCBSTot` da NF-e (PL_010i_v1.02).
- `referencia/danfe-medidas.md`: medidas do DANFE retrato (MOC, Anexo II).
- `scripts/arvore_xsd.py`: mostra a árvore de qualquer elemento de um pacote de schemas (requer `lxml`).
- `scripts/digitos.py`: dígitos verificadores da chave de acesso, do CNPJ (numérico e alfanumérico) e do CPF.
- `scripts/xlsx_simples.py`: lê as planilhas oficiais (.xlsx) sem `openpyxl`.

Os schemas, as tabelas convertidas e o catálogo de rejeições ficam no repositório [validador-xml-fiscal](https://github.com/damianrey/validador-xml-fiscal), que a skill usa como referência.

## Instalação

```bash
git clone https://github.com/damianrey/fiscal-brasil ~/.claude/skills/fiscal-brasil
```

O Claude Code carrega a skill sozinho quando o assunto é fiscal.

## Aviso

Material de apoio ao desenvolvimento, não orientação tributária. Confira sempre a versão vigente das NTs e das tabelas no Portal Nacional da NF-e. Documentos de terceiros (MOC, NTs, planilhas) não são redistribuídos aqui.

## Licença

MIT

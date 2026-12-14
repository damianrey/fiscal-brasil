# Leiaute NF-e 4.00 com a Reforma Tributária (PL_010i_v1.02 = NT 2025.002 v1.60)

Gerado por `scripts/arvore_xsd.py` a partir dos XSD oficiais. `|` = alternativa (xs:choice); `[min..max]` quando não é 1..1. Para outro PL, rode o script de novo: nomes mudam entre versões da NT.

## Campos novos fora do grupo IBSCBS

- `ide`: `cMunFGIBS`, `tpNFDebito`, `tpNFCredito`, `dPrevEntrega`, `gCompraGov` (tpEnteGov, pRedutor, tpOperGov, refDFeAnt[0..99]), `gPagAntecipado/refNFe[1..99]`.
- `prod`: `tpCredPresIBSZFM` (I05k), `vUnComLiq`/`vProdLiq` (NT 2026.008), `indBemMovelUsado`, `nDPI`, `cAtivSN`.
- `det`: `vItem`, `DFeReferenciado[0..99]` (chaveAcesso, nItem, indRefPerda), `gPagAntecipado/gRefNFe[1..99]/refNFe`.
- `imposto/ICMS/ICMSPrevistoPagtoAntecip` (NB01).
- `total`: `vProdLiqTot`, `ISTot/vIS`, `IBSCBSTot`, `vNFTot`.

## IBSCBS

```
# dentro de: imposto < det < infNFe < TNFe
IBSCBS [0..1]
  CST
  cClassTrib
  indDoacao [0..1]
  |gIBSCBS
    vBC
    gRedBC [0..1]
      vRedBCIBS [0..1]
      vRedBCCBS [0..1]
    gIBSUF
      pIBSUF
      gDif [0..1]
        pDif
        vDif
      gDevTrib [0..1]
        pDevTrib [0..1]
        vDevTrib
      gRed [0..1]
        pRedAliq
        pAliqEfet
      vIBSUF
    gIBSMun
      pIBSMun
      gDif [0..1]
        pDif
        vDif
      gDevTrib [0..1]
        pDevTrib [0..1]
        vDevTrib
      gRed [0..1]
        pRedAliq
        pAliqEfet
      vIBSMun
    vIBS
    gCBS
      pCBS
      indTransicao408 [0..1]
      gDif [0..1]
        pDif
        vDif
      gDevTrib [0..1]
        pDevTrib [0..1]
        vDevTrib
      gRed [0..1]
        pRedAliq
        pAliqEfet
      gALCZFMCBS [0..1]
        tpALCZFMCBS
        nProcSuframa [0..1]
        pAliqEfetRegCBS
        vTribRegCBS
      vCBS
    gTribRegular [0..1]
      CSTReg
      cClassTribReg
      pAliqEfetRegIBSUF
      vTribRegIBSUF
      pAliqEfetRegIBSMun
      vTribRegIBSMun
      pAliqEfetRegCBS
      vTribRegCBS
    gTribCompraGov [0..1]
      pAliqIBSUF
      vTribIBSUF
      pAliqIBSMun
      vTribIBSMun
      pAliqCBS
      vTribCBS
  |gIBSCBSMono
    |gIBSMonoAdRem [0..1]
      gMonoPadrao [0..1]
        qBCMono
        adRemIBS
        vIBSMono
      gMonoReten [0..1]
        qBCMonoReten
        adRemIBSReten
        vIBSMonoReten
      gMonoRet [0..1]
        vIBSMonoRet
      gpBioDiferenca [0..1]
        qBCBioComb
        vIBSDiferenca
    |gIBSMonoAdValorem [0..1]
      gMonoPadrao [0..1]
        vBCMono
        pAliqMonoUF
        vIBSMonoUF
        pAliqMonoMun
        vIBSMonoMun
        vIBSMono
      gMonoReten [0..1]
        vBCMonoReten
        pAliqMonoReten
        vIBSMonoReten
      gMonoRet [0..1]
        vIBSMonoRet
      gpBioDiferenca [0..1]
        qBCBioComb
        vIBSDiferenca
    |gCBSMonoAdRem [0..1]
      gMonoPadrao [0..1]
        qBCMono
        adRemCBS
        vCBSMono
      gMonoReten [0..1]
        qBCMonoReten
        adRemCBSReten
        vCBSMonoReten
      gMonoRet [0..1]
        vCBSMonoRet
      gpBioDiferenca [0..1]
        qBCBioComb
        vCBSDiferenca
    |gCBSMonoAdValorem [0..1]
      gMonoPadrao [0..1]
        vBCMono
        pAliqMonoCBS
        vCBSMono
      gMonoReten [0..1]
        vBCMonoReten
        pAliqMonoReten
        vCBSMonoReten
      gMonoRet [0..1]
        vCBSMonoRet
      gpBioDiferenca [0..1]
        qBCBioComb
        vCBSDiferenca
    vTotIBSMonoItem
    vTotCBSMonoItem
  |gTransfCred
    competApur
    vIBS
    vCBS
  |gAjusteCompet
    competApur
    vIBS
    vCBS
  gTribSN [0..1]
    gIBSSN [0..1]
      pIBSSN
      vIBSSN
    gCBSSN
      pCBSSN
      vCBSSN
  gEstornoCred [0..1]
    vIBSEstCred
    vCBSEstCred
    dPerda [0..1]
  |gCredPresOper
    vBCCredPres
    cCredPres
    xDecPag [0..1]
    gIBSCredPres [0..1]
      pCredPres
      |vCredPres
      |vCredPresCondSus
    gCBSCredPres [0..1]
      pCredPres
      |vCredPres
      |vCredPresCondSus
  |gCredPresIBSZFM
    competApur
    tpCredPresIBSZFM
    vCredPresIBSZFM
```

## IS

```
# dentro de: imposto < det < infNFe < TNFe
IS [0..1]
  CSTIS
  cClassTribIS
  vBCIS
  pIS
  adRemIS [0..1]
  uTrib
  qTrib
  vIS
```

## IBSCBSTot

```
# dentro de: total < infNFe < TNFe
IBSCBSTot [0..1]
  vBCIBSCBS
  gIBS [0..1]
    gIBSUF
      vDif
      vDevTrib
      vIBSUF
    gIBSMun
      vDif
      vDevTrib
      vIBSMun
    vIBS
    vCredPres
    vCredPresCondSus
  gCBS [0..1]
    vDif
    vDevTrib
    vCBS
    vCredPres
    vCredPresCondSus
  gMono [0..1]
    vIBSMono
    vCBSMono
    vIBSMonoReten
    vCBSMonoReten
    vIBSMonoRet
    vCBSMonoRet
  gEstornoCred [0..1]
    vIBSEstCred
    vCBSEstCred
  gTribSN [0..1]
    vIBSSN
    vCBSSN
```


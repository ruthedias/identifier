# Identifier — Projeto de Testes Funcionais

## Descrição
O programa valida identificadores que:
- Começam com letra (A-Z ou a-z)
- Possuem apenas letras ou dígitos
- Têm entre 1 e 6 caracteres

## Classes de Equivalência
- **Comprimento**
    - CE1: < 1 (inválido)
    - CE2: 1–6 (válido)
    - CE3: > 6 (inválido)
- **Caractere inicial**
    - CE4: letra (válido)
    - CE5: não letra (inválido)
- **Caracteres permitidos**
    - CE6: apenas letras/dígitos (válido)
    - CE7: contém símbolos (inválido)

## Valores Limite
0, 1, 6, 7 caracteres.

## Como executar
```bash
pip install pytest
pytest -q
```
### **Resultados da Execução dos Testes e Cobertura**

Os testes foram executados utilizando **pytest** integrado ao **Coverage.py** para medir a cobertura do código.
A saída obtida foi:

* **9 testes executados**
* **9 passaram**
* **Nenhuma falha**

### **Cobertura de Código**

O relatório de cobertura apresentou:

```
Name                       Stmts   Miss  Cover   Missing
--------------------------------------------------------
identifier.py                  9      2    78%   9-10
tests/test_identifier.py      19      0   100%
--------------------------------------------------------
TOTAL                         28      2    93%
```

### **Interpretação**

* O arquivo **identifier.py** alcançou **78% de cobertura**, com duas linhas não executadas (9 e 10).
* A suíte de testes possui **cobertura total (100%)**.
* A cobertura geral do projeto ficou em **93%**.
* Todos os fluxos principais do programa foram validados, e o resultado confirma que os testes exercem a maior parte do código.

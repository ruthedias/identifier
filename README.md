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

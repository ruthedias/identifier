def is_valid_identifier(s: str) -> bool:
    if not (1 <= len(s) <= 6):
        return False
    if not s[0].isalpha():
        return False
    return all(c.isalnum() for c in s)

if __name__ == "__main__":
    ident = input("Digite um identificador: ")
    print("Válido" if is_valid_identifier(ident) else "Inválido")

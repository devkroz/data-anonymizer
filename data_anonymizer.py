#!/usr/bin/env python3
"""
PROJETO 10 - Faker/Anonimizador de Dados Pessoais
==================================================
Gera dados falsos realistas e anonimiza dados sensiveis
para testes, desenvolvimento e LGPD/GDPR compliance.
"""

import argparse
import json
import re
import hashlib
import secrets
import random
import string
from datetime import datetime, timedelta
from typing import Any, Dict, List


class FakeDataGenerator:
    FIRST_NAMES = [
        "Joao", "Maria", "Jose", "Ana", "Pedro", "Paula", "Carlos", "Julia",
        "Lucas", "Mariana", "Gabriel", "Isabela", "Rafael", "Beatriz", "Felipe",
        "Camila", "Daniel", "Amanda", "Gustavo", "Larissa", "Bruno", "Fernanda",
        "Eduardo", "Patricia", "Thiago", "Juliana", "Rodrigo", "Vanessa", "Ricardo",
        "Renata", "Marcelo", "Monica", "Adriano", "Sandra", "Diego", "Luciana",
    ]

    LAST_NAMES = [
        "Silva", "Santos", "Oliveira", "Souza", "Rodrigues", "Ferreira", "Almeida",
        "Costa", "Gomes", "Martins", "Araujo", "Pereira", "Lima", "Carvalho",
        "Ribeiro", "Alves", "Cavalcanti", "Melo", "Barbosa", "Rocha", "Nunes",
        "Monteiro", "Cardoso", "Teixeira", "Moreira", "Correia", "Sales", "Moraes",
    ]

    STREETS = [
        "Rua das Flores", "Av. Paulista", "Rua do Comercio", "Av. Brasil",
        "Rua das Palmeiras", "Rua 7 de Setembro", "Av. Getulio Vargas",
        "Rua da Independencia", "Av. Ipiranga", "Rua Dom Pedro II",
        "Rua Augusta", "Av. Reboucas", "Rua Oscar Freire", "Av. Brigadeiro",
    ]

    NEIGHBORHOODS = [
        "Centro", "Jardins", "Vila Mariana", "Moema", "Pinheiros", "Itaim Bibi",
        "Brooklin", "Santana", "Tatuapé", "Lapa", "Perdizes", "Higienopolis",
    ]

    CITIES = [
        ("Sao Paulo", "SP"), ("Rio de Janeiro", "RJ"), ("Belo Horizonte", "MG"),
        ("Brasilia", "DF"), ("Salvador", "BA"), ("Fortaleza", "CE"),
        ("Curitiba", "PR"), ("Porto Alegre", "RS"), ("Recife", "PE"),
        ("Goiania", "GO"), ("Belem", "PA"), ("Manaus", "AM"),
    ]

    COMPANIES = [
        "Tech Solutions", "Inovacao Digital", "Sistemas Avancados",
        "Data Analytics", "Cloud Services", "Security First",
        "DevOps Brasil", "Agile Labs", "Code Masters", "Pixel Perfect",
    ]

    JOBS = [
        "Desenvolvedor", "Analista de Sistemas", "Engenheiro de Software",
        "Arquiteto de Solucoes", "DevOps Engineer", "Data Scientist",
        "Product Manager", "UX Designer", "QA Engineer", "Tech Lead",
    ]

    @classmethod
    def cpf(cls, formatted: bool = True) -> str:
        digits = [random.randint(0, 9) for _ in range(9)]
        for i in range(2):
            weight = 10 + i
            total = sum(d * (weight - j) for j, d in enumerate(digits))
            dv = (total * 10) % 11
            if dv == 10:
                dv = 0
            digits.append(dv)
        cpf = "".join(str(d) for d in digits)
        return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}" if formatted else cpf

    @classmethod
    def cnpj(cls, formatted: bool = True) -> str:
        digits = [random.randint(0, 9) for _ in range(12)]
        for i in range(2):
            weights = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
            if i == 1:
                weights = [6] + weights
            total = sum(d * w for d, w in zip(digits, weights[-len(digits):]))
            dv = (total * 10) % 11
            if dv == 10:
                dv = 0
            digits.append(dv)
        cnpj = "".join(str(d) for d in digits)
        return f"{cnpj[:2]}.{cnpj[2:5]}.{cnpj[5:8]}/{cnpj[8:12]}-{cnpj[12:]}" if formatted else cnpj

    @classmethod
    def phone(cls, formatted: bool = True, mobile: bool = True) -> str:
        ddd = random.randint(11, 99)
        if mobile:
            num = f"9{random.randint(10000000, 99999999)}"
        else:
            num = str(random.randint(10000000, 99999999))
        phone = f"{ddd}{num}"
        return f"({ddd}) {num[:5]}-{num[5:]}" if formatted else phone

    @classmethod
    def email(cls, name: str = None) -> str:
        if not name:
            name = f"{random.choice(cls.FIRST_NAMES).lower()}{random.choice(cls.LAST_NAMES).lower()}"
        name = re.sub(r"[^a-z0-9]", "", name.lower())
        domains = ["gmail.com", "outlook.com", "yahoo.com", "hotmail.com", "empresa.com.br"]
        return f"{name}{random.randint(1, 999)}@{random.choice(domains)}"

    @classmethod
    def name(cls, gender: str = None) -> str:
        first = random.choice(cls.FIRST_NAMES)
        last = random.choice(cls.LAST_NAMES)
        return f"{first} {last}"

    @classmethod
    def address(cls) -> Dict[str, str]:
        city, state = random.choice(cls.CITIES)
        return {
            "street": f"{random.choice(cls.STREETS)}, {random.randint(1, 9999)}",
            "neighborhood": random.choice(cls.NEIGHBORHOODS),
            "city": city,
            "state": state,
            "zipcode": f"{random.randint(10000, 99999)}-{random.randint(100, 999)}",
        }

    @classmethod
    def birthdate(cls, min_age: int = 18, max_age: int = 90) -> str:
        start = datetime.now() - timedelta(days=max_age * 365)
        end = datetime.now() - timedelta(days=min_age * 365)
        delta = end - start
        random_days = random.randint(0, delta.days)
        date = start + timedelta(days=random_days)
        return date.strftime("%d/%m/%Y")

    @classmethod
    def rg(cls, formatted: bool = True) -> str:
        digits = [random.randint(0, 9) for _ in range(8)]
        dv = sum(d * (i + 2) for i, d in enumerate(reversed(digits))) % 11
        dv = 0 if dv >= 10 else dv
        rg = "".join(str(d) for d in digits) + str(dv)
        return f"{rg[:2]}.{rg[2:5]}.{rg[5:8]}-{rg[8]}" if formatted else rg

    @classmethod
    def credit_card(cls, formatted: bool = True) -> str:
        prefix = random.choice(["4", "5", "37", "6011"])
        length = 15 if prefix == "37" else 16
        digits = [int(c) for c in prefix] + [random.randint(0, 9) for _ in range(length - len(prefix) - 1)]

        for i in range(len(digits) - 2, -1, -2):
            digits[i] *= 2
            if digits[i] > 9:
                digits[i] -= 9

        total = sum(digits)
        check = (10 - (total % 10)) % 10
        digits.append(check)

        cc = "".join(str(d) for d in digits)
        return " ".join(cc[i:i+4] for i in range(0, len(cc), 4)) if formatted else cc

    @classmethod
    def pix_key(cls) -> Dict[str, str]:
        types = ["cpf", "cnpj", "email", "phone", "random"]
        t = random.choice(types)
        if t == "cpf":
            return {"type": "CPF", "key": cls.cpf()}
        elif t == "cnpj":
            return {"type": "CNPJ", "key": cls.cnpj()}
        elif t == "email":
            return {"type": "E-mail", "key": cls.email()}
        elif t == "phone":
            return {"type": "Telefone", "key": cls.phone()}
        else:
            return {"type": "Aleatoria", "key": "".join(secrets.choice(string.ascii_lowercase + string.digits) for _ in range(32))}

    @classmethod
    def person(cls, locale: str = "pt_BR") -> Dict[str, Any]:
        name = cls.name()
        addr = cls.address()
        return {
            "nome": name,
            "cpf": cls.cpf(),
            "rg": cls.rg(),
            "data_nascimento": cls.birthdate(),
            "email": cls.email(name),
            "telefone": cls.phone(),
            "celular": cls.phone(mobile=True),
            "endereco": f"{addr['street']}, {addr['neighborhood']}, {addr['city']} - {addr['state']}, {addr['zipcode']}",
            "cep": addr["zipcode"],
        }

    @classmethod
    def company(cls) -> Dict[str, Any]:
        name = f"{random.choice(cls.COMPANIES)} {random.choice(['Ltda', 'S.A.', 'ME', 'EIRELI'])}"
        return {
            "razao_social": name,
            "nome_fantasia": random.choice(cls.COMPANIES),
            "cnpj": cls.cnpj(),
            "endereco": cls.address(),
        }

    @classmethod
    def credit_card_info(cls) -> Dict[str, Any]:
        brands = {"Visa": "4", "Mastercard": "5", "Amex": "37", "Discover": "6011"}
        brand, prefix = random.choice(list(brands.items()))
        card = cls.credit_card()
        return {
            "bandeira": brand,
            "numero": card,
            "validade": f"{random.randint(1,12):02d}/{random.randint(24, 30)}",
            "cvv": f"{random.randint(100, 999)}",
            "titular": cls.name().upper(),
        }

    @classmethod
    def generate_dataset(cls, count: int = 10, include: List[str] = None) -> List[Dict]:
        if include is None:
            include = ["person", "company", "credit_card"]

        results = []
        for _ in range(count):
            entry = {}
            if "person" in include:
                entry["pessoa"] = cls.person()
            if "company" in include:
                entry["empresa"] = cls.company()
            if "credit_card" in include:
                entry["cartao"] = cls.credit_card_info()
            if "pix" in include:
                entry["pix"] = cls.pix_key()
            results.append(entry)
        return results


class DataAnonymizer:
    @staticmethod
    def mask_cpf(cpf: str) -> str:
        cpf_clean = re.sub(r"\D", "", cpf)
        if len(cpf_clean) == 11:
            return f"***.***.{cpf_clean[6:9]}-**"
        return "***.***.***-**"

    @staticmethod
    def mask_cnpj(cnpj: str) -> str:
        cnpj_clean = re.sub(r"\D", "", cnpj)
        if len(cnpj_clean) == 14:
            return f"**.***.{cnpj_clean[5:8]}/****-**"
        return "**.***.***/****-**"

    @staticmethod
    def mask_email(email: str) -> str:
        if "@" in email:
            local, domain = email.split("@", 1)
            if len(local) <= 2:
                masked = "*" * len(local)
            else:
                masked = local[0] + "*" * (len(local) - 2) + local[-1]
            return f"{masked}@{domain}"
        return "***@***"

    @staticmethod
    def mask_phone(phone: str) -> str:
        digits = re.sub(r"\D", "", phone)
        if len(digits) >= 8:
            return f"(**) ****-{digits[-4:]}"
        return "(**) ****-****"

    @staticmethod
    def mask_credit_card(card: str) -> str:
        digits = re.sub(r"\D", "", card)
        if len(digits) >= 13:
            return f"**** **** **** {digits[-4:]}"
        return "**** **** **** ****"

    @staticmethod
    def mask_name(name: str) -> str:
        parts = name.split()
        if len(parts) >= 2:
            return f"{parts[0][0]}*** {parts[-1][0]}***"
        return "*** ***"

    @staticmethod
    def hash_field(value: str, salt: str = None) -> str:
        if salt is None:
            salt = secrets.token_hex(8)
        return hashlib.sha256(f"{salt}{value}".encode()).hexdigest()[:16], salt

    @staticmethod
    def anonymize_json(data: Dict, fields_to_mask: List[str] = None,
                       fields_to_hash: List[str] = None) -> Dict:
        if fields_to_mask is None:
            fields_to_mask = ["cpf", "cnpj", "email", "telefone", "celular", "cartao", "cep"]
        if fields_to_hash is None:
            fields_to_hash = ["nome", "endereco"]

        result = json.loads(json.dumps(data))

        def _process(obj, path=""):
            if isinstance(obj, dict):
                for k, v in obj.items():
                    full_path = f"{path}.{k}" if path else k
                    k_lower = k.lower()

                    if any(f in k_lower for f in fields_to_mask):
                        if isinstance(v, str):
                            if "cpf" in k_lower:
                                obj[k] = DataAnonymizer.mask_cpf(v)
                            elif "cnpj" in k_lower:
                                obj[k] = DataAnonymizer.mask_cnpj(v)
                            elif "email" in k_lower:
                                obj[k] = DataAnonymizer.mask_email(v)
                            elif "telefone" in k_lower or "celular" in k_lower or "fone" in k_lower:
                                obj[k] = DataAnonymizer.mask_phone(v)
                            elif "cartao" in k_lower or "credito" in k_lower:
                                obj[k] = DataAnonymizer.mask_credit_card(v)
                            elif "cep" in k_lower:
                                obj[k] = "***-***"
                            else:
                                obj[k] = "***MASKED***"

                    elif any(f in k_lower for f in fields_to_hash):
                        if isinstance(v, str):
                            hashed, _ = DataAnonymizer.hash_field(v)
                            obj[k] = f"HASH:{hashed}"

                    else:
                        _process(v, full_path)

            elif isinstance(obj, list):
                for item in obj:
                    _process(item, path)

        _process(result)
        return result


def main():
    parser = argparse.ArgumentParser(description="Faker/Anonimizador de Dados Pessoais")
    sub = parser.add_subparsers(dest="command")

    gen = sub.add_parser("gerar", help="Gerar dados falsos")
    gen.add_argument("-n", "--count", type=int, default=5, help="Quantidade de registros")
    gen.add_argument("-t", "--tipo", choices=["pessoa", "empresa", "cartao", "pix", "todos"],
                     default="todos", help="Tipo de dado")
    gen.add_argument("-o", "--output", help="Arquivo JSON de saida")
    gen.add_argument("--pretty", action="store_true", help="JSON formatado")

    anon = sub.add_parser("anonimizar", help="Anonimizar arquivo JSON")
    anon.add_argument("input", help="Arquivo JSON de entrada")
    anon.add_argument("-o", "--output", help="Arquivo de saida (padrao: input_anon.json)")
    anon.add_argument("--mask", nargs="+", help="Campos para mascarar")
    anon.add_argument("--hash", nargs="+", help="Campos para hashear")

    args = parser.parse_args()
    faker = FakeDataGenerator()
    anonymizer = DataAnonymizer()

    if args.command == "gerar":
        include_map = {
            "pessoa": ["person"],
            "empresa": ["company"],
            "cartao": ["credit_card"],
            "pix": ["pix"],
            "todos": ["person", "company", "credit_card", "pix"],
        }
        data = faker.generate_dataset(args.count, include_map[args.tipo])
        output = json.dumps(data, indent=2 if args.pretty else None, ensure_ascii=False)
        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(output)
            print(f"[+] {args.count} registros salvos em {args.output}")
        else:
            print(output)

    elif args.command == "anonimizar":
        with open(args.input, "r", encoding="utf-8") as f:
            data = json.load(f)

        masked = anonymizer.anonymize_json(
            data,
            fields_to_mask=args.mask,
            fields_to_hash=args.hash,
        )

        output_file = args.output or args.input.replace(".json", "_anon.json")
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(masked, f, indent=2, ensure_ascii=False)
        print(f"[+] Dados anonimizados salvos em {output_file}")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
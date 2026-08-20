# Projeto 10 - Faker/Anonimizador de Dados Pessoais

Gera dados falsos realistas (Brasil) e anonimiza dados sensiveis para LGPD/GDPR.

## Uso

```bash
# Gerar 10 pessoas completas
python3 data_anonymizer.py gerar -n 10 -t pessoa -o pessoas.json

# Gerar empresas
python3 data_anonymizer.py gerar -n 5 -t empresa -o empresas.json

# Gerar cartoes de credito
python3 data_anonymizer.py gerar -n 20 -t cartao -o cartoes.json

# Gerar chaves PIX
python3 data_anonymizer.py gerar -n 10 -t pix -o pix.json

# Gerar tudo misturado
python3 data_anonymizer.py gerar -n 10 -t todos -o dataset.json --pretty

# Anonimizar arquivo existente
python3 data_anonymizer.py anonimizar dados.json -o dados_anon.json

# Anonimizar com campos customizados
python3 data_anonymizer.py anonimizar dados.json --mask cpf email telefone --hash nome endereco
```

## Dados gerados (Brasil)
- **CPF** valido (com digitos verificadores)
- **CNPJ** valido
- **RG** (formato SP)
- **Telefone/Celular** com DDD
- **E-mail** realistico
- **Endereco** completo com CEP
- **Data nascimento** (idade 18-90)
- **Cartao de credito** (Luhn valido: Visa, Mastercard, Amex, Discover)
- **Chave PIX** (CPF, CNPJ, email, telefone, aleatoria)

## Anonimizacao
- Mascaramento: CPF, CNPJ, email, telefone, cartao, CEP
- Hash (SHA-256 truncado): nome, endereco, etc.
- Preserva estrutura JSON original

## Recursos
- Sem dependencias externas
- Validadores brasileiros (CPF/CNPJ/PIX/Cartao)
- Exporta JSON formatado
- Compativel LGPD/GDPR (pseudonimizacao)
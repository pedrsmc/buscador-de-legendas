# Buscador de Legendas

Programa em Python para **buscar e baixar automaticamente legendas em português (pt-BR)** para filmes/séries selecionados.

---

## Instalação

Clone o repositório:

```
git clone <repo>
cd buscador-de-legendas
```

Instale as dependências:

```
pip install -r requirements.txt
```

---

## Configuração da API 

Edite o arquivo `.env`

```
API_KEY=
USUARIO=
SENHA=
```

Este código consome a API da OpenSubtitles, logo é preciso ter uma API KEY, USUARIO e SENHA criados em: https://www.opensubtitles.com

---

## Gerar executável (.exe)

Instale o PyInstaller:

```
pip install pyinstaller
```

Gerar o executável:

```
pyinstaller --onefile --noconsole main.py --collect-all guessit --collect-all babelfish --collect-all rebulk
```

O arquivo será criado em:

```
dist/main.exe
```

Para rodar o programa, coloque o `.env` **na mesma pasta do executável**.

```
main.exe
.env
```

---

## Observações

* O programa depende da API do OpenSubtitles para funcionar.
* Nem todos os vídeos possuem legendas disponíveis.
* O nome do arquivo do vídeo influencia na precisão da busca.

---

Projeto para fins educacionais.

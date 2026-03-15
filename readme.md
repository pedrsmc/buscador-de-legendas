# Buscador de Legendas

Programa em Python que **busca e baixa automaticamente legendas em português (pt-BR)** para filmes/séries selecionadas.

A legenda `.srt` é salva na **mesma pasta do vídeo**.

## Como usar

1. Instale as dependências:

```
pip install -r requirements.txt
```

2. Configure o `.env`:

```
API_KEY=sua_api_key
USUARIO=seu_usuario
SENHA=sua_senha
```

3. Execute:

```
python main.py
```

Selecione um ou mais vídeos e o programa baixará as legendas automaticamente.

## Gerar executável

```
pyinstaller --onefile --noconsole main.py --collect-all guessit --collect-all babelfish --collect-all rebulk
```

O executável ficará em `dist/`.

Para funcionar, coloque o `.env` **na mesma pasta do `.exe`**.

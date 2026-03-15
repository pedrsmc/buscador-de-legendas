import os
import srt
import os
from guessit import guessit
from opensubtitlescom import OpenSubtitles
from dotenv import load_dotenv

load_dotenv(".env")

API_KEY = os.getenv("API_KEY")
USUARIO = os.getenv("USUARIO")
SENHA = os.getenv("SENHA")

opensubtitles = OpenSubtitles("BuscaLen v1.0", API_KEY)
opensubtitles.login(USUARIO, SENHA)

def baixar_legenda(caminhos):
    com_legenda = False
    sem_legenda = []

    for arquivo in caminhos:
        try:
            nome_arquivo = os.path.basename(arquivo)
            data = guessit(nome_arquivo)

            titulo = data.get("title")
            temp = data.get("season")
            ep = data.get("episode")
            ano = data.get("year")

            if temp and ep:
                resultados = opensubtitles.search(
                    query=titulo,
                    season_number=temp,
                    episode_number=ep,
                    languages="pt-br"
                )

            elif ep and not temp:
                resultados = opensubtitles.search(
                    query=titulo,
                    episode_number=ep,
                    season_number=1,
                    languages="pt-br"
                )

            else:
                resultados = opensubtitles.search(
                    query=titulo,
                    year=ano,
                    languages="pt-br"
                )

            legendas = resultados.data

            if not legendas:
                sem_legenda.append(nome_arquivo)
                continue

            melhor = max(
                legendas,
                key=lambda l: (
                    l.download_count or 0,
                    l.ratings or 0
                )
            )

            conteudo = opensubtitles.download_and_parse(melhor)
            srt_texto = srt.compose(conteudo)

            saida = os.path.splitext(arquivo)[0] + ".srt"

            with open(saida, "w", encoding="utf-8") as f:
                f.write(srt_texto)

            com_legenda = True

        except Exception as e:
            sem_legenda.append(nome_arquivo)

    return com_legenda, sem_legenda
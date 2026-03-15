import tkinter as tk
from tkinter import filedialog, messagebox
from subtitles import baixar_legenda

root = tk.Tk()
root.withdraw()

caminhos = filedialog.askopenfilenames(
    title="Selecione o(s) vídeo(s)",
    filetypes=[("Vídeos", "*.mp4 *.mkv *.avi *.dvr")]
)

if not caminhos:
    messagebox.showerror("Erro", "Nenhum arquivo selecionado.")

else:
    sucesso, sem_legenda = baixar_legenda(caminhos)

    if sucesso:
        msg = "Download de legendas finalizado!"
        if sem_legenda:
            msg += "\n\nLegenda não encontrada para:\n" + "\n".join(sem_legenda)

        messagebox.showinfo("Resultado", msg)

    else:
        messagebox.showinfo(
            "Erro",
            "Nenhuma legenda encontrada para os vídeos selecionados."
        )
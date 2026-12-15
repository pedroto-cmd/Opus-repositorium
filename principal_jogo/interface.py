import tkinter
import queue
import threading
from pathlib import Path
from tkinter import scrolledtext
from PIL import Image, ImageTk
import progresso
import texto
import inventario
import objetos
import interacao
import investigacao
import jogo
import quadro
import salas
import time
import builtins
from tkinter import font as tkfont


janela_init = None


class InterfaceOpus:

    def carregar_img(self, caminho, largura_max = 960, altura_max=450):
        caminhocompleto = Path(__file__).resolve().parent.parent
        caminhodados = caminhocompleto / caminho

        if not caminhodados.exists():
            return

        imagem = Image.open(caminhodados)
        imagem.thumbnail((largura_max, altura_max), Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(imagem)

    def mostar_img(self, caminho):
        img = self.carregar_img(caminho)
        if img is not None:
            self.img_atual = img
            self.label_imagem.configure(image=self.img_atual, text="", height=0)
        else:
            self.img_atual = None
            self.label_imagem.configure(image="", text="imagem não encontrada", height=10)
            


    def pedir_img(self, caminho):
        # usado pelo jogo (que roda em outra thread): pede para a janela trocar a imagem
        self.thread_outputs.put(("mostar_img", caminho))


    def escrever_txt(self, texto, cor=None):
        self.caixa_texto.configure(state="normal")
        self.caixa_texto.insert(tkinter.END, texto + "\n", cor)
        self.caixa_texto.see(tkinter.END)
        self.caixa_texto.configure(state="disabled")


    def limpar_txt(self):
        self.caixa_texto.configure(state="normal")
        self.caixa_texto.delete("1.0", tkinter.END)
        self.caixa_texto.configure(state="disabled")


    def enviar_txt(self, evento=None):
        comando = self.escrever.get().strip()
        # ENTER vazio também vale (o jogo pede "aperte ENTER para voltar")

        comando = int(comando) if comando.isdigit() else comando

        self.escrever.delete(0, tkinter.END)
        self.escrever_txt(f"> {comando}", "jogador")
        self.thread_inputs.put(comando)

    
    def processador_outputs(self):
        while not self.thread_outputs.empty():
            tipo, arg = self.thread_outputs.get_nowait()
            funcao = getattr(self, tipo, None)
            if callable(funcao):
                if isinstance(arg, tuple):
                    funcao(* arg)
                elif arg is not None:
                    funcao(arg)
                else:
                    funcao()

        self.janela.after(100, self.processador_outputs)


    def chamar_input_output(inputs, outputs, prompt = None):
        if prompt:
            outputs.put(("escrever_txt", prompt))
        entrada = inputs.get()
        return str(entrada).lower().strip()


    def tela_f11(self, evento=None):
        tela_atual = self.janela.attributes("-fullscreen")
        self.janela.attributes("-fullscreen", not tela_atual)


    @staticmethod
    def start_jogo(inputs, outputs):

        # os outros arquivos (salas, investigacao, jogo...) continuam usando print() e input().
        # Aqui eles passam a escrever e ler na janela em vez do terminal.
        def print_janela(*partes, sep=" ", end="\n", **resto):
            outputs.put(("escrever_txt", sep.join(str(p) for p in partes)))

        def input_janela(prompt=""):
            return InterfaceOpus.chamar_input_output(inputs, outputs, prompt)

        builtins.print = print_janela
        builtins.input = input_janela

        outputs.put(("mostar_img", "dados/imgs/arte.png"))

        sim = ["sim", "s"]
        nao = ["nao", "não", "n"]

        iniciar = InterfaceOpus.chamar_input_output(inputs, outputs, "deseja iniciar o jogo? sim/s ou não/n? ").lower().strip()

        while iniciar not in sim and iniciar not in nao:
            iniciar = InterfaceOpus.chamar_input_output(inputs, outputs, "DIGITE SIM (S) OU NÃO (N). ").lower().strip()

        if iniciar in sim:
            outputs.put(("escrever_txt" ,"pode iniciar"))
            inicio = True

        else:
            outputs.put(("escrever_txt", "deveria nem ter executado😤."))
            return

        finais = progresso.carregar_finais()
        for final in finais:
            final[3] = int(final[3])

        outputs.put(("escrever_txt", "=-" * 30))
        outputs.put(("escrever_txt", texto.INTRO))

        while inicio == True:
        # cada partida começa do zero (objetos, inventário e progresso)
            objetos.objetos = objetos.objets()
            inventario.limpar_inventario()
            progresso.matriz_progresso = progresso.criar_progresso()
            progresso.documentos_lidos.clear()
            progresso.salvar_progresso(progresso.matriz_progresso)

            entrou_na_casa = False

            time.sleep(1.5)
            outputs.put(("escrever_txt", " "))
            outputs.put(("escrever_txt", "Você entra na casa?"))

            resposta = InterfaceOpus.chamar_input_output(inputs ,outputs, "sim (s) ou nao (n)? ".lower().strip())

            while resposta not in sim and resposta not in nao:
                resposta = InterfaceOpus.chamar_input_output(inputs ,outputs,"Espero não ter que ficar dizendo sempre se é para digitar sim ou não: ").lower().strip()

            if resposta in sim:

                time.sleep(0.3)
                outputs.put(("escrever_txt", "Você entrou na casa."))

                entrou_na_casa = True

            else:

                time.sleep(0.3)
                outputs.put(("escrever_txt", "Tudo bem, você não quer seguir o destino..."))
                outputs.put(("escrever_txt", " "))
                time.sleep(0.3)
                outputs.put(("escrever_txt", "=-" * 30))
                time.sleep(0.8)

                outputs.put(("escrever_txt", "no outro dia:"))
                outputs.put(("escrever_txt", texto.DIA_2))

                resposta = InterfaceOpus.chamar_input_output(inputs, outputs, "você quer entrar na casa, não quer? sim (s) ou não (n)? ").lower().strip()
                if resposta in sim:

                    time.sleep(0.3)
                    outputs.put(("escrever_txt", "muito bem, você entrou na casa!"))
                    entrou_na_casa = True

                elif resposta not in sim and resposta not in nao:
                    time.sleep(0.3)
                    outputs.put(("escrever_txt", "vamos considerar seu erro de digitação como um sim! OBA!"))
                    entrou_na_casa = True

                else:
                    time.sleep(0.3)
                    outputs.put(("escrever_txt", "Tudo bem, você não quer seguir o destino..."))
                    outputs.put(("escrever_txt", " "))
                    time.sleep(0.3)
                    outputs.put(("escrever_txt", "=-" * 30))
                    time.sleep(0.8)

                    outputs.put(("escrever_txt", "no outro dia:"))
                    time.sleep(0.3)

                    outputs.put(("escrever_txt", texto.DIA_3))

                    time.sleep(0.3)

                    outputs.put(("escrever_txt", "DESEJA ENTRAR NA CASA ABANDONADA PARA (EM DELÍRIOS) RECUPERAR IMPRESSORA EPSON SMART PERDIDA?"))

                    time.sleep(0.3)


                    resposta = InterfaceOpus.chamar_input_output(inputs ,outputs, "NÃO VAI PERDER A IMPRESSORA NÉ? ENTRA S/N? ").lower().strip()
                    if resposta in sim:

                        time.sleep(0.3)
                        outputs.put(("escrever_txt", "de preferência, pare de evitar o destino do jogo.😡"))

                        time.sleep(0.3)
                        outputs.put(("escrever_txt", "entrou!!"))

                        entrou_na_casa = True

                    elif resposta in nao:
                        time.sleep(0.7)
                        outputs.put(("escrever_txt", "=-" * 30))
                        time.sleep(2)

                        outputs.put(("escrever_txt", texto.FINAL_BALA))

                        time.sleep(1)
                        outputs.put(("escrever_txt", " "))
                        outputs.put(("escrever_txt", "=-" * 30))
                        outputs.put(("escrever_txt", "Você descobriu o final 1! Parabéns!"))

                        finais[0][3] += 1
                        progresso.salvar_finais(finais)



                    elif resposta not in sim and resposta not in nao:
                        time.sleep(0.3)
                        outputs.put(("escrever_txt", "vamos considerar seu erro de digitação como um sim! OBA!"))
                        entrou_na_casa = True

            #=======================divisao====================#

            if entrou_na_casa == True:

                time.sleep(0.8)
                outputs.put(("escrever_txt", "=-" * 30))
                outputs.put(("escrever_txt", " "))
                outputs.put(("escrever_txt", texto.NOSTALGIA))

                # Define o cômodo inicial.
                sala_atual = 0
                outputs.put(("mostar_img", "dados/imgs/sala_de_estar.png"))

                # True = ao chegar num cômodo novo, abre direto a investigação (sem o menu principal)
                ir_direto_investigar = False

                while entrou_na_casa == True:
                    nome_sala = salas.salas[sala_atual]

                    # primeira vez no cômodo: mostra a descrição e marca como visitado
                    if progresso.matriz_progresso[1][sala_atual + 1] == 0:
                        outputs.put(("escrever_txt", " "))
                        outputs.put(("escrever_txt",texto.SALAS[nome_sala]))
                        progresso.progresso_visita(progresso.matriz_progresso, sala_atual)

                    outputs.put(("escrever_txt", f"\nVocê está em: {nome_sala}"))

                    # acabou de mudar de cômodo: abre a investigação direto.
                    # Ao escolher "voltar ao menu" lá dentro, o menu principal aparece normalmente.
                    if ir_direto_investigar == True:
                        ir_direto_investigar = False
                        nova_sala = investigacao.investigar(sala_atual)

                        # trocou de cômodo lá dentro: recomeça o laço para mostrar a nova sala
                        if nova_sala != sala_atual:
                            sala_atual = nova_sala
                            ir_direto_investigar = True
                            continue

                    resposta = jogo.menu()


                    # INVESTIGAR SALA (abre os lugares do cômodo: sofá, relógio, cama...)

                    if resposta == "1":
                        nova_sala = investigacao.investigar(sala_atual)

                        # trocou de cômodo na investigação: abre a investigação da nova sala
                        if nova_sala != sala_atual:
                            sala_atual = nova_sala
                            ir_direto_investigar = True


                    # UTILIZAR ITEM

                    elif resposta == "2":
                        interacao.interagir(sala_atual, "")


                    # MUDAR DE CÔMODO

                    elif resposta == "3":
                        sala_antiga = sala_atual
                        sala_atual = salas.comodos(sala_atual)
                        if sala_atual != sala_antiga:
                            ir_direto_investigar = True


                    # VER INVENTÁRIO

                    elif resposta == "4":
                        inventario.mostrar_inventario()


                    # VER PROGRESSO

                    elif resposta == "5":
                        progresso.mostrar_progresso()


                    # SAIR DA EXPLORAÇÃO

                    elif resposta == "6":
                        entrou_na_casa = False


                    # INTERAGIR COM O QUADRO (finais de morte)

                    elif resposta == "7":
                        indice_final = quadro.interagir_quadro(nome_sala)
                        if indice_final is not None:
                            outputs.put(("escrever_txt", ""))
                            outputs.put(("escrever_txt", f"Você descobriu o final {indice_final + 1}!"))
                            finais[indice_final][3] += 1
                            progresso.salvar_finais(finais)
                            entrou_na_casa = False


                    # VERIFICAR FINAL BOM (os 3 quadros destruídos)

                    if(
                        entrou_na_casa == True
                        and objetos.objetos[1]["dilacerado"] == True
                        and objetos.objetos[2]["queimado"] == True
                        and objetos.objetos[3]["exorcizado"] == True
                    ):
                        time.sleep(1)
                        outputs.put(("escrever_txt", texto.FINAL_BOM))
                        time.sleep(2)

                        outputs.put(("escrever_txt", "PARABÉNS, VOCÊ GANHOU O JOGO COM O FINAL BOM!"))
                        finais[1][3] += 1
                        progresso.salvar_finais(finais)
                        entrou_na_casa = False


        #===========================RECOMECAR===========================#
            time.sleep(1)


            ver_final = InterfaceOpus.chamar_input_output(inputs ,outputs,"deseja ver seus finais desbloqueados? s/n? ").lower().strip()
            if ver_final in sim:
                progresso.ver_finais(finais)

            inicio = jogo.recomecar()

    def __init__(self):
        self.janela = tkinter.Tk()
        self.janela.title("Opus")
        self.janela.geometry("800x720")
        self.janela.minsize(900, 800)
        self.janela.configure(bg="#010101")
        # usa a primeira fonte mono que existir no computador
        fontes = tkfont.families()
        self.fonte = "Consolas"
        for nome in ("Consolas"):
            if nome in fontes:
                self.fonte = nome
                break

        self.label_imagem = tkinter.Label(
            self.janela,
            bg="#000000",
            text="",
            fg="#888888",
            height= 28,
            )
        self.label_imagem.pack(fill="x", padx=10, pady=10)
        self.caixa_texto = scrolledtext.ScrolledText(
           self.janela,
           wrap = tkinter.WORD,
           state = "disabled",
           bg = "#1E1E1E", 
           fg = "#E7E7E7",
           font = (self.fonte, 12),
           height=8,
           bd=0,
           highlightthickness=0,
           padx=12,
           pady=10,
           spacing3=3,
        )
        self.caixa_texto.tag_configure("jogador", foreground="#8fb8de")
        self.caixa_texto.pack(fill = "both", expand = True, padx = 10, pady = (0, 10))
        self.frame_escrever = tkinter.Frame(self.janela, bg="#353535")
        self.frame_escrever.pack(fill="x", padx = 10, pady = 10)
        self.escrever = tkinter.Entry (
            self.frame_escrever,
            bg="#161616",
            fg="#eeecec",
            insertbackground="#ffffff",
            font = (self.fonte, 13),
        )
        self.escrever.pack(side="left", fill="x", expand= True, ipady= 6)     

        self.botao = tkinter.Button(
            self.frame_escrever,
            text="ENTER",
            bg="#1D1D1D",
            fg="#ffffff",
            font=(self.fonte, 13, "bold"),
            padx=15,
            activebackground="#333333",
            activeforeground="#ffffff",
            bd=0,
            cursor="hand2",
        )
        self.botao.pack(side="right", padx=(10, 0))

        self.botao.configure(command=self.enviar_txt)
        self.escrever.bind("<Return>", self.enviar_txt)
        self.escrever.focus()

        self.janela.bind_all("<F11>", self.tela_f11)

        global janela_init
        janela_init = self

        self.thread_inputs = queue.Queue()
        self.thread_outputs = queue.Queue()

        self.mostar_img("dados/imgs/none.png")
        self.processador_outputs()
        threading.Thread(
            target=self.start_jogo,
            args=(self.thread_inputs, self.thread_outputs),
            daemon= True,
        ).start()


if __name__ == "__main__":

    InterfaceOpus().janela.mainloop()
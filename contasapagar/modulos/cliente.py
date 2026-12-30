from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from rotinas import *
import sqlite3
from sqlite3 import Error
from time import sleep
#from classes import montatela,centralizacao
from classes import *
import keyboard
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import win32print
import win32api
import os
import datetime 
import shutil
from fornecedor import verifacacod
import traceback


largura=1200
altura=650

posx=0
posy=0
X=0
ler=""
variaveis=variaveis(0,0,0,"")
variaveis1 = variaveis1(0,0)

def vercli1(event):
   if len(tela.codigo.get())==1:
       tela.codigo.insert(1, "C")
   if len(tela.codigo.get())!=5:
      return
   tela.nome.delete(0,END) 
   tela.endereco.delete(0,END) 
   tela.telefone.delete(0,END)
   tela.tipo.delete(0,END) 
   tela.cpf.delete(0,END)
   tela.cnpj.delete(0,END)
   tela.cep.delete(0,END)
   tela.e_mail.delete(0,END)
   sqleres=""
   opcao = variaveis.getopcao()
   manutencao=variaveis.getmanutencao()
   if len(tela.codigo.get())!=5:
        messagebox1("codigo tem que ter tamanho 5",manutencao)
      
        tela.codigo.focus()
        return
   codigomem=tela.codigo.get().strip()         
   #sql=  f"SELECT * FROM cliente WHERE codigo = '{codigomem}'"  
   sql = "SELECT * FROM cliente WHERE codigo = ?"
   mensagem="cliente"       
   
   
   sqlres=lertabela2(sql,codigomem,manutencao,mensagem,opcao)
   if len(sqlres)==0:
       if opcao ==1:
         tela.nome.focus()
       return
   else:
       if opcao ==1:
         limpacamposcli()
         return
       else:
         for (cod,nom,ende,tel,tip,cpf,cnp,cep,ema) in sqlres: 
          tela.nome.insert(0, nom)
          tela.endereco.insert(0,ende)
          tela.telefone.insert(0, tel)
          tela.tipo.insert(0, tip) 
          tela.cpf.insert(0, cpf)
          tela.cnpj.insert(0, cnp)
          tela.cep.insert(0, cep)
          tela.e_mail.insert(0, ema)
         #   
         #tela.nome.insert(0, sqlres[0][1])
         #tela.endereco.insert(0,sqlres[0][2])
         #tela.telefone.insert(0, sqlres[0][3])
         #tela.tipo.insert(0, sqlres[0][4]) 
         #tela.cpf.insert(0, sqlres[0][5])
         #tela.cnpj.insert(0, sqlres[0][6])
         #tela.cep.insert(0, sqlres[0][7])
         #tela.e_mail.insert(0, sqlres[0][8])
   return


def lertabela2(sql,codigomem,manutencao,mensagem,opcao):
   sqlres=""
   
   try:
       banco = sqlite3.connect('contaspagar.db')
       cursor = banco.cursor()
   except Error as ex:
       #messagebox1("Erro na conexão com Banco de dados linha 60  "+str(ex),manutencao)
       detalhes = traceback.format_exc()
       messagebox1(f"erro ao criar tabela cliente {ex}\n\n{detalhes}", manutencao)
       
       
       return sqlres 
   
   try:
       cursor.execute(sql, (codigomem,))
       sqlres=cursor.fetchall()
       cursor.close() 
       if len(sqlres) == 0: 
         if opcao!=1:
          messagebox1("esse "+mensagem+" não existe",manutencao)
          limpacamposcli()
          tela.codigo.focus()  
          return  sqlres
       else:  
         if opcao ==1:
            messagebox1("esse "+mensagem+" já  existe não pode incluir ",manutencao)                  
       return sqlres 
   except Error as ex:
       detalhes = traceback.format_exc()
       messagebox1(f"erro ao criar tabela cliente {ex}\n\n{detalhes}", manutencao)
       #messagebox1("Erro na leitura da tabela"+mensagem+"  linha 131 em rotinas "+str(ex),manutencao)



# Relatórios

def abrirpdf(arquivo1):
 try:
  caminho = r"C:\python_projetos\3.11.2\tk_desktop\arquivo"
  #lista_arquivos = os.listdir(caminho)

  #print(lista_arquivos[0])
 # https://docs.microsoft.com/en-us/windows/win32/api/shellapi/nf-shellapi-shellexecutea
 
  win32api.ShellExecute(0, "open", arquivo1,None, caminho, 0) 
  
 except Error as ex:
  detalhes = traceback.format_exc()
  messagebox1(f"erro ao ao abrir {ex}\n\n{detalhes}", janela4)
  #messagebox1("Erro ao tentar Abrir linha 41 "+str(ex),janela4)
  return

 return

def imprimepdf(arquivo1):
  try: 
   lista_impressoras = win32print.EnumPrinters(2)
   impressora = lista_impressoras[2]
   win32print.SetDefaultPrinter(impressora[2])
   # mandar imprimir todos os arquivos de uma pasta
   caminho = r"C:\python_projetos\3.11.2\tk_desktop\arquivo"
   #lista_arquivos = os.listdir(caminho)
   # https://docs.microsoft.com/en-us/windows/win32/api/shellapi/nf-shellapi-shellexecutea
   #if arquivo in lista_arquivos:
   win32api.ShellExecute(0, "print", arquivo1, None, caminho, 0)       
   return
  except  Error as ex:
    detalhes = traceback.format_exc()
    messagebox1(f"erro ao tentar imprimir {ex}\n\n{detalhes}", janela4)
    #messagebox1("Erro ao tentar imprimir linha 59 "+str(ex),janela4)
    return


def pdfgerado(sqlres,arquivo):
   data = datetime.date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
  
   try: 
    cnv = canvas.Canvas(rf"C:\python_projetos\3.11.2\tk_desktop\arquivo\{arquivo}", pagesize=A4)
   except Error as ex:
    detalhes = traceback.format_exc()
    messagebox1(f"erro linha {ex}\n\n{detalhes}", janela4)
    #messagebox1(str(ex)+ " linha 72",janela4)
    return
   cnv.setFont('Helvetica', 9)  
   #cnv.drawString(10,830, "teste") # canto superior A4
   if arquivo=="rel_nome.pdf":
    cnv.drawString(250,830, "Relatório por Nomes") # centro do pdf linha superior
   elif  arquivo=="rel_codigo.pdf":
    cnv.drawString(250,830, "Relatório por Código")   
   elif  arquivo=="rel_nomep.pdf":
     cnv.drawString(250,830, "Relatório por parte do Nome")   
   elif  arquivo=="rel_cpfcnpj.pdf":        
    cnv.drawString(250,830, "Relatório por Cpf/Cnpj")   

   cnv.drawString(500,830, str(dia)+"/"+str(mes)+"/"+str(ano))
   eixo = 20
   y= 810
   z=1
   x=0

   for (c,n,e,t,ti,cp,cn,ce,ema) in sqlres:
        x+=1
        y -= 20
        cnv.drawString(10,y,"------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
        y-= 20
        cnv.drawString(10,y, "codigo: "+ c+ " Nome: "+ n)
        y -= 20
        cnv.drawString(10,y, "Endereço: "+e)
        y -= 20               
        cnv.drawString(10,y, "Telefone: " + t+" Tipo:"+ti+ " Cpf: "+cp+" Cnpj: "+cn)               
        y -= 20
        cnv.drawString(10,y, "Cep: "+ce+" E_mail: "+ema)
        if z == 8: 
         if x  < len(sqlres): 
          z = 0 
          y=810
          cnv.showPage()
          cnv.setFont('Helvetica', 9)
          #
          if arquivo=="rel_nome.pdf":
            cnv.drawString(250,830, "Relatório por Nomes") # centro do pdf linha superior
          elif  arquivo=="rel_codigo.pdf":
            cnv.drawString(250,830, "Relatório por Código")   
          elif  arquivo=="rel_nomep.pdf":
            cnv.drawString(250,830, "Relatório por parte do Nome")   
          elif  arquivo=="rel_cpfcnpj.pdf":        
            cnv.drawString(250,830, "Relatório por Cpf/Cnpj")
          #    
          cnv.drawString(500,830, str(dia)+"/"+str(mes)+"/"+str(ano))
        z+=1  
            
   cnv.save()
   return
def gerapdf3(event):
   escolhido=variaveis1.setescolhido(escolha.get())
   escolhido=variaveis1.getescolhido()
   #escolhido=escolha.get()
   escolhido1=variaveis1.setescolhido1(escolha1.get())
   escolhido1=variaveis1.getescolhido1()
   #escolhido1=escolha1.get()   
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        if escolhido1 == "A":
          cursor.execute("SELECT *  FROM  cliente ORDER BY cpf ASC")
        else:
          cursor.execute("SELECT *  FROM  cliente ORDER BY cnpj ASC")

      
        
        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta", janela4)
            cursor.close()
            
        else:
           pdfgerado(sqlres,"rel_cpfcnpj.pdf") #gerar PDF
           if escolhido == "A":
              imprimepdf("rel_cpfcnpj.pdf")
              cursor.close()              
           else:        
              abrirpdf("rel_cpfcnpj.pdf")
              cursor.close

      except Error as ex: 
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           #messagebox1("Erro ao tentar ler o registro linha 156 "+str(ex),janela4)
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 160 "+str(ex),janela4)
        cursor.close()

def gerapdf2(event):
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
   escolhido=variaveis1.getescolhido()
   #nomemem1= nomemem.get()
     
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      #nomemem1= "%"+nomemem1+"%"
      #nomemem1 = f"%{nomemem1}%"
      texto = nomemem.get().strip()
      padrao_nome = f"%{texto}%"
      try:
        cursor.execute("SELECT *  FROM cliente  WHERE nome LIKE ?  ORDER BY nome ASC", (padrao_nome,))
     
        sqlres=cursor.fetchall()
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta", janela4)
            cursor.close()
            
        else:
           pdfgerado(sqlres,"rel_nomep.pdf") #gerar PDF
           if escolhido == "A":
              imprimepdf("rel_nomep.pdf")
              cursor.close()              
           else:        
              abrirpdf("rel_nomep.pdf")
              cursor.close

      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 189 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler o registro {ex}\n\n{detalhes}", janela4)
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"Erro ao tentar ao conectar com Banco de Dados contaspagar {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 193 "+str(ex),janela4)
        cursor.close()

 


def gerapdf1(event):
   #escolhido=escolha.get()
   #escolhido1=escolha1.get()
   escolhido1 = variaveis1.setescolhido1(escolha1.get())
   escolhido1=variaveis1.getescolhido1()
   escolhido=variaveis1.setescolhido(escolha.get())  
   escolhido=variaveis1.getescolhido() 
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        if escolhido1 == "A":
          cursor.execute("SELECT *  FROM  cliente ORDER BY codigo ASC")
        else:
          cursor.execute("SELECT *  FROM  cliente ORDER BY codigo DESC")

      
        
        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta", janela4)
            cursor.close()
            return             
        else:
           pdfgerado(sqlres,"rel_codigo.pdf") #gerar PDF
           if escolhido == "A":
              imprimepdf("rel_codigo.pdf")
              cursor.close()              
           else:        
              abrirpdf("rel_codigo.pdf")
              cursor.close
           return
      except Error as ex: 
           detalhes = traceback.format_exc()
           messagebox1(f"Erro ao tentar ler o registro  {ex}\n\n{detalhes}", janela4)
           #messagebox1("Erro ao tentar ler o registro linha 228 "+str(ex),janela4)
           cursor.close()
           return
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"Erro ao tentar ao conectar com Banco de Dados contaspagar  {ex}\n\n{detalhes}", janela4) 
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 232 "+str(ex),janela4)
        cursor.close()
        return
def gerapdf(event):
   escolhido=variaveis1.setescolhido(escolha.get())
   escolhido=variaveis1.getescolhido()
   #escolhido=escolha.get()   
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        
        cursor.execute("SELECT *  FROM  cliente ORDER BY nome ASC")

        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta", janela4)
            cursor.close()
            return
        else:
           pdfgerado(sqlres,"rel_nome.pdf") #gerar PDF
           if escolhido == "A":
              imprimepdf("rel_nome.pdf")
              cursor.close()              
           else:        
              abrirpdf("rel_nome.pdf")
              cursor.close
              return 
      except Error as ex: 
           detalhes = traceback.format_exc()
           messagebox1(f"Erro ao tentar ler o registro   {ex}\n\n{detalhes}", janela4)
           #messagebox1("Erro ao tentar ler o registro linha 262 "+str(ex),janela4)
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"Erro ao tentar ao conectar com Banco de Dados contaspagar   {ex}\n\n{detalhes}", janela4) 
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 266 "+str(ex),janela4)
        cursor.close()

   return
     
def moverpdf(arquivo):
  #quebra o codigo se arquivo estiver aberto
  try:
   caminho = r"C:\python_projetos\3.11.2\tk_desktop\arquivo"
   lista_arquivos = os.listdir(caminho) 
   if arquivo in lista_arquivos:    
      shutil.copy(rf"C:\python_projetos\3.11.2\tk_desktop\arquivo\{arquivo}", rf"C:\python_projetos\3.11.2\tk_desktop\pastausuario\{arquivo}"),
      messagebox1('Arquivo copiado com sucesso',janela4)
   else: 
      messagebox1(f'Arquivo {arquivo} não existe na Pasta gere Arquivo',janela4)    
      return   
  except Error as ex:
    messagebox1('Erro ao copiar arquivo'+str(ex),janela4)
    return
  return   

def rel_nome(janela3):
   global janela4 
   #global escolhido
   global escolha
   escolha=StringVar(value="D")
   janela4 = Toplevel()
   janela4.title("Relatório por Nomes ESC para SAIR  F3 - Gerar relatório")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem fechar essa
   #'1500x1500' 
   janela4.protocol("WM_DELETE_WINDOW", desativar_x)
   centro=centralizacao(janela4,600, 500, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   label = Label(janela4,text="Relatório por Nomes geração em PDF ",font = ("Arial Bold", 12))
   label.place(relx=0.25, rely=0.2)  
   optado= Radiobutton(janela4, text="Imprimir Gerar PDF", value="A", variable=escolha,font = ("Arial Bold", 9))
   optado.place(relx=0.2,rely=0.4)
   optado1= Radiobutton(janela4, text= "Não Imprimir e Gerar e Abrir PDF", value="D", variable=escolha)
   optado1.place(relx=0.5,rely=0.4)
   #label1=Label(janela4,text="Copiar Arquivo Pdf gerado para para pastausuario tecle - F6" )
   #label1.place(relx=0.2,rely=0.6)
   escolhido=variaveis1.setescolhido(escolha.get())
   #escolhido=escolha.get()
   #keyboard.on_press_key("f3", lambda _: gerapdf())
   
   janela4.bind("<F3>", gerapdf)
   janela4.bind("<Escape>", lambda event: janela4.destroy())
   #keyboard.on_press_key("esc", lambda _: janela4.destroy())
   #keyboard.on_press_key("f6", lambda _: moverpdf("rel_nome.pdf"))


def rel_cpfcnpj(janela3):
   global janela4 
   #global escolhido
   #global escolhido1
   global escolha
   global escolha1
   escolha=StringVar(value="D")
   escolha1=StringVar(value="A")
  
   janela4 = Toplevel()
   janela4.title("Relatório por Cpf/Cnpj ESC para SAIR  F3 - Gerar relatório")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   janela4.protocol("WM_DELETE_WINDOW", desativar_x)
   centro=centralizacao(janela4,600, 500, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   label = Label(janela4,text="Relatório por Cpf/Cnpj geração em PDF ",font = ("Arial Bold", 12))
   label.place(relx=0.25, rely=0.2)
   optado2= Radiobutton(janela4, text="CPF", value="A", variable=escolha1,font = ("Arial Bold", 9))
   optado2.place(relx=0.2,rely=0.3)
   optado3= Radiobutton(janela4, text= "CNPJ", value="D", variable=escolha1)
   optado3.place(relx=0.5,rely=0.3)
   #escolhido1=escolha1.get()
   escolhido1=variaveis1.setescolhido1(escolha1.get())  
   optado= Radiobutton(janela4, text="Imprimir Gerar PDF", value="A", variable=escolha,font = ("Arial Bold", 9))
   optado.place(relx=0.2,rely=0.4)
   optado1= Radiobutton(janela4, text= "Não Imprimir e Gerar e Abrir PDF", value="D", variable=escolha)
   optado1.place(relx=0.5,rely=0.4)
   escolhido=variaveis1.setescolhido(escolha.get())
   #escolhido=escolha.get()
  # keyboard.on_press_key("f3", lambda _: gerapdf3())
   janela4.bind("<F3>", gerapdf3)
   janela4.bind("<F1>", lambda event: janela4.destroy())
   #keyboard.on_press_key("esc", lambda _: janela4.destroy()) substitui pela linha acima
   #shutil.move("caminhoa/arquivo.txt", "caminhob/arquivo.txt")

def rel_nomep(janela3):
   global janela4 
   #global escolhido
   global escolha
   global nomemem

   escolha=StringVar(value="D")
   janela4 = Toplevel()
   janela4.title("Relatório por parte do Nome ESC para SAIR  F3 - Gerar relatório")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   janela4.protocol("WM_DELETE_WINDOW", desativar_x)
   centro=centralizacao(janela4,600, 500, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   label = Label(janela4,text="Relatório por por parte do Nome geração em PDF ",font = ("Arial Bold", 12))
   label.place(relx=0.2, rely=0.1)
   label1= Label(janela4, text="Entre com parte do Nome:",font=("Arial Bld",12))
   label1.place(relx=0.25, rely=0.25)
   nomemem = Entry(janela4,width=50)
   nomemem.place(relx=0.2,rely=0.3)
   nomemem.focus()  
   optado= Radiobutton(janela4, text="Imprimir Gerar PDF", value="A", variable=escolha,font = ("Arial Bold", 9))
   optado.place(relx=0.2,rely=0.4)
   optado1= Radiobutton(janela4, text= "Não Imprimir e Gerar e Abrir PDF", value="D", variable=escolha)
   optado1.place(relx=0.5,rely=0.4)
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: gerapdf2())
   janela4.bind("<F3>", gerapdf2)
   janela4.bind("<Escape>", lambda event: janela4.destroy())
   #keyboard.on_press_key("esc", lambda _: janela4.destroy())
  
   
def rel_codigo(janela3):
   global janela4 
   #global escolhido
   #global escolhido1
   global escolha
   global escolha1
   escolha=StringVar(value="D")
   escolha1=StringVar(value="A")
   janela4 = Toplevel()
   janela4.title("Relatório por Codigo ESC para SAIR  F3 - Gerar relatório")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   janela4.protocol("WM_DELETE_WINDOW", desativar_x)
   centro=centralizacao(janela4,600, 500, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   label = Label(janela4,text="Relatório por Código geração em PDF ",font = ("Arial Bold", 12))
   label.place(relx=0.25, rely=0.2)
   optado2= Radiobutton(janela4, text="Ascendente", value="A", variable=escolha1,font = ("Arial Bold", 9))
   optado2.place(relx=0.2,rely=0.3)
   optado3= Radiobutton(janela4, text= "Descendente", value="D", variable=escolha1)
   optado3.place(relx=0.5,rely=0.3)
   #escolhido1=escolha1.get()
   #escolhido1=variaveis1.setescolhido1(escolha1.get())  
   optado= Radiobutton(janela4, text="Imprimir Gerar PDF", value="A", variable=escolha,font = ("Arial Bold", 9))
   optado.place(relx=0.2,rely=0.4)
   optado1= Radiobutton(janela4, text= "Não Imprimir e Gerar e Abrir PDF", value="D", variable=escolha)
   optado1.place(relx=0.5,rely=0.4)
   #escolhido=escolha.get()
   #escolhido=variaveis1.setescolhido(escolha.get())
   
   #keyboard.on_press_key("f3", lambda _: gerapdf1())
   janela4.bind("<Escape>", lambda event: janela4.destroy())
   #keyboard.on_press_key("esc", lambda _: janela4.destroy())

   #shutil.move("caminhoa/arquivo.txt", "caminhob/arquivo.txt")def rel_codigo(janela3):
   

def criartabela(janela3):
   
   try:
     banco = sqlite3.connect('contaspagar.db')
     cursor = banco.cursor()
     
     cursor.execute('''CREATE TABLE IF NOT EXISTS cliente (codigo varchar(5) PRIMARY KEY NOT NULL, 
                                               nome varchar(50) NOT NULL,
                                               endereco varchar(50) NOT NULL, 
                                               telefone varchar(11),
                                               tipo varchar(1)  NOT NULL,
                                               cpf varchar(11),
                                               cnpj varchar(14),
                                               cep varchar(8),
                                               e_mail varchar(30))''')
     cursor.close() 
   except Error as ex:
     detalhes = traceback.format_exc()
     messagebox1(f"erro ao criar tabela cliente {ex}\n\n{detalhes}", janela3)
     #messagebox1(str(ex)+ " linha 439",janela3)
     return 
   return 


def verificacodigo():
   manutencao=variaveis.getmanutencao()
   texto = tela.codigo.get().upper().strip()
   padrao_nome = f"%{texto}%"
   #codigomem=tela.codigo.get().upper()
   try:
       banco = sqlite3.connect('contaspagar.db')
       cursor = banco.cursor()
   except Error as ex:
       detalhes = traceback.format_exc()
       messagebox1(f"Erro na conexão com Banco de dados   {ex}\n\n{detalhes}", manutencao)
       #messagebox1("Erro na conexão com Banco de dados linha 451 "+str(ex),manutencao)
       limpacamposcli()
       
       return 
   
   try:
       cursor.execute("SELECT * FROM cliente WHERE codigo = ?", (padrao_nome,))
       #cursor.execute(f"SELECT * FROM cliente WHERE codigo = '{codigomem}'")
       sqlres=cursor.fetchall()
       cursor.close() 
       if len(sqlres) == 0:  
          return sqlres
       else:
        rotina, linha = funcaomensagem()  # Pega rotina e linha de onde funcao foi chamada
        #Envia a mensagem junto com o nome da rotina e a linha capturada para a janela
        messagebox1(f"Registro não existe\n[{rotina} - linha {linha}]", manutencao)  
        #messagebox1("Informação: Registro já existe não pode ser inserido linha 464",manutencao)
        limpacamposcli()
        tela.codigo.focus()
        return sqlres 
   except Error as ex:
       detalhes = traceback.format_exc()
       messagebox1(f"Erro na leitura da tabela Cliente  {ex}\n\n{detalhes}", manutencao)
       #messagebox1("Erro na leitura da tabela Cliente linha 469 "+str(ex),manutencao)
       limpacamposcli()
       
       return 

def consultacli():
   
   sqlres=""
   tela.nome.delete(0,END) 
   tela.endereco.delete(0,END) 
   tela.telefone.delete(0,END)
   tela.tipo.delete(0,END) 
   tela.cpf.delete(0,END)
   tela.cnpj.delete(0,END)
   tela.cep.delete(0,END)
   tela.e_mail.delete(0,END)
   manutencao=variaveis.getmanutencao()
   if len(tela.codigo.get())!=5:
        messagebox1("Tamanho do codigo sao 5 caracteres",manutencao)
        tela.codigo.delete(0,END)
        tela.codigo.focus()
        return sqlres
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
       codigomem=tela.codigo.get().strip()
       #cursor.execute(f"SELECT * FROM cliente WHERE codigo = '{codigomem}'")
       cursor.execute("SELECT * FROM cliente WHERE codigo = ?", (codigomem,))
       sqlres=cursor.fetchall()
       
       

       if len(sqlres) == 0:
            #messagebox1("Registro não existe linha 501",manutencao)
            rotina, linha = funcaomensagem()  # Pega rotina e linha de onde funcao foi chamada
            #Envia a mensagem junto com o nome da rotina e a linha capturada para a janela
            messagebox1(f"Registro não existe\n[{rotina} - linha {linha}]", manutencao)  
            

            tela.codigo.delete(0,END)   
            tela.codigo.focus()
            cursor.close()  
            return sqlres
       else:
            tela.nome.insert(0, sqlres[0][1])
            tela.endereco.insert(0,sqlres[0][2])
            tela.telefone.insert(0, sqlres[0][3])
            tela.tipo.insert(0, sqlres[0][4]) 
            tela.cpf.insert(0, sqlres[0][5])
            tela.cnpj.insert(0, sqlres[0][6])
            tela.cep.insert(0, sqlres[0][7])
            tela.e_mail.insert(0, sqlres[0][8])
            cursor.close()  
            return sqlres 
      except Error as ex: 
         #messagebox1("Erro ao tentar ler o registro linha 519 "+str(ex),manutencao)
         detalhes = traceback.format_exc()
         messagebox1(f"erro ao ler o registro {ex}\n\n{detalhes}", manutencao)
         limpacamposcli()
         cursor.close()
         return sqlres
         
   except Error as ex:
      #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 525 "+str(ex),manutencao)
      detalhes = traceback.format_exc()
      messagebox1(f"erro ao criar tabela cliente {ex}\n\n{detalhes}", manutencao)
      limpacamposcli()
      cursor.close()  
      return sqlres   
                       
   
    
 
 

def tab_order():
  tela.codigo.focus()
  widgets = [tela.codigo,tela.nome,tela.endereco,tela.telefone,tela.tipo,tela.cpf,tela.cnpj,tela.cep,tela.e_mail]
  for w in widgets:
     w.lift()

def limpacamposcli():
  tela.codigo.delete(0,END)
  tela.nome.delete(0,END) 
  tela.endereco.delete(0,END) 
  tela.telefone.delete(0,END)
  tela.tipo.delete(0,END) 
  tela.cpf.delete(0,END)
  tela.cnpj.delete(0,END)
  tela.cep.delete(0,END)
  tela.e_mail.delete(0,END)
  return



def incluircli():
      
   sqlres="" 
   
   manutencao=variaveis.getmanutencao()      
   if len(tela.codigo.get())!=5:
        messagebox1("codigo tamanho 5",manutencao)
        tela.codigo.focus()
        return
   else:
        sqlres =  verificacodigo()
        if len(sqlres) != 0: 
          tela.codigo.focus()
          return          
   
   if len(tela.nome.get())==0 or len(tela.nome.get())>50:
     
        messagebox1("Informação: digite o Nome esta vazio ou é maior que 50",manutencao)
        tela.nome.focus()
        return
   if len(tela.endereco.get())==0 or len(tela.endereco.get())>50: 
        messagebox1("Informação: Endereço esta vazio ou é maior que 50",manutencao)
        tela.endereco.focus()
        return
   if len(tela.telefone.get())==0 or len(tela.telefone.get())>11:
        messagebox1("Informação: digite o Nome esta vazio ou é maior que 11",manutencao)
        tela.telefone.focus()
        return    
   if len(tela.tipo.get())!=1 or tela.tipo.get() not in ("F","J", "f", "j"):
        messagebox1("Informação: tipo  tamanho 1 e pessoa (F)isica ou (J)urica",manutencao)
        tela.tipo.focus()
        return
   if len(tela.cep.get()) != 8:
        messagebox1("Informação: digite o Cep tamanho 8",manutencao)
        tela.cep.focus()
        return
          
   if  tela.tipo.get() in ("F","f") and len(tela.cpf.get()) !=11:
         messagebox1("Cpf tem que ser tamanho 11 ",manutencao)
         tela.cpf.focus()
         
         if  len(tela.cnpj.get()) !=0:
              messagebox1("Você digitou Pessoa Fisica então não tem CNPJ ",manutencao)
              tela.cnpj.delete(0,END)
              return
         else:
              return

   if tela.tipo.get() in ("J","j") and len(tela.cnpj.get()) !=14:
               messagebox1("Cnpj tem que ser tamanho 14 ",manutencao)
               tela.cnpj.focus()
         
               if  len(tela.cpf.get()) !=0:
                 messagebox1("Você digitou Pessoa Juridica então não tem CPF ",manutencao)
                 tela.cpf.delete(0,END)
                 return
               else:
                 return      
   if  tela.tipo.get() in ("F","f") and len(tela.cpf.get()) == 11:
           if  len(tela.cnpj.get()) !=0:
               tela.cnpj.delete(0,END) 
   if tela.tipo.get() in ("J","j") and len(tela.cnpj.get()) == 14:
           if  len(tela.cpf.get()) !=0:
               tela.cpf.delete(0,END)         
   
   try:
        banco = sqlite3.connect('contaspagar.db')
        cursor = banco.cursor()
        codigomem=tela.codigo.get().upper()
        nomemem=tela.nome.get()
        enderecomem=tela.endereco.get()
        telefonemem=tela.telefone.get()
        tipomem=tela.tipo.get().upper()
        cpfmem=tela.cpf.get()
        cnpjmem=tela.cnpj.get()
        cepmem=tela.cep.get()
        e_mailmem = tela.e_mail.get()
        res = messagebox.askquestion('Confirma Inclusão', 'yes para sim - no para não')
        if res == 'yes':
          try:
           sql = """
              INSERT INTO cliente (
                  codigo, nome, endereco, telefone, tipo, cpf, cnpj, cep, e_mail
              ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
              """

           valores = (
              codigomem, 
              nomemem, 
              enderecomem, 
              telefonemem, 
              tipomem, 
              cpfmem, 
              cnpjmem, 
              cepmem, 
              e_mailmem
           )

           cursor.execute(sql, valores) 
            


           banco.commit()
           cursor.close()
           messagebox1("registro Incluido com sucesso",manutencao)     
           limpacamposcli()   
           tela.codigo.focus()
          except Error as ex:
            messagebox1("erro ao gravar tabela Cliente linha 647 "+ str(ex),manutencao)       
            limpacamposcli()
        else:
           messagebox1("Registro não foi gravado",manutencao)

   except Error as ex:
       #messagebox1("erro ao conectar com banco de dados linha 653 "+ str(ex),manutencao)
       detalhes = traceback.format_exc()
       messagebox1(f"erro ao conectar com banco de dados {ex}\n\n{detalhes}", manutencao)
       limpacamposcli()   
       tela.codigo.focus()
       return
   
def incluircli_click(janela1):
    #global opcao
    global tela
    #global manutencao
    #opcao=1
    #opcao1=1
    opcao=variaveis.setopcao(1)
    opcao1=variaveis.setopcao1(5)
    opcao=variaveis.getopcao()
    opcao1=variaveis.getopcao1()
    manutencao=variaveis.setmanutencao(Toplevel())
    manutencao=variaveis.getmanutencao()   
    # manutencao = Toplevel() # janela de nível superior
    tela = montatela(manutencao,janela1,opcao,posx,posy,largura, altura,opcao1)
    manutencao.protocol("WM_DELETE_WINDOW", desativar_x)
    
 
    #################################
    #2. Criamos um Frame para o grupo "frame_botao" e o colocamos na coluna 0 da tela 
    frame_botao = Frame(manutencao)
    frame_botao.grid(row=10, column=0,pady=50, sticky=W)

    botao=Button(frame_botao, text='Salvar',command=incluircli)
    botao.grid(row=0, column=0,padx=20,sticky=W)
    ###parei aqui
    botao1=Button(frame_botao, text='Último Código Cadastrado',command= lambda: verifacacod(manutencao,'cliente'))

    botao1.grid(row=0, column=3,sticky=W)


    #################################

    #botao=Button(manutencao, text='Salvar',command=incluircli)
    #botao.grid(row=10, column=0,padx=0,pady=50,sticky=W)
    tab_order()
    tela.codigo.focus()
    tela.codigo.bind("<KeyRelease>", vercli1)
    #keyboard.on_press_key("esc", lambda _: manutencao.destroy())
    manutencao.bind("<Escape>", lambda event: manutencao.destroy())
     
             
    
    
    
           
     
def cosultacli_click(janela1):
     #global opcao
     #opcao=2
     #opcao1=1
     global tela
     #global manutencao
     opcao=variaveis.setopcao(2)
     opcao1=variaveis.setopcao1(5)
     opcao=variaveis.getopcao()
     opcao1=variaveis.getopcao1()
     manutencao=variaveis.setmanutencao(Toplevel())
     manutencao=variaveis.getmanutencao()   

     #manutencao = Toplevel() # janela de nível superior
     tela = montatela(manutencao,janela1,opcao,posx,posy,largura, altura,opcao1)
     tela.codigo.focus()
     tela.codigo.bind("<KeyRelease>", vercli1)
     #keyboard.on_press_key("esc", lambda _: manutencao.destroy()) 
     manutencao.bind("<Escape>", lambda event: manutencao.destroy())
      
def alteracaocli():
    manutencao=variaveis.getmanutencao()
    if len(tela.codigo.get())!=5:
        messagebox1("codigo tamanho 5",manutencao)
        tela.codigo.focus()
        return
    codigomem=tela.codigo.get() 
    nomemem=tela.nome.get()
    enderecomem=tela.endereco.get()
    telefonemem=tela.telefone.get()
    tipomem=tela.tipo.get().upper()
    cpfmem=tela.cpf.get()
    cnpjmem=tela.cnpj.get()
    cepmem=tela.cep.get()
    e_mailmem = tela.e_mail.get()
    sqlres= consultacli()
    if len(sqlres)==0:
      limpacamposcli()
      tela.codigo.focus()
      return
    if nomemem == "":
       nomemem = tela.nome.get()
    else:
       tela.nome.delete(0, END)
       tela.nome.insert(0, nomemem)

    if enderecomem == "":
       enderecomem = tela.endereco.get()
    else:
        tela.endereco.delete(0, END)
        tela.endereco.insert(0, enderecomem)

    if telefonemem=="":
        telefonemem = tela.telefone.get()
    else:
        tela.telefone.delete(0, END)
        tela.telefone.insert(0, telefonemem)    
    
    if tipomem =="":
        tipomem = tela.tipo.get()
    else:
        tela.tipo.delete(0, END)
        tela.tipo.insert(0, tipomem)


    if tipomem in ("F","f"):
       if cpfmem == "":
         cpfmem=tela.cpf.get()
       else:
         tela.cpf.delete(0, END)
         tela.cpf.insert(0,cpfmem)

    if tipomem in ("J","j"):  
       if cnpjmem=="":
         cnpjmem=tela.cnpj.get()
       else:
         tela.cnpj.delete(0, END)     
         tela.cnpj.insert(0,cnpjmem)    
    
    if cepmem=="":
        cepmem=tela.cep.get()
    else:
        tela.cep.delete(0, END)    
        tela.cep.insert(0, cepmem)

    if e_mailmem =="":
        e_mailmem = tela.e_mail.get()
    else:
        tela.e_mail.delete(0, END)
        tela.e_mail.insert(0, e_mailmem)   
                  
   
    if len(nomemem)==0 or len(nomemem) >50:
        messagebox1("Informação: digite o Nome esta vazio ou é maior que 50",manutencao)
        tela.nome.focus()
        return
    elif len(enderecomem)==0 or len(enderecomem)>50: 
        messagebox1("Informação: Endereço esta vazio ou é maior que 50",manutencao)
        tela.endereco.focus()
        return
    elif len(telefonemem)==0 or len(telefonemem)>11:
        messagebox1("Informação: digite o Nome esta vazio ou é maior que 11",manutencao)
        tela.telefone.focus()
        return    
    elif len(tipomem)!=1 or tipomem not in ("F","J", "f", "j"):
        messagebox1("Informação: tipo  tamanho 1 e pessoa (F)isica ou (J)urica",manutencao)
        tela.tipo.focus()
        return
    elif len(cepmem) != 8:
        messagebox1("Informação: digite o Cep tamanho 8",manutencao)
        tela.cep.focus()
        return
    elif  tipomem in ("F","f") and len(cpfmem) !=11:
         messagebox1("Cpf tem que ser tamanho 11 ",manutencao)
         tela.cpf.focus()
         
         if  len(cnpjmem) !=0:
              messagebox1("Você digitou Pessoa Fisica então não tem CNPJ ",manutencao)
              tela.cnpj.delete(0,END)
              return
         else:
              return

    elif tipomem in ("J","j") and len(cnpjmem) !=14:
               messagebox1("Cnpj tem que ser tamanho 14 ",manutencao)
               tela.cnpj.focus()
               if  len(cpfmem) !=0:
                 messagebox1("Você digitou Pessoa Juridica então não tem CPF ",manutencao)
                 tela.cpf.delete(0,END)
                 return
               else:
                 return      
    elif  tipomem in ("F","f") and len(cpfmem) == 11:
           if  len(cnpjmem) !=0:
               tela.cnpj.delete(0,END) 
    elif tela.tipo.get() in ("J","j") and len(tela.cnpj.get()) == 14:
           if  len(cpfmem) !=0:
               tela.cpf.delete(0,END)         
    
    res = messagebox.askquestion('Confirma Alteração', 'yes para sim - no para não')
    if res == 'yes':
    
      try:
          banco = sqlite3.connect('contaspagar.db')
          cursor = banco.cursor()
          
      except Error as ex:
       #messagebox1("erro ao conectar com banco de dados linha 817 "+ str(ex),manutencao)
       detalhes = traceback.format_exc()
       messagebox1(f"erro ao conectar com banco de dados {ex}\n\n{detalhes}", manutencao)
       limpacamposcli()   
       tela.codigo.focus()
       return
          

      try:
                      
           sql = """
                UPDATE cliente 
                SET codigo = ?,
                    nome = ?,
                    endereco = ?,
                    telefone = ?,
                    tipo = ?,
                    cpf = ?,
                    cnpj = ?,
                    cep = ?,
                    e_mail = ?
                WHERE codigo = ?
            """

           valores = (
                codigomem, 
                nomemem, 
                enderecomem, 
                telefonemem, 
                tipomem, 
                cpfmem, 
                cnpjmem, 
                cepmem, 
                e_mailmem,
                codigomem  # Este último corresponde ao WHERE codigo = ?
           )

           cursor.execute(sql, valores)
           afetados = cursor.rowcount  #pode usar no UPDATE e DELETE desssa forma não use select
           # para ver se codigo existe, um acesso a menos no Banco de dados

           if afetados == 0:
               messagebox1("Atenção", "Código não encontrado.", manutencao)
           else:
               messagebox1("registro ALterado com sucesso",manutencao)                            
           banco.commit()
           cursor.close()     
           #messagebox1("registro Alterado com sucesso",manutencao)
           limpacamposcli()   
           tela.codigo.focus()
      except Error as ex:
            #messagebox1("erro ao regravar tabela Cliente linha 842"+ str(ex),manutencao) 
            detalhes = traceback.format_exc()
            messagebox1(f"erro ao regravar tabela cliente {ex}\n\n{detalhes}", manutencao)      
            limpacamposcli() 
            return
    else:
            messagebox1("Registro não foi Alterado",manutencao)
            return
    
def alteracaocli_click(janela1):
     #global opcao
     #opcao=3
     #opcao1=1
     global tela
     #global manutencao
     opcao=variaveis.setopcao(3)
     opcao1=variaveis.setopcao1(5)
     opcao=variaveis.getopcao()
     opcao1=variaveis.getopcao1()
     manutencao=variaveis.setmanutencao(Toplevel())
     manutencao=variaveis.getmanutencao()   

     #manutencao = Toplevel() # janela de nível superior
     tela = montatela(manutencao,janela1,opcao,posx,posy,largura, altura,opcao1)
     botao1=Button(manutencao, text='Alterar',command=alteracaocli)
     botao1.grid(row=10, column=1,padx=0,pady=50,sticky=W)
     tab_order()
     tela.codigo.focus()
     tela.codigo.bind("<KeyRelease>", vercli1)
     manutencao.bind("<Escape>", lambda event: manutencao.destroy())
     #keyboard.on_press_key("esc", lambda _: manutencao.destroy())
     
      
 
     
      
     
def exclusaocli():
    codigomem=tela.codigo.get()
    sqlres= consultacli()
    if len(sqlres)==0:
      limpacamposcli()
      tela.codigo.focus()
      return
    manutencao=variaveis.getmanutencao()
    res = messagebox.askquestion('Confirma Exclusão', 'yes para sim - no para não')
    if res == 'yes':
       try:
        banco = sqlite3.connect('contaspagar.db')
        cursor = banco.cursor()
        
        try:
           cursor.execute("DELETE  FROM cliente WHERE codigo = ?",(codigomem,))
           afetados = cursor.rowcount  #pode usar no UPDATE e DELETE desssa forma não use select
           # para ver se codigo existe, um acesso a menos no Banco de dados

           if afetados == 0:
               messagebox1("Atenção", "Código não encontrado.", manutencao)
           else:
               messagebox1("registro Excluido com sucesso",manutencao) 
           banco.commit()
           cursor.close()     
           #messagebox1("Registro Excluido com sucesso",manutencao)
           limpacamposcli()   
           tela.codigo.focus()
        except Error as ex:
            #messagebox1("erro ao Excluir tabela Cliente linha 891"+ str(ex),manutencao) 
            detalhes = traceback.format_exc()
            messagebox1(f"erro ao excluir na tabela cliente {ex}\n\n{detalhes}", manutencao)      
            limpacamposcli() 
       except Error as ex:
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao conectar com banco de dados {ex}\n\n{detalhes}", manutencao)
           #messagebox1("erro ao conectar com banco de dados linha 894 "+ str(ex),manutencao)
           limpacamposcli()   
           tela.codigo.focus()
           return
    else:
           messagebox1("Registro não foi Excluido",manutencao)      
    return 
def excluircli_click(janela1): 
    # global opcao
    # opcao=4
    # opcao1=1
     global tela
    # global manutencao
     opcao=variaveis.setopcao(4)
     opcao1=variaveis.setopcao1(5)
     opcao=variaveis.getopcao()
     opcao1=variaveis.getopcao1()
     manutencao=variaveis.setmanutencao(Toplevel())
     manutencao=variaveis.getmanutencao()   

     #manutencao = Toplevel() # janela de nível superior
     tela = montatela(manutencao,janela1,opcao,posx,posy,largura, altura,opcao1)
     botao1=Button(manutencao, text='Excluir',command=exclusaocli)
     botao1.grid(row=10, column=0,padx=0,pady=50,sticky=W)
     tela.codigo.bind("<KeyRelease>", vercli1)
     manutencao.bind("<Escape>", lambda event: manutencao.destroy())
     #keyboard.on_press_key("esc", lambda _: manutencao.destroy())
# consultas

def consulta_nome(janela3):
   janela4 = Toplevel()
   janela4.title("Consultas por Nomes ESC para SAIR")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500'
   janela4.protocol("WM_DELETE_WINDOW", desativar_x) 
   centro=centralizacao(janela4,1330, 650, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   janela4.bind("<Escape>", lambda event: janela4.destroy())
   #keyboard.on_press_key("esc", lambda _: janela4.destroy())
   tv=ttk.Treeview(janela4,columns=('Codigo', 'Nome', 'Endereço', 'Telefone', 'Tipo', 'Cpf', 'Cnpj', 'Cep', 'E_mail' ), show= 'headings')
    
   tv.column('Codigo', minwidth=5, width=50)
   tv.column('Nome', minwidth=0, width=250)
   tv.column('Endereço', minwidth=0, width=250)
   tv.column('Telefone', minwidth=9, width=100)
   tv.column('Tipo', minwidth=1, width=30)
   tv.column('Cpf', minwidth=0, width=100)
   tv.column('Cnpj', minwidth=0, width=150)
   tv.column('Cep', minwidth=0, width=100)
   tv.column('E_mail', minwidth=0, width=200)
   
   tv.heading('Codigo', text='Codigo' )
   tv.heading('Nome', text='NOME')
   tv.heading('Endereço', text='ENDEREÇO')
   tv.heading('Telefone', text='TELEFONE')
   tv.heading('Tipo', text='TIPO')
   tv.heading('Cpf', text='CPF')
   tv.heading('Cnpj', text='CNPJ')
   tv.heading('Cep', text='CEP')
   tv.heading('E_mail', text='E_MAIL')
  
   verscrlbar = ttk.Scrollbar(janela4,orient ="vertical",command = tv.yview)
   verscrlbar1 = ttk.Scrollbar(janela4,orient ="horizontal",command = tv.xview)

   tv.configure(yscroll=verscrlbar)
  # tv.configure(xscroll=verscrlbar1.set)
   tv.configure(xscroll=verscrlbar1)
   tv.place(relx=0.01,rely=0.1,relwidth=0.97,relheight=0.75)
   verscrlbar.place(relx=0.96,rely=0.1,relwidth=0.04,relheight=0.75)
   verscrlbar1.place(relx=0.01,rely=0.85,relwidth=0.95,relheight=0.05)
   
   
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        cursor.execute("SELECT *  FROM  cliente ORDER BY nome")
        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta",janela4)
            cursor.close()
            
        else:
            for (c,n,e,t,ti,cp,cn,ce,ema) in sqlres:
               tv.insert("","end",value=(c,n,e,t,ti,cp,cn,ce,ema)) 
               
      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 977 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com banco de dadods {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 981 "+str(ex),janela4)
        cursor.close() 
        
 
def cosulta_cpf(janela3):
   janela4 = Toplevel()
   janela4.title("Consultas por Cpf ESC para SAIR")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   janela4.protocol("WM_DELETE_WINDOW", desativar_x)
   centro=centralizacao(janela4,1330, 650, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   janela4.bind("<Escape>", lambda event: janela4.destroy())
   #keyboard.on_press_key("esc", lambda _: janela4.destroy())
   tv=ttk.Treeview(janela4,columns=('Codigo', 'Nome', 'Endereço', 'Telefone', 'Tipo', 'Cpf', 'Cnpj', 'Cep', 'E_mail' ), show= 'headings')
    
   tv.column('Codigo', minwidth=5, width=50)
   tv.column('Nome', minwidth=0, width=250)
   tv.column('Endereço', minwidth=0, width=250)
   tv.column('Telefone', minwidth=9, width=100)
   tv.column('Tipo', minwidth=1, width=30)
   tv.column('Cpf', minwidth=0, width=100)
   tv.column('Cnpj', minwidth=0, width=150)
   tv.column('Cep', minwidth=0, width=100)
   tv.column('E_mail', minwidth=0, width=200)
   
   tv.heading('Codigo', text='Codigo' )
   tv.heading('Nome', text='NOME')
   tv.heading('Endereço', text='ENDEREÇO')
   tv.heading('Telefone', text='TELEFONE')
   tv.heading('Tipo', text='TIPO')
   tv.heading('Cpf', text='CPF')
   tv.heading('Cnpj', text='CNPJ')
   tv.heading('Cep', text='CEP')
   tv.heading('E_mail', text='E_MAIL')
  
   verscrlbar = ttk.Scrollbar(janela4,orient ="vertical",command = tv.yview)
   verscrlbar1 = ttk.Scrollbar(janela4,orient ="horizontal",command = tv.xview)

   tv.configure(yscroll=verscrlbar)
  # tv.configure(xscroll=verscrlbar1.set)
   tv.configure(xscroll=verscrlbar1)
   tv.place(relx=0.01,rely=0.1,relwidth=0.97,relheight=0.75)
   verscrlbar.place(relx=0.96,rely=0.1,relwidth=0.04,relheight=0.75)
   verscrlbar1.place(relx=0.01,rely=0.85,relwidth=0.95,relheight=0.05)
   
   
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        cursor.execute("SELECT *  FROM  cliente ORDER BY cpf")
        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta",janela4)
            cursor.close()
            return
        else:
            for (c,n,e,t,ti,cp,cn,ce,ema) in sqlres:
               tv.insert("","end",value=(c,n,e,t,ti,cp,cn,ce,ema)) 
               
      except Error as ex: 
           messagebox1("Erro ao tentar ler o registro linha 1047 "+str(ex),janela4)
           cursor.close()
           return
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 1051 "+str(ex),janela4)
        cursor.close() 
        return

def cosulta_cnpj(janela3):
   janela4 = Toplevel()
   janela4.title("Consultas por Cnpj ESC para SAIR")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   janela4.protocol("WM_DELETE_WINDOW", desativar_x)
   centro=centralizacao(janela4,1330, 650, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   janela4.bind("<Escape>", lambda event: janela4.destroy())
   #keyboard.on_press_key("esc", lambda _: janela4.destroy())
   tv=ttk.Treeview(janela4,columns=('Codigo', 'Nome', 'Endereço', 'Telefone', 'Tipo', 'Cpf', 'Cnpj', 'Cep', 'E_mail' ), show= 'headings')
    
   tv.column('Codigo', minwidth=5, width=50)
   tv.column('Nome', minwidth=0, width=250)
   tv.column('Endereço', minwidth=0, width=250)
   tv.column('Telefone', minwidth=9, width=100)
   tv.column('Tipo', minwidth=1, width=30)
   tv.column('Cpf', minwidth=0, width=100)
   tv.column('Cnpj', minwidth=0, width=150)
   tv.column('Cep', minwidth=0, width=100)
   tv.column('E_mail', minwidth=0, width=200)
   
   tv.heading('Codigo', text='Codigo' )
   tv.heading('Nome', text='NOME')
   tv.heading('Endereço', text='ENDEREÇO')
   tv.heading('Telefone', text='TELEFONE')
   tv.heading('Tipo', text='TIPO')
   tv.heading('Cpf', text='CPF')
   tv.heading('Cnpj', text='CNPJ')
   tv.heading('Cep', text='CEP')
   tv.heading('E_mail', text='E_MAIL')
  
   verscrlbar = ttk.Scrollbar(janela4,orient ="vertical",command = tv.yview)
   verscrlbar1 = ttk.Scrollbar(janela4,orient ="horizontal",command = tv.xview)

   tv.configure(yscroll=verscrlbar)
  # tv.configure(xscroll=verscrlbar1.set)
   tv.configure(xscroll=verscrlbar1)
   tv.place(relx=0.01,rely=0.1,relwidth=0.97,relheight=0.75)
   verscrlbar.place(relx=0.96,rely=0.1,relwidth=0.04,relheight=0.75)
   verscrlbar1.place(relx=0.01,rely=0.85,relwidth=0.95,relheight=0.05)
   
   
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        cursor.execute("SELECT *  FROM  cliente ORDER BY cnpj")
        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta",janela4)
            cursor.close()
            
        else:
            for (c,n,e,t,ti,cp,cn,ce,ema) in sqlres:
               tv.insert("","end",value=(c,n,e,t,ti,cp,cn,ce,ema)) 
               
      except Error as ex: 
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           #messagebox1("Erro ao tentar ler o registro linha 1117 "+str(ex),janela4)
           cursor.close()
           
   except Error as ex:
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 1121 "+str(ex),janela4)
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com banco de dados {ex}\n\n{detalhes}", janela4)
        cursor.close() 
        

def consultacodigoopcao(event):
   tv.delete(*tv.get_children())
   #escolhido=escolha.get()   
   escolhido=variaveis1.setescolhido(escolha.get())
   escolhido=variaveis1.getescolhido()
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        if escolhido == "A":
          cursor.execute("SELECT *  FROM  cliente ORDER BY codigo ASC")
        else:
          cursor.execute("SELECT *  FROM  cliente ORDER BY codigo DESC")

        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta",janela4)
            cursor.close()
            
        else:
            for (c,n,e,t,ti,cp,cn,ce,ema) in sqlres:
               tv.insert("","end",value=(c,n,e,t,ti,cp,cn,ce,ema)) 
               
      except Error as ex: 
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           #messagebox1("Erro ao tentar ler o registro linha 1150 "+str(ex),janela4)
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 1154 "+str(ex),janela4)
        cursor.close() 
       

def consulta_codigo(janela3):
   global janela4 
   global tv 
   #global escolhido
   global escolha

   janela4 = Toplevel()
   janela4.title("Consultas por Codigo ESC para SAIR -  F3 - PARA COSULTAR")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500'
   janela4.protocol("WM_DELETE_WINDOW", desativar_x) 
   centro=centralizacao(janela4,1330, 650, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   #keyboard.on_press_key("esc", lambda _: janela4.destroy())
   janela4.bind("<Escape>", lambda event: janela4.destroy())
   tv=ttk.Treeview(janela4,columns=('Codigo', 'Nome', 'Endereço', 'Telefone', 'Tipo', 'Cpf', 'Cnpj', 'Cep', 'E_mail' ), show= 'headings')
    
   tv.column('Codigo', minwidth=5, width=50)
   tv.column('Nome', minwidth=0, width=250)
   tv.column('Endereço', minwidth=0, width=250)
   tv.column('Telefone', minwidth=9, width=100)
   tv.column('Tipo', minwidth=1, width=30)
   tv.column('Cpf', minwidth=0, width=100)
   tv.column('Cnpj', minwidth=0, width=150)
   tv.column('Cep', minwidth=0, width=100)
   tv.column('E_mail', minwidth=0, width=200)
   
   tv.heading('Codigo', text='Codigo' )
   tv.heading('Nome', text='NOME')
   tv.heading('Endereço', text='ENDEREÇO')
   tv.heading('Telefone', text='TELEFONE')
   tv.heading('Tipo', text='TIPO')
   tv.heading('Cpf', text='CPF')
   tv.heading('Cnpj', text='CNPJ')
   tv.heading('Cep', text='CEP')
   tv.heading('E_mail', text='E_MAIL')
  
   verscrlbar = ttk.Scrollbar(janela4,orient ="vertical",command = tv.yview)
   verscrlbar1 = ttk.Scrollbar(janela4,orient ="horizontal",command = tv.xview)

   tv.configure(yscroll=verscrlbar)
  # tv.configure(xscroll=verscrlbar1.set)
   tv.configure(xscroll=verscrlbar1)
   tv.place(relx=0.01,rely=0.1,relwidth=0.97,relheight=0.75)
   verscrlbar.place(relx=0.96,rely=0.1,relwidth=0.04,relheight=0.75)
   verscrlbar1.place(relx=0.01,rely=0.85,relwidth=0.95,relheight=0.05)
   escolha=StringVar(value="A")
   optado= Radiobutton(janela4, text="Ascendente", value="A", variable=escolha)
   optado.grid(row=1, column=3)
   optado1= Radiobutton(janela4, text= "Descendente", value="D", variable=escolha)
   optado1.grid(row=1, column=4)
   #escolhido=escolha.get()
   #escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: consultacodigoopcao())
   janela4.bind("<F3>", consultacodigoopcao)
   
def tecla_obtida(event):
    tv.delete(*tv.get_children())
    nomemem1= nomemem.get().strip()
    try: 
         banco = sqlite3.connect('contaspagar.db')
         cursor = banco.cursor()
         
         #cursor.execute(f"SELECT * FROM cliente WHERE codigo = '{codigomem}'")
         #sqlres=cursor.fetchall()
         #nomemem1="%"+nomemem1+"%"
         padrao_nome = f"%{nomemem1}%"
         try:
               cursor.execute("SELECT * FROM cliente WHERE nome LIKE ? ORDER BY nome ASC",(padrao_nome,))
               #cursor.execute(f"SELECT *  FROM cliente  WHERE nome LIKE '{nomemem1}'  ORDER BY nome ASC")
               sqlres=cursor.fetchall()
               
          
               
               if len(sqlres) == 0:
                    messagebox1("Não tem dados a mostrar na consulta",janela4)
                    cursor.close()
                    return
               else:
                    for (c,n,e,t,ti,cp,cn,ce,ema) in sqlres:
                         tv.insert("","end",value=(c,n,e,t,ti,cp,cn,ce,ema)) 
                    
                    cursor.close()
                    return
         except Error as ex: 
               messagebox1("Erro ao tentar ler o registro linha 1240 "+str(ex),janela4)
               cursor.close()
               return
               
    except Error as ex:
          detalhes = traceback.format_exc()
          messagebox1(f"erro ao conectar com o banco de dados {ex}\n\n{detalhes}", janela4)
          #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 1245 "+str(ex),janela4)
          cursor.close()
          return 
     
     

def consulta_porcao(janela3):
        
   global janela4 
   global tv 
   global nomemem 
   janela4 = Toplevel()
   janela4.title("Consultas por pedaços de Nomes - ESC  para SAIR  -  F3  PARA CONSULTAR")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500'
   janela4.protocol("WM_DELETE_WINDOW", desativar_x) 
   centro=centralizacao(janela4,1330, 650, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   #keyboard.on_press_key("esc", lambda _: janela4.destroy())
   janela4.bind("<Escape>", lambda event: janela4.destroy())
   tv=ttk.Treeview(janela4,columns=('Codigo', 'Nome', 'Endereço', 'Telefone', 'Tipo', 'Cpf', 'Cnpj', 'Cep', 'E_mail' ), show= 'headings')
   
   tv.column('Codigo', minwidth=5, width=50)
   tv.column('Nome', minwidth=0, width=250)
   tv.column('Endereço', minwidth=0, width=250)
   tv.column('Telefone', minwidth=9, width=100)
   tv.column('Tipo', minwidth=1, width=30)
   tv.column('Cpf', minwidth=0, width=100)
   tv.column('Cnpj', minwidth=0, width=150)
   tv.column('Cep', minwidth=0, width=100)
   tv.column('E_mail', minwidth=0, width=200)
   
   tv.heading('Codigo', text='Codigo' )
   tv.heading('Nome', text='NOME')
   tv.heading('Endereço', text='ENDEREÇO')
   tv.heading('Telefone', text='TELEFONE')
   tv.heading('Tipo', text='TIPO')
   tv.heading('Cpf', text='CPF')
   tv.heading('Cnpj', text='CNPJ')
   tv.heading('Cep', text='CEP')
   tv.heading('E_mail', text='E_MAIL')
   tv.place(relx=0.01,rely=0.1,relwidth=0.97,relheight=0.75)
   verscrlbar = ttk.Scrollbar(janela4,orient ="vertical",command = tv.yview)
   verscrlbar1 = ttk.Scrollbar(janela4,orient ="horizontal",command = tv.xview)
   verscrlbar.place(relx=0.96,rely=0.1,relwidth=0.04,relheight=0.75)
   verscrlbar1.place(relx=0.01,rely=0.85,relwidth=0.97,relheight=0.05)
   tv.config(yscrollcommand=verscrlbar.set)
   tv.config(xscrollcommand=verscrlbar1.set)
   Label(janela4, text="Entre com parte do nome:", font=('Arial', 15)).grid(row=1, column=3,sticky=W)   
   nomemem = Entry(janela4,width=50)
   nomemem.grid(row=1, column=4,sticky=W)
   nomemem.focus()
   
   #keyboard.on_press_key("f3", lambda _: tecla_obtida())
   janela4.bind("<F3>", tecla_obtida)   
     

# relatorios
  


def cliente_menu(janela1):
 janela3 = Toplevel() # janela de nível superior
 janela3.title("Menu Manutenção - Cliente Consultas Relatorios  F1 - PARA SAIR")
#janela1.configure(height= 400)
#janela1.configure(width= 400) 
           
 janela3.resizable(False, False) # tamanho fixo             
 janela3.transient(janela1) # de onde vem a janela
 janela3.focus_force() #forçar foco
 janela3.grab_set()    # impede que click na janela principal sem fechar janela atiual
#janela1.configure(background='red')
#janela1.overrideredirect(True)  
 janela3.protocol("WM_DELETE_WINDOW", desativar_x)
#adicionando menu

 menujan2 = Menu(janela3)
 filemenu= Menu(menujan2, tearoff=0,)


 filemenu.add_command(label = " Inclusão",command= lambda: incluircli_click(janela3))
 filemenu.add_command(label = " Consulta",command= lambda: cosultacli_click(janela3))
 filemenu.add_command(label = " Alteração",command=lambda: alteracaocli_click(janela3))
 filemenu.add_command(label = " Excluir", command=lambda:  excluircli_click(janela3))
 menujan2.add_cascade(label = "Manutenção", menu = filemenu)


 consultamenu= Menu(menujan2, tearoff=0,)
 consultamenu.add_command(label = " Consulta por nome",command= lambda: consulta_nome(janela3))
 consultamenu.add_command(label = " Consulta por Cnpj",command= lambda: cosulta_cnpj(janela3))
 consultamenu.add_command(label = " Consulta por Cpf",command= lambda: cosulta_cpf(janela3))
 consultamenu.add_command(label = " Consulta por Codigo",command=lambda: consulta_codigo(janela3))
 consultamenu.add_command(label = " consulta por pedaço do nome", command=lambda:  consulta_porcao(janela3))
 menujan2.add_cascade(label = "Consutas diversas", menu = consultamenu)



 editmenu2 = Menu(menujan2, tearoff=0)
 editmenu2.add_command(label = "Nome", command= lambda: rel_nome(janela3))
 editmenu2.add_command(label = "Cnpj/Cpf", command=lambda: rel_cpfcnpj(janela3))
 editmenu2.add_command(label = "Pedaço do nome",command=lambda: rel_nomep(janela3))
 editmenu2.add_command(label = "Codigo", command= lambda: rel_codigo(janela3))
 menujan2.add_cascade(label = "Relatórios", menu = editmenu2)

 menusair = Menu(menujan2, tearoff=0)
 menusair.add_command(label= "Sair click aqui", command=janela3.destroy) 
 menujan2.add_cascade(label='para Sair',menu = menusair)

 janela3.config(menu=menujan2) #linha necessaria para aprecer o menu na janela de trabalho
 largura= 550
 altura = 450
 centro=centralizacao(janela3,largura, altura, posx, posy)
 criartabela(janela3) 
 janela3.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
 #keyboard.on_press_key("f1", lambda _: janela3.destroy())
 janela3.bind("<F1>", lambda event: janela3.destroy())
 #janela3.mainloop()



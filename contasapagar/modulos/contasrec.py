from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from rotinas import *
import sqlite3
from sqlite3 import Error
from time import sleep
#from classes import montatela,centralizacao,variaveis
from classes import *
import keyboard
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import win32print
import win32api
import os
from datetime import date,datetime
import shutil
from classes import AcceleratedTreeview
from grafico import *
import traceback


largura=1200
altura=650

posx=0
posy=0
X=0
ler=""
#opcao=0
variaveis=variaveis(0,0,0,"")
variaveis1 = variaveis1(0,0)
     
     

def limpacamposcontasrec():
  tela.codigo.delete(0,END)
  tela.nome.delete(0,END)
  tela.compra.delete(0,END) 
  tela.vencimento.delete(0,END) 
  tela.descricao.delete(0,END)
  tela.pagamento.delete(0,END)
  tela.valpagar.delete(0,END)
  tela.documento.delete(0, END) 
  tela.tparcela.delete(0,END) 
  tela.inclusao.delete(0,END)
  return




# Relatórios

   
def abrirpdf2(arquivo1):
 try:
  caminho = r"C:\python_projetos\3.11.2\tk_desktop\arquivo"
  #lista_arquivos = os.listdir(caminho)

  #print(lista_arquivos[0])
 # https://docs.microsoft.com/en-us/windows/win32/api/shellapi/nf-shellapi-shellexecutea
 
  win32api.ShellExecute(0, "open", arquivo1,None, caminho, 0) 
  
 except Error as ex:
  #messagebox1("Erro ao tentar Abrir linha 61 "+str(ex),janela4)
  detalhes = traceback.format_exc()
  messagebox1(f"erro ao Abrir {ex}\n\n{detalhes}", janela4)
  return

 return



 




def imprimepdf2(arquivo1):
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
    messagebox1(f"erro ao imprimir {ex}\n\n{detalhes}", janela4)
    #messagebox1("Erro ao tentar imprimir linha 81 "+str(ex),janela4)
    return


def pdfgeracaixa(sqlres,sqlres1,arquivo):
   data = date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
   i1=len(sqlres1)-1
   i=0 
   try: 
    cnv = canvas.Canvas(rf"C:\python_projetos\3.11.2\tk_desktop\arquivo\{arquivo}", pagesize=A4)
   except Error as ex:
    #messagebox1(str(ex)+ " linha 94",janela4)
    detalhes = traceback.format_exc()
    messagebox1(f"erro  {ex}\n\n{detalhes}", janela4)
    return
   cnv.setFont('Helvetica', 9)  
   #cnv.drawString(10,830, "teste") # canto superior A4
   cnv.drawString(250,830, "Relatório Caixa") # centro do pdf linha superior
   
   cnv.drawString(500,830, str(dia)+"/"+str(mes)+"/"+str(ano))
   eixo = 20
   y= 810
   z=1
   x=0
   total=0
   total1=0
   for (c,nomec,dpgc,vpc,cdoc,cpar,datacv) in sqlres:
       dpgc= recupdata(dpgc)
       if dpgc=='':
          dpgc= "Não Pago"
          
       datacv= recupdata(datacv)
       vpc1=vpc
       vpc=recuperaval(vpc)
       total1=total1+vpc1 
       total=total1
       total=recuperaval(total)
       y-=20        
       cnv.drawString(10,y,
       "------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
        #c,nomec,dpgc,vpc,cdoc,cpar e co,nomef,dpgf,vpco,codoc,copar
        #(c,co,dpgc,dpgf,vpc,vpco,cdoc,cpar,codoc,copar)
       y-= 20
       cnv.drawString(10,y, "codigo Cliente: "+ c+ " Nome Cliente: "+ nomec)
       y -= 20               
       cnv.drawString(10,y,  " Cliente Pagou: "+dpgc+ " Vencimento:"+datacv)        
       y -= 20
       cnv.drawString(10,y, " Doc. Cliente:"+cdoc+" Parc Cli: "+cpar+ " RECEBEU: "+str(vpc))
       y -= 20
       cnv.drawString(10,y, "Caixa: "+total)
       #y-=20
       if z == 7: 
         if x  < len(sqlres): 
          z = 0 
          y=810
          cnv.showPage()
          cnv.setFont('Helvetica', 9)
          #
          cnv.drawString(250,830, "Relatório Caixa") # centro do pdf linha superior
          #    
          cnv.drawString(500,830, str(dia)+"/"+str(mes)+"/"+str(ano))  
       z+=1  
      
       # for (co,nomef,dpgf,vpco,codoc,copar) in sqlres1: 
       if i <= i1:
        co= sqlres1[i][0]
        nomef=sqlres1[i][1]
        dpgf= recupdata(sqlres1[i][2])
        if dpgf=='':
          dpgf= "Não Pago"
        vpco1=sqlres1[i][3] 
        vpco=recuperaval(sqlres1[i][3])
        total1=total1-vpco1
        total=total1
        total=recuperaval(total)
        codoc=sqlres1[i][4]
        copar=sqlres1[i][5]
        datafv= recupdata(sqlres1[i][6])
        i=i+1
        
        y -= 20
        cnv.drawString(10,y,"------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
        #(c,co,dpgc,dpgf,vpc,vpco,cdoc,cpar,codoc,copar)
        y -= 20
        cnv.drawString(10,y, " Fornecedor: "+co+" Nome Fornecedor: " + nomef) 
        y -= 20               
        cnv.drawString(10,y,  " Fornec.Pagou: "+dpgf+ " Vencimento:"+datafv)        
        y -= 20
        cnv.drawString(10,y, " Doc Fornec: "+codoc+" Parc.Fornec:"+copar+ " PAGOU FORNEC:"+str(vpco))
        y -= 20
        cnv.drawString(10,y, "Caixa: "+total)
        #y -= 20
        if z == 7: 
         if x  < len(sqlres): 
          z = 0 
          y=810
          cnv.showPage()
          cnv.setFont('Helvetica', 9)
          #
          cnv.drawString(250,830, "Relatório Caixa") # centro do pdf linha superior
          #    
          cnv.drawString(500,830, str(dia)+"/"+str(mes)+"/"+str(ano))  
       z+=1
       x+=1  
   while i <= i1:
        co= sqlres1[i][0]
        nomef=sqlres1[i][1]
        dpgf= recupdata(sqlres1[i][2])
        if dpgf=='':
          dpgf= "Não Pago"
        vpco1=sqlres1[i][3] 
        vpco=recuperaval(sqlres1[i][3])
        total1=total1-vpco1
        total=total1
        total=recuperaval(total)
        codoc=sqlres1[i][4]
        copar=sqlres1[i][5]
        datafv= recupdata(sqlres1[i][6])

        i=i+1
        x+=1
        y -= 20
        cnv.drawString(10,y,"------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
        #(c,co,dpgc,dpgf,vpc,vpco,cdoc,cpar,codoc,copar)
        y-= 20
        cnv.drawString(10,y, "Fornecedor: "+co+" Nome Fornecedor: " + nomef) 
        y -= 20               
        cnv.drawString(10,y,  " Fornec.Pagou: "+dpgf+ " Vencimento:"+datafv)        
        y -= 20
        cnv.drawString(10,y, " Doc Fornec: "+codoc+" Parc.Fornec:"+copar+ " PAGOU FORNEC:"+str(vpco))
        y -= 20
        cnv.drawString(10,y, "Caixa: "+total)
        y -= 20
        if z == 7: 
          z = 0 
          y=810
          cnv.showPage()
          cnv.setFont('Helvetica', 9)
          #
          cnv.drawString(250,830, "Relatório Caixa") # centro do pdf linha superior
          #    
          cnv.drawString(500,830, str(dia)+"/"+str(mes)+"/"+str(ano))  
        z+=1  

            
   cnv.save()
   return

def pdfgerado2(sqlres,arquivo):
   data = date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
  
  
   try: 
    cnv = canvas.Canvas(rf"C:\python_projetos\3.11.2\tk_desktop\arquivo\{arquivo}", pagesize=A4)
   except Error as ex:
    #messagebox1(str(ex)+ " linha 94",janela4)
    detalhes = traceback.format_exc()
    messagebox1(f"erro  {ex}\n\n{detalhes}", janela4)
    return
   cnv.setFont('Helvetica', 9)  
   #cnv.drawString(10,830, "teste") # canto superior A4
   if arquivo=="rel_nome.pdf":
    cnv.drawString(250,830, "Relatório por Nomes") # centro do pdf linha superior
   elif  arquivo=="rel_codigo.pdf":
    cnv.drawString(250,830, "Relatório por Código")   
   elif  arquivo=="rel_nomep.pdf":
     cnv.drawString(250,830, "Relatório por parte do Nome ou Código")   
   elif  arquivo=="rel_vencimento.pdf":        
    cnv.drawString(250,830, "Relatório por Vencimento")   
   elif arquivo == "rel_compras.pdf":
    cnv.drawString(250,830, "Relatório por Compras")  
   elif arquivo == "rel_pagamento.pdf":
    cnv.drawString(250,830, "Relatório por Pagamento")           
   elif arquivo == "rel_atraso.pdf":
    cnv.drawString(250,830, "Relatório por Atraso")

   cnv.drawString(500,830, str(dia)+"/"+str(mes)+"/"+str(ano))
   eixo = 20
   y= 810
   z=1
   x=0

   for (c,n,co,ve,de,pg,vp,doc,par,inc) in sqlres:
        co=recupdata(co)
        ve=recupdata(ve)
        pg=recupdata(pg)
        vp=recuperaval(vp)
        inc=recupdata(inc)
        x+=1
        y -= 20
        cnv.drawString(10,y,"------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
        y-= 20
        cnv.drawString(10,y, "codigo: "+ c+ " Nome: "+ n)
        y -= 20
        cnv.drawString(10,y, "Compra: "+co+" Vencimento: " + ve+" Descrição:"+de) 
        y -= 20               
        cnv.drawString(10,y,  " Pagamento: "+pg+ " Valor a Pagar:"+str(vp))        
        y -= 20
        cnv.drawString(10,y, " Documento:"+doc+" Parcelas:"+par)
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
            cnv.drawString(250,830, "Relatório por parte do Nome ou Código")   
          elif  arquivo=="rel_verncimento.pdf":        
            cnv.drawString(250,830, "Relatório por Vencimento")   
          elif arquivo == "rel_compras.pdf":
            cnv.drawString(250,830, "Relatório por Compras")  
          elif arquivo == "rel_pagamento.pdf":
            cnv.drawString(250,830, "Relatório por Pagamento")           
          elif arquivo == "rel_atraso.pdf":
            cnv.drawString(250,830, "Relatório por Atraso")

          #    
          cnv.drawString(500,830, str(dia)+"/"+str(mes)+"/"+str(ano))  
        z+=1  
            
   cnv.save()
   return

def gerapdv(event):
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
   escolhido=variaveis1.getescolhido()
   #escolhido1=escolha1.get()
   escolhido1 = variaveis1.setescolhido1(escolha1.get())
   escolhido1=variaveis1.getescolhido1()
   if dataini.get() !="":
       if datafim.get()=="":
         messagebox1("Data final precisa ser digitada",janela4)
         dataini.delete(0,END)
         return
   if datafim.get() !="":
       if dataini.get()=="":
         messagebox1("Data inicial precisa ser digitada",janela4)
         datafim.delete(0,END)
         return
             
   memini=dataini.get()
   memfim=datafim.get()
      
   memini = memini[6:]+"-"+memini[3:5]+"-"+memini[0:2]
   memfim= memfim[6:]+"-"+memfim[3:5]+"-"+memfim[0:2]   
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        if escolhido1 == "A" and dataini.get()=="":
          cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  ORDER BY a.vencimento ASC''')
   
        elif escolhido1=="D" and dataini.get()=="":
          cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b  WHERE a.codigo = b.codigo   ORDER BY a.vencimento DESC''')
        elif escolhido1 == "A" and dataini.get()!="":
           cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND strftime("%Y-%m-%d",a.vencimento) >= ? AND strftime("%Y-%m-%d",a.vencimento) <= ? ORDER BY a.vencimento ASC''', (memini, memfim))  
        
        else:
           cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND strftime("%Y-%m-%d",a.vencimento) >= ? AND strftime("%Y-%m-%d",a.vencimento) <= ? ORDER BY a.vencimento DESC''', (memini, memfim))  

      
        
        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta", janela4)
            cursor.close()
            
        else:
           pdfgerado2(sqlres,"rel_vencimento.pdf") #gerar PDF
           if escolhido == "A":
              imprimepdf2("rel_vencimento.pdf")
              cursor.close()              
           else:        
              abrirpdf2("rel_vencimento.pdf")
              cursor.close()

      except Error as ex: 
          detalhes = traceback.format_exc()
          messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
          #messagebox1("Erro ao tentar ler o registro linha 196 "+str(ex),janela4)
          cursor.close()
           
   except Error as ex:
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 200 "+str(ex),janela4)
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        cursor.close()


def gerapdp(event):
   data = date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
 

   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
   escolhido=variaveis1.getescolhido()
   #escolhido1=escolha1.get()
   escolhido1=variaveis1.setescolhido1(escolha1.get())
   escolhido1=variaveis1.getescolhido1()   
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        if escolhido1 == "A":
           cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  ORDER BY a.pagamento ASC''')
        else:
           cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  ORDER BY a.pagamento DESC''')

      
        
        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta", janela4)
            cursor.close()
            
        else:
           pdfgerado2(sqlres,"rel_pagamento.pdf") #gerar PDF
           if escolhido == "A":
              imprimepdf2("rel_pagamento.pdf")
              cursor.close()              
           else:        
              abrirpdf2("rel_pagamento.pdf")
              cursor.close()

      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 240 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contas pagar linha 244 "+str(ex),janela4)
        cursor.close()

def geracaixa(event):
   data = date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
#   data1="21/09/2023"
#   data5=  datetime.strptime(data1,"%d/%m/%Y").date()
   if dataini.get() !="":
       if datafim.get()=="":
         messagebox1("Data final precisa ser digitada",janela4)
         dataini.delete(0,END)
         return
   if datafim.get() !="":
       if dataini.get()=="":
         messagebox1("Data inicial precisa ser digitada",janela4)
         datafim.delete(0,END)
         return

   memini=dataini.get()
   memfim=datafim.get()
      
   memini = memini[6:]+"-"+memini[3:5]+"-"+memini[0:2]
   memfim= memfim[6:]+"-"+memfim[3:5]+"-"+memfim[0:2]

   #escolhido=escolha.get()
   escolhido=variaveis1.getescolhido()
   escolhido=variaveis1.setescolhido(escolha.get())
   #escolhido1=escolha1.get()   
   escolhido=variaveis1.setescolhido1(escolha1.get())
   escolhido1=variaveis1.getescolhido1()
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
       if escolhido1 == "A":
           cursor.execute(f'''SELECT a.codigo,c.nome,a.pagamento,a.valpagar,a.documento,a.tparcela,a.vencimento FROM  contasrec a, cliente c   WHERE a.codigo = c.codigo AND  strftime("%Y-%m-%d",a.pagamento) >= ? AND strftime("%Y-%m-%d",a.pagamento) <= ? ORDER BY a.pagamento ASC''', (memini, memfim))  
           sqlres=cursor.fetchall()
           cursor.execute(f'''SELECT b.codigo,d.nome,b.pagamento,b.valpagar,b.documento,b.tparcela,b.vencimento FROM  contas b, fornecedor d  WHERE b.codigo = d.codigo AND strftime("%Y-%m-%d",b.pagamento) >= ? AND strftime("%Y-%m-%d",b.pagamento) <= ? ORDER BY b.pagamento ASC''', (memini, memfim))  
           sqlres1=cursor.fetchall()
           
       else:
           cursor.execute(f'''SELECT a.codigo,c.nome,a.pagamento,a.valpagar,a.documento,a.tparcela,a.vencimento FROM  contasrec a, cliente c   WHERE a.codigo = c.codigo AND  strftime("%Y-%m-%d",a.pagamento) >= ? AND strftime("%Y-%m-%d",a.pagamento) <= ? ORDER BY a.pagamento DESC''', (memini, memfim))  
           sqlres=cursor.fetchall()
           cursor.execute(f'''SELECT b.codigo,d.nome,b.pagamento,b.valpagar,b.documento,b.tparcela,b.vencimento FROM  contas b, fornecedor d  WHERE b.codigo = d.codigo AND strftime("%Y-%m-%d",b.pagamento) >= ? AND strftime("%Y-%m-%d",b.pagamento) <= ? ORDER BY b.pagamento DESC''', (memini, memfim))  
           sqlres1=cursor.fetchall()
          
       if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta", janela4)
            cursor.close()
            return             
       else:
           pdfgeracaixa(sqlres,sqlres1,"rel_caixa.pdf") #gerar PDF
           if escolhido == "A":
              imprimepdf2("rel_caixa.pdf")
              cursor.close()              
           else:        
              abrirpdf2("rel_caixa.pdf")
              cursor.close()
           return
      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 283 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           cursor.close()
           return
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contas pagar linha 287 "+str(ex),janela4)
        cursor.close()
        return

def geracaixap(event):
   data = date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
#   data1="21/09/2023"
#   data5=  datetime.strptime(data1,"%d/%m/%Y").date()
   if dataini.get() !="":
       if datafim.get()=="":
         messagebox1("Data final precisa ser digitada",janela4)
         dataini.delete(0,END)
         return
   if datafim.get() !="":
       if dataini.get()=="":
         messagebox1("Data inicial precisa ser digitada",janela4)
         datafim.delete(0,END)
         return

   memini=dataini.get()
   memfim=datafim.get()
      
   memini = memini[6:]+"-"+memini[3:5]+"-"+memini[0:2]
   memfim= memfim[6:]+"-"+memfim[3:5]+"-"+memfim[0:2]

   #escolhido=escolha.get()
   escolhido=variaveis1.getescolhido()
   escolhido=variaveis1.setescolhido(escolha.get())
   #escolhido1=escolha1.get()   
   escolhido=variaveis1.setescolhido1(escolha1.get())
   escolhido1=variaveis1.getescolhido1()
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
       if escolhido1 == "A":
           cursor.execute('''SELECT a.codigo,c.nome,a.pagamento,a.valpagar,a.documento,a.tparcela,a.vencimento FROM  contasrec a, cliente c   WHERE a.codigo = c.codigo AND  strftime("%Y-%m-%d",a.vencimento) >= ? AND strftime("%Y-%m-%d",a.vencimento) <= ? ORDER BY a.vencimento ASC''', (memini, memfim))  
           sqlres=cursor.fetchall()
           cursor.execute('''SELECT b.codigo,d.nome,b.pagamento,b.valpagar,b.documento,b.tparcela,b.vencimento FROM  contas b, fornecedor d  WHERE b.codigo = d.codigo AND strftime("%Y-%m-%d",b.vencimento) >= ? AND strftime("%Y-%m-%d",b.vencimento) <= ? ORDER BY b.vencimento ASC''', (memini, memfim))  
           sqlres1=cursor.fetchall()
           
       else:
           cursor.execute('''SELECT a.codigo,c.nome,a.pagamento,a.valpagar,a.documento,a.tparcela,a.vencimento FROM  contasrec a, cliente c   WHERE a.codigo = c.codigo AND  strftime("%Y-%m-%d",a.vencimento) >= ? AND strftime("%Y-%m-%d",a.vencimento) <= ? ORDER BY a.vencimento DESC''', (memini, memfim))  
           sqlres=cursor.fetchall()
           cursor.execute('''SELECT b.codigo,d.nome,b.pagamento,b.valpagar,b.documento,b.tparcela,b.vencimento FROM  contas b, fornecedor d  WHERE b.codigo = d.codigo AND strftime("%Y-%m-%d",b.vencimento) >= ? AND strftime("%Y-%m-%d",b.vencimento) <= ? ORDER BY b.vencimento DESC''', (memini, memfim))  
           sqlres1=cursor.fetchall()
          
       if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta", janela4)
            cursor.close()
            return             
       else:
           pdfgeracaixa(sqlres,sqlres1,"rel_caixa.pdf") #gerar PDF
           if escolhido == "A":
              imprimepdf2("rel_caixa.pdf")
              cursor.close()              
           else:        
              abrirpdf2("rel_caixa.pdf")
              cursor.close()
           return
      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 283 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           cursor.close()
           return
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contas pagar linha 287 "+str(ex),janela4)
        cursor.close()
        return




def gerapdat(event):
   data = date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
#   data1="21/09/2023"
#   data5=  datetime.strptime(data1,"%d/%m/%Y").date()
   if dataini.get() !="":
       if datafim.get()=="":
         messagebox1("Data final precisa ser digitada",janela4)
         dataini.delete(0,END)
         return
   if datafim.get() !="":
       if dataini.get()=="":
         messagebox1("Data inicial precisa ser digitada",janela4)
         datafim.delete(0,END)
         return

   memini=dataini.get()
   memfim=datafim.get()
      
   memini = memini[6:]+"-"+memini[3:5]+"-"+memini[0:2]
   memfim= memfim[6:]+"-"+memfim[3:5]+"-"+memfim[0:2]

   #escolhido=escolha.get()
   escolhido=variaveis1.getescolhido()
   escolhido=variaveis1.setescolhido(escolha.get())
   #escolhido1=escolha1.get()   
   escolhido=variaveis1.setescolhido1(escolha1.get())
   escolhido1=variaveis1.getescolhido1()
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        if escolhido1 == "A" and dataini.get()=="":
          cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND a.pagamento='' AND strftime("%Y-%m-%d",a.vencimento) < ? ORDER BY a.vencimento ASC''', (data,))
   
        elif escolhido1=="D" and dataini.get()=="":
          cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND a.pagamento='' AND strftime("%Y-%m-%d",a.vencimento) < ? ORDER BY a.vencimento DESC''', (data,))
          
        elif escolhido1 == "A" and dataini.get()!="":
           cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo AND a.pagamento='' AND strftime("%Y-%m-%d",a.vencimento) >= ? AND strftime("%Y-%m-%d",a.vencimento) <= ? ORDER BY a.vencimento ASC''', (memini, memfim))  
        
        else:
           cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND a.pagamento='' AND strftime("%Y-%m-%d",a.vencimento) >= ? AND strftime("%Y-%m-%d",a.vencimento) <= ? ORDER BY a.vencimento DESC''', (memini, memfim))  

      
        
        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta", janela4)
            cursor.close()
            return             
        else:
           pdfgerado2(sqlres,"rel_atraso.pdf") #gerar PDF
           if escolhido == "A":
              imprimepdf2("rel_atraso.pdf")
              cursor.close()              
           else:        
              abrirpdf2("rel_atraso.pdf")
              cursor.close()
           return
      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 283 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           cursor.close()
           return
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contas pagar linha 287 "+str(ex),janela4)
        cursor.close()
        return

def gerapdf2(event):
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
   escolhido=variaveis1.getescolhido()
   #nomemem1= nomemem.get()
   
   #escolhido1=escolha1.get()   
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      #nomemem1=nomemem1+"%"
      #nome ou codigo
      try:
         #nomemem1= nomemem.get()
         #nomemem1="%"+nomemem1+"%"
         nomemem1= nomemem.get().strip()
         nomemem1= f"%{nomemem1}%"
         cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND b.nome LIKE ? ORDER BY b.nome ASC''', (nomemem1,))
            
     

       # cursor.execute(f"SELECT *  FROM contasrec  WHERE b.nome LIKE '{nomemem1}'  ORDER BY nome ASC")
     
         sqlres=cursor.fetchall()
         if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta", janela4)
            cursor.close()
            
         else:
           pdfgerado2(sqlres,"rel_nomep.pdf") #gerar PDF
           if escolhido == "A":
              imprimepdf2("rel_nomep.pdf")
              cursor.close()              
           else:        
              abrirpdf2("rel_nomep.pdf")
              cursor.close()

      except Error as ex: 
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           #messagebox1("Erro ao tentar ler o registro linha 332 "+str(ex),janela4)
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contas pagar linha 336 "+str(ex),janela4)
        cursor.close()

def gerapd1(event):
   data = date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
   

   #escolhido=escolha.get()
   #escolhido1=escolha1.get()  
   escolhido=variaveis1.setescolhido(escolha.get())
   escolhido1=variaveis1.setescolhido1(escolha1.get())
   escolhido=variaveis1.getescolhido() 
   escolhido1=variaveis1.getescolhido1()
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        if escolhido1 == "A":
           cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo   ORDER BY a.codigo ASC''')
        else:
           cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo   ORDER BY a.codigo DESC''')

      
        
        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta", janela4)
            cursor.close()
            return             
        else:
           pdfgerado2(sqlres,"rel_codigo.pdf") #gerar PDF
           if escolhido == "A":
              imprimepdf2("rel_codigo.pdf")
              cursor.close()              
           else:        
              abrirpdf2("rel_codigo.pdf")
              cursor.close
           return
      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 375 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           cursor.close()
           return
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contas pagar linha 379 "+str(ex),janela4)
        cursor.close()
        return
def geracompras(event):
    escolhido = variaveis1.setescolhido(escolha.get())
    escolhido = variaveis1.getescolhido()
    escolhido1 = variaveis1.setescolhido1(escolha1.get())
    escolhido1 = variaveis1.getescolhido1()
    
    try: 
        banco = sqlite3.connect('contaspagar.db')
        cursor = banco.cursor()
        try:
            if escolhido1 == "A":
                cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                         a.valpagar,a.documento,a.tparcela,a.inclusao
                                  FROM contasrec a, cliente b WHERE a.codigo = b.codigo ORDER BY a.compra ASC''')
            else:
                # CORRIGIDO: Removido o 'AND' que quebrava a sintaxe antes do ORDER BY
                cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                         a.valpagar,a.documento,a.tparcela,a.inclusao
                                  FROM contasrec a, cliente b WHERE a.codigo = b.codigo ORDER BY a.compra DESC''')

            sqlres = cursor.fetchall()
         
            if len(sqlres) == 0:
                messagebox1("Não tem dados a mostrar na consulta", janela4)
                cursor.close()
                return              
            else:
                pdfgerado2(sqlres, "rel_compras.pdf") # gerar PDF
                if escolhido == "A":
                    imprimepdf2("rel_compras.pdf")
                    cursor.close()              
                else:         
                    abrirpdf2("rel_compras.pdf")
                    cursor.close()
                return
        except Error as ex: 
            #messagebox1("Erro ao tentar ler o registro linha 418 " + str(ex), janela4)
            detalhes = traceback.format_exc()
            messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
            cursor.close()
            return
    except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 422 " + str(ex), janela4)
        return

def gerapdf(event):
    escolhido = variaveis1.setescolhido(escolha.get())
    escolhido = variaveis1.getescolhido()
    escolhido1 = variaveis1.setescolhido1(escolha1.get())   
    escolhido1 = variaveis1.getescolhido1()

    try: 
        banco = sqlite3.connect('contaspagar.db')
        cursor = banco.cursor()
        try:
            if escolhido1 == "A":
                cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                         a.valpagar,a.documento,a.tparcela,a.inclusao 
                                  FROM contasrec a, cliente b WHERE a.codigo = b.codigo ORDER BY b.nome ASC''')
            else:
                cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                         a.valpagar,a.documento,a.tparcela,a.inclusao 
                                  FROM contasrec a, cliente b WHERE a.codigo = b.codigo ORDER BY b.nome DESC''')
            
            # COMPLETADO: Adicionado o fluxo que estava cortado no seu código original
            sqlres = cursor.fetchall()
            
            if len(sqlres) == 0:
                messagebox1("Não tem dados a mostrar na consulta", janela4)
                cursor.close()
                return
            else:
                pdfgerado2(sqlres, "rel_nome.pdf")
                if escolhido == "A":
                    imprimepdf2("rel_nome.pdf")
                    cursor.close()
                else:
                    abrirpdf2("rel_nome.pdf")
                    cursor.close()
                return
                
        except Error as ex:
            messagebox1("Erro ao ler registros no gerapdf: " + str(ex), janela4)
            cursor.close()
    except Error as ex:
        messagebox1("Erro de conexão no gerapdf: " + str(ex), janela4)
def gerapdf(event):
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
   escolhido=variaveis1.getescolhido()
   #escolhido1=escolha1.get()
   escolhido1=variaveis1.setescolhido1(escolha1.get())   
   escolhido1=variaveis1.getescolhido1()
   data = date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
  

   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        if escolhido1 == "A":
           cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao 
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo   ORDER BY b.nome ASC''')
        else:
           cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo   ORDER BY b.nome DESC''')

      
        
        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta", janela4)
            cursor.close()
            return             
        else:
           pdfgerado2(sqlres,"rel_nome.pdf") #gerar PDF
           if escolhido == "A":
              imprimepdf2("rel_nome.pdf")
              cursor.close()              
           else:        
              abrirpdf2("rel_nome.pdf")
              cursor.close()
           return
      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 462 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           cursor.close()
           return
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 466 "+str(ex),janela4)
        cursor.close()
        return
        
def moverpdf2(arquivo):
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

def rel_nome2(janela3):
   global janela4 
   #global escolhido
   #global escolhido1
   global escolha
   global escolha1
   escolha=StringVar(value="D")
   escolha1=StringVar(value="A")
  
   janela4 = Toplevel()
   janela4.title("Relatório por Nome ESC para SAIR  F3 - Gerar relatório")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,600, 500, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   label = Label(janela4,text="Relatório por Nome geração em PDF ",font = ("Arial Bold", 12))
   label.place(relx=0.25, rely=0.2)
   optado2= Radiobutton(janela4, text="Crescente", value="A", variable=escolha1,font = ("Arial Bold", 9))
   optado2.place(relx=0.2,rely=0.3)
   optado3= Radiobutton(janela4, text= "Decrescente", value="D", variable=escolha1)
   optado3.place(relx=0.5,rely=0.3)
   #escolhido1=escolha1.get()
   escolhido1=variaveis1.setescolhido1(escolha1.get())  
   optado= Radiobutton(janela4, text="Imprimir Gerar PDF", value="A", variable=escolha,font = ("Arial Bold", 9))
   optado.place(relx=0.2,rely=0.4)
   optado1= Radiobutton(janela4, text= "Não Imprimir e Gerar e Abrir PDF", value="D", variable=escolha)
   optado1.place(relx=0.5,rely=0.4)
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: gerapdf3())
   #keyboard.on_press_key("f3", lambda _: gerapdf())
   
   janela4.bind("<F3>", gerapdf)

   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   #keyboard.on_press_key("f6", lambda _: moverpdf("rel_nome.pdf"))


def rel_vencimento(janela3):
   global janela4 
   #global escolhido
   #global escolhido1
   global escolha
   global escolha1
   global dataini 
   global datafim

   escolha=StringVar(value="D")
   escolha1=StringVar(value="A")
  
   janela4 = Toplevel()
   janela4.title("Relatório por Vencimento ESC para SAIR  F3 - Gerar relatório")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,600, 500, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   label = Label(janela4,text="Relatório por Vencimento geração em PDF ",font = ("Arial Bold", 12))
   label.place(relx=0.25, rely=0.2)
   optado2= Radiobutton(janela4, text="Crescente", value="A", variable=escolha1,font = ("Arial Bold", 9))
   optado2.place(relx=0.2,rely=0.3)
   optado3= Radiobutton(janela4, text= "Decrescente", value="D", variable=escolha1)
   optado3.place(relx=0.5,rely=0.3)
   #escolhido1=escolha1.get()
   escolhido1=variaveis1.setescolhido1(escolha1.get())  
   optado= Radiobutton(janela4, text="Imprimir Gerar PDF", value="A", variable=escolha,font = ("Arial Bold", 9))
   optado.place(relx=0.2,rely=0.4)
   optado1= Radiobutton(janela4, text= "Não Imprimir e Gerar e Abrir PDF", value="D", variable=escolha)
   optado1.place(relx=0.5,rely=0.4)
   Label(janela4, text="Data Inicial:", font=('Arial', 9)).place(relx=0.2,rely=0.5)   
   dataini = Entry(janela4,width=15)
   dataini.place(relx=0.32,rely=0.5)
   Label(janela4, text="Data Final:", font=('Arial', 9)).place(relx=0.51,rely=0.5)   
   datafim = Entry(janela4,width=15)
   datafim.place(relx=0.62,rely=0.5)
   dataini.bind("<KeyRelease>", dadosdataini)
   datafim.bind("<KeyRelease>", dadosdatafim)
   dataini.bind("<FocusIn>",vercampos1)
   datafim.bind("<FocusIn>",vercampos1)

   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: gerapdf3())
   janela4.bind("<F3>", gerapdv)
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   #shutil.move("caminhoa/arquivo.txt", "caminhob/arquivo.txt")

def rel_caixa(janela3):
   global janela4 
   #global escolhido
   #global escolhido1
   global escolha
   global escolha1
   global dataini 
   global datafim

   escolha=StringVar(value="D")
   escolha1=StringVar(value="A")
  
   janela4 = Toplevel()
   janela4.title("Relatório por Pagamento ESC para SAIR  F3 - Gerar relatório")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,600, 500, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   label = Label(janela4,text="Relatório Caixa Real geração em PDF ",font = ("Arial Bold", 12))
   label.place(relx=0.25, rely=0.2)
   optado2= Radiobutton(janela4, text="Ascendente", value="A", variable=escolha1,font = ("Arial Bold", 9))
   optado2.place(relx=0.2,rely=0.3)
   optado3= Radiobutton(janela4, text= "Descendente", value="D", variable=escolha1)
   optado3.place(relx=0.5,rely=0.3)
   #escolhido1=escolha1.get()  
   escolhido1=variaveis1.setescolhido1(escolha1.get())
   optado= Radiobutton(janela4, text="Imprimir Gerar PDF", value="A", variable=escolha,font = ("Arial Bold", 9))
   optado.place(relx=0.2,rely=0.4)
   optado1= Radiobutton(janela4, text= "Não Imprimir e Gerar e Abrir PDF", value="D", variable=escolha)
   optado1.place(relx=0.5,rely=0.4)
   Label(janela4, text="Data Inicial:", font=('Arial', 9)).place(relx=0.2,rely=0.5)   
   dataini = Entry(janela4,width=15)
   dataini.place(relx=0.32,rely=0.5)
   Label(janela4, text="Data Final:", font=('Arial', 9)).place(relx=0.51,rely=0.5)   
   datafim = Entry(janela4,width=15)
   datafim.place(relx=0.62,rely=0.5)
   dataini.bind("<KeyRelease>", dadosdataini)
   datafim.bind("<KeyRelease>", dadosdatafim)
   dataini.bind("<FocusIn>",vercampos1)
   datafim.bind("<FocusIn>",vercampos1)

   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: gerapdf3())
   janela4.bind("<F3>", geracaixa)
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   #shutil.move("caminhoa/arquivo.txt", "caminhob/arquivo.txt")

def rel_caixap(janela3):
   global janela4 
   #global escolhido
   #global escolhido1
   global escolha
   global escolha1
   global dataini 
   global datafim

   escolha=StringVar(value="D")
   escolha1=StringVar(value="A")
  
   janela4 = Toplevel()
   janela4.title("Relatório por Pagamento ESC para SAIR  F3 - Gerar relatório")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,600, 500, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   label = Label(janela4,text="Relatório Caixa Previsto geração em PDF ",font = ("Arial Bold", 12))
   label.place(relx=0.25, rely=0.2)
   optado2= Radiobutton(janela4, text="Ascendente", value="A", variable=escolha1,font = ("Arial Bold", 9))
   optado2.place(relx=0.2,rely=0.3)
   optado3= Radiobutton(janela4, text= "Descendente", value="D", variable=escolha1)
   optado3.place(relx=0.5,rely=0.3)
   #escolhido1=escolha1.get()  
   escolhido1=variaveis1.setescolhido1(escolha1.get())
   optado= Radiobutton(janela4, text="Imprimir Gerar PDF", value="A", variable=escolha,font = ("Arial Bold", 9))
   optado.place(relx=0.2,rely=0.4)
   optado1= Radiobutton(janela4, text= "Não Imprimir e Gerar e Abrir PDF", value="D", variable=escolha)
   optado1.place(relx=0.5,rely=0.4)
   Label(janela4, text="Data Inicial:", font=('Arial', 9)).place(relx=0.2,rely=0.5)   
   dataini = Entry(janela4,width=15)
   dataini.place(relx=0.32,rely=0.5)
   Label(janela4, text="Data Final:", font=('Arial', 9)).place(relx=0.51,rely=0.5)   
   datafim = Entry(janela4,width=15)
   datafim.place(relx=0.62,rely=0.5)
   dataini.bind("<KeyRelease>", dadosdataini)
   datafim.bind("<KeyRelease>", dadosdatafim)
   dataini.bind("<FocusIn>",vercampos1)
   datafim.bind("<FocusIn>",vercampos1)

   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: gerapdf3())
   janela4.bind("<F3>", geracaixap)
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   #shutil.move("caminhoa/arquivo.txt", "caminhob/arquivo.txt")

def rel_atraso(janela3):
   global janela4 
   #global escolhido
   #global escolhido1
   global escolha
   global escolha1
   global dataini 
   global datafim

   escolha=StringVar(value="D")
   escolha1=StringVar(value="A")
  
   janela4 = Toplevel()
   janela4.title("Relatório por Pagamento ESC para SAIR  F3 - Gerar relatório")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,600, 500, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   label = Label(janela4,text="Relatório por Atraso de Pagamento geração em PDF ",font = ("Arial Bold", 12))
   label.place(relx=0.25, rely=0.2)
   optado2= Radiobutton(janela4, text="Ascendente", value="A", variable=escolha1,font = ("Arial Bold", 9))
   optado2.place(relx=0.2,rely=0.3)
   optado3= Radiobutton(janela4, text= "Descendente", value="D", variable=escolha1)
   optado3.place(relx=0.5,rely=0.3)
   #escolhido1=escolha1.get()  
   escolhido1=variaveis1.setescolhido1(escolha1.get())
   optado= Radiobutton(janela4, text="Imprimir Gerar PDF", value="A", variable=escolha,font = ("Arial Bold", 9))
   optado.place(relx=0.2,rely=0.4)
   optado1= Radiobutton(janela4, text= "Não Imprimir e Gerar e Abrir PDF", value="D", variable=escolha)
   optado1.place(relx=0.5,rely=0.4)
   Label(janela4, text="Data Inicial:", font=('Arial', 9)).place(relx=0.2,rely=0.5)   
   dataini = Entry(janela4,width=15)
   dataini.place(relx=0.32,rely=0.5)
   Label(janela4, text="Data Final:", font=('Arial', 9)).place(relx=0.51,rely=0.5)   
   datafim = Entry(janela4,width=15)
   datafim.place(relx=0.62,rely=0.5)
   dataini.bind("<KeyRelease>", dadosdataini)
   datafim.bind("<KeyRelease>", dadosdatafim)
   dataini.bind("<FocusIn>",vercampos1)
   datafim.bind("<FocusIn>",vercampos1)

   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: gerapdf3())
   janela4.bind("<F3>", gerapdat)
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   #shutil.move("caminhoa/arquivo.txt", "caminhob/arquivo.txt")

def rel_compras(janela3):
   global janela4 
   #global escolhido
   #global escolhido1
   global escolha
   global escolha1
   escolha=StringVar(value="D")
   escolha1=StringVar(value="A")
  
   janela4 = Toplevel()
   janela4.title("Relatório por Compra ESC para SAIR  F3 - Gerar relatório")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,600, 500, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   label = Label(janela4,text="Relatório por Compras geração em PDF ",font = ("Arial Bold", 12))
   label.place(relx=0.25, rely=0.2)
   optado2= Radiobutton(janela4, text="Ascendente", value="A", variable=escolha1,font = ("Arial Bold", 9))
   optado2.place(relx=0.2,rely=0.3)
   optado3= Radiobutton(janela4, text= "Descendente", value="D", variable=escolha1)
   optado3.place(relx=0.5,rely=0.3)
   #escolhido1=escolha1.get()  
   escolhido1=variaveis1.setescolhido1(escolha1.get())
   optado= Radiobutton(janela4, text="Imprimir Gerar PDF", value="A", variable=escolha,font = ("Arial Bold", 9))
   optado.place(relx=0.2,rely=0.4)
   optado1= Radiobutton(janela4, text= "Não Imprimir e Gerar e Abrir PDF", value="D", variable=escolha)
   optado1.place(relx=0.5,rely=0.4)
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: gerapdf3())
   janela4.bind("<F3>", geracompras)
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   #shutil.move("caminhoa/arquivo.txt", "caminhob/arquivo.txt")

def rel_pagamento(janela3):
   global janela4 
   #global escolhido
   #global escolhido1
   global escolha
   global escolha1
   escolha=StringVar(value="D")
   escolha1=StringVar(value="A")
  
   janela4 = Toplevel()
   janela4.title("Relatório por Pagamento ESC para SAIR  F3 - Gerar relatório")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,600, 500, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   label = Label(janela4,text="Relatório por Pagamento geração em PDF ",font = ("Arial Bold", 12))
   label.place(relx=0.25, rely=0.2)
   optado2= Radiobutton(janela4, text="Ascendente", value="A", variable=escolha1,font = ("Arial Bold", 9))
   optado2.place(relx=0.2,rely=0.3)
   optado3= Radiobutton(janela4, text= "Descendente", value="D", variable=escolha1)
   optado3.place(relx=0.5,rely=0.3)
   #escolhido1=escolha1.get()  
   escolhido1=variaveis1.setescolhido1(escolha1.get())
   optado= Radiobutton(janela4, text="Imprimir Gerar PDF", value="A", variable=escolha,font = ("Arial Bold", 9))
   optado.place(relx=0.2,rely=0.4)
   optado1= Radiobutton(janela4, text= "Não Imprimir e Gerar e Abrir PDF", value="D", variable=escolha)
   optado1.place(relx=0.5,rely=0.4)
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: gerapdf3())
   janela4.bind("<F3>", gerapdp)
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   #shutil.move("caminhoa/arquivo.txt", "caminhob/arquivo.txt")

def rel_nomep2(janela3):
   global janela4 
   #global escolhido
   global nomemem
   global escolha
   #global escolhido1

   escolha=StringVar(value="D")
   janela4 = Toplevel()
   janela4.title("Relatório por parte do Nome ESC para SAIR  F3 - Gerar relatório")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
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
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
  
   
def rel_codigo2(janela3):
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
   centro=centralizacao(janela4,600, 500, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   label = Label(janela4,text="Relatório por Código geração em PDF ",font = ("Arial Bold", 12))
   label.place(relx=0.25, rely=0.2)
   optado2= Radiobutton(janela4, text="Ascendente", value="A", variable=escolha1,font = ("Arial Bold", 9))
   optado2.place(relx=0.2,rely=0.3)
   optado3= Radiobutton(janela4, text= "Descendente", value="D", variable=escolha1)
   optado3.place(relx=0.5,rely=0.3)
   #escolhido1=escolha1.get()  
   escolhido1=variaveis1.setescolhido1(escolha1.get())
   optado= Radiobutton(janela4, text="Imprimir Gerar PDF", value="A", variable=escolha,font = ("Arial Bold", 9))
   optado.place(relx=0.2,rely=0.4)
   optado1= Radiobutton(janela4, text= "Não Imprimir e Gerar e Abrir PDF", value="D", variable=escolha)
   optado1.place(relx=0.5,rely=0.4)
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
   
   #keyboard.on_press_key("f3", lambda _: gerapdf1())
   janela4.bind("<F3>", gerapd1)
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   #shutil.move("caminhoa/arquivo.txt", "caminhob/arquivo.txt")def rel_codigo(janela3):
   




                  
   
    
 
 

def tab_order2():
  tela.codigo.focus
  widgets = [tela.codigo,tela.documento,tela.tparcela,tela.compra,tela.vencimento,tela.descricao,tela.pagamento,tela.valpagar]
  for w in widgets:
     w.lift()

  return


def vercliente(event):
   if len(tela.codigo.get())==1:
       tela.codigo.insert(1, "C")
   if len(tela.codigo.get())!=5:
      return

   sqleres=""
   manutencao=variaveis.getmanutencao()
   opcao=variaveis.getopcao() 
   if len(tela.codigo.get())!=5:
        messagebox1("codigo tem que ter tamanho 5",manutencao)
      
        tela.codigo.focus()
        return
   #
   tela.nome.delete(0,END)
   tela.compra.delete(0,END) 
   tela.vencimento.delete(0,END) 
   tela.descricao.delete(0,END)
   tela.pagamento.delete(0,END)
   tela.valpagar.delete(0,END)
   tela.documento.delete(0, END) 
   tela.tparcela.delete(0,END)
   
   #
   codigomem=tela.codigo.get()         
   sql=  f"SELECT nome FROM cliente WHERE codigo = '{codigomem}'"  
   mensagem="cliente"       
   
   
   sqlres=lertabela(sql,codigomem,manutencao,mensagem,opcao)
   if len(sqlres)==0:
         rotina, linha = funcaomensagem()  # Pega rotina e linha de onde funcao foi chamada
         # Envia a mensagem junto com o nome da rotina e a linha capturada para a janela
         messagebox1(f"codigo  não existe em cliente \n[{rotina} - linha {linha}]", manutencao)  
         
         #messagebox1("codigo não existe em cliente",manutencao)
         limpacamposcontasrec()
         tela.codigo.focus()
         return
   tela.nome.insert(0, sqlres[0][0])
   tela.documento.focus()
   return


def verchave(event):
  sqlres=""

  if len(tela.tparcela.get()) == 0:
      return
  if len(tela.tparcela.get()) < 3 and tela.tparcela.get().isnumeric():
     return
  manutencao=variaveis.getmanutencao()
  opcao=variaveis.getopcao() 
  if not tela.tparcela.get().isnumeric():
     messagebox1("é necessário preencher nr parcela com numeros e tamanho  3 ",manutencao)
     tela.tparcela.delete(0,END)
     tela.tparcela.focus()
     return
  
  if len(tela.tparcela.get()) > 3:
      messagebox1("é necessário preencher nr parcela  tamanho  3 ",manutencao)
      tela.tparcela.delete(0,END)
      tela.tparcela.focus()
      return
  
  if len(tela.codigo.get()) !=5:
    messagebox1("tamanho do campo codigo cliente  é 5 ",manutencao)
    tela.tparcela.delete(0,END)
    tela.codigo.delete(0,END)
    tela.documento.delete(0,END)
    tela.codigo.focus()
    return  
  
  if len(tela.documento.get())==0 or len(tela.documento.get())>20:
    messagebox1("Informação: digite o Nome esta vazio ou é maior que 20",manutencao)
    tela.tparcela.delete(0,END)
    tela.codigo.delete(0,END)
    tela.documento.delete(0,END)
    tela.codigo.focus()
    return           
  

     
     

  tela.compra.delete(0,END) 
  tela.vencimento.delete(0,END) 
  tela.descricao.delete(0,END)
  tela.pagamento.delete(0,END)
  tela.valpagar.delete(0,END)


  codigomem=tela.codigo.get().upper()
  documentomem=tela.documento.get()
  tparcelamem=tela.tparcela.get()

  sql='''SELECT a.codigo,b.nome,a.documento,a.tparcela,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND a.codigo = ? AND a.documento = ? AND a.tparcela = ?'''
        
  mensagem="Contas"        
  sqlres=lertabela1(sql,codigomem,documentomem,tparcelamem,manutencao,mensagem,opcao)
  if len(sqlres)!=0:
   if opcao ==1:
     messagebox1("Registro já existe não pode ser incluido ",manutencao)
     limpacamposcontasrec()
     tela.codigo.focus()
     return
   else:
     for (c,n,doc,par,com,ven,desc,dpg,val,inc) in sqlres:
       tela.compra.insert(0, recupdata(com))
       tela.vencimento.insert(0,recupdata(ven))
       tela.descricao.insert(0, desc) 
       tela.pagamento.insert(0, recupdata(dpg))
       tela.inclusao.insert(0, recupdata(inc)) 
       tela.valpagar.insert(0, recuperaval(val))
  else:
    if opcao==1:
       if tela.tparcela.get()> "001":
        tparcelamem1="001"
        sql=f'''SELECT a.codigo,b.nome,a.documento,a.tparcela,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND a.codigo = '{codigomem}' AND a.documento = '{documentomem}' AND a.tparcela = '{tparcelamem1}' '''
       
        sqlres=lertabela1(sql,codigomem,documentomem,tparcelamem1,manutencao,mensagem,opcao)
        if len(sqlres)!=0:
         for (c,n,doc,par,com,ven,desc,dpg,val) in sqlres:
          tela.compra.insert(0, recupdata(com))   
          tela.descricao.insert(0, sqlres[0][6])
         tela.vencimento.focus()
         return                     
        else:
          messagebox1("não existe a parcela 001 trocando parcela",manutencao)
          tela.tparcela.delete(0,END)
          tela.tparcela.insert(0, "001")
          tela.compra.focus()
          return   
       else:  
        tela.compra.focus()
        return 
    else:
       limpacamposcontasrec()
       tela.codigo.focus()
       return

def valores(valor):
   while True:
    if valor.find('.')==-1:
     break
    else:
     valor = valor.replace('.','')
   valor=valor.replace(',','.')  
   return valor

def dataa(datav):
   
   memdata = datav[6:]+"-"+datav[3:5]+"-"+datav[0:2]
   return memdata


def incluircontasrec():
   manutencao=variaveis.getmanutencao()   
   if len(tela.codigo.get())!=5:
        messagebox1("codigo tamanho 5",manutencao)
        limpacamposcontasrec()
        tela.codigo.focus()
        return
   if len(tela.documento.get()) ==0:
        messagebox1(" digite documento  ",manutencao)
        limpacamposcontasrec()
        tela.documento.focus()
        return
   if len(tela.tparcela.get()) != 3:
        messagebox1("parcela tamanho 3 digite ",manutencao)
        limpacamposcontasrec() 
        tela.tparcela.focus()
        return     
   if len(tela.compra.get())!=10:
      messagebox1("Informação: digite a compra  esta vazio ",manutencao)
      tela.compra.focus()
      return
   if len(tela.vencimento.get())!=10: 
        messagebox1("Informação: Data de Vencimento esta vazio",manutencao)
        tela.vencimento.focus()
        return
   if len(tela.pagamento.get())!=0:
        if len(tela.pagamento.get())!=10: 
          messagebox1("Informação: Data de pagamento tamanho 10",manutencao)
          tela.pagamento.focus()
          return        
        


   if len(tela.documento.get())==0 or len(tela.documento.get())>20:
        messagebox1("Informação: digite o DOCUMENTO esta vazio ou é maior que 20",manutencao)
        tela.documento.focus()
        return
   if  not tela.tparcela.get().isnumeric() and tela.tparcela.get()!=3:          
        messagebox1("preencher nr parcela com numeros e tamanho  3 ",manutencao)
        tela.tparcela.delete(0,END)
        tela.tparcela.focus()  
        return  
               
   if len(tela.descricao.get())==0 or len(tela.descricao.get())>50: 
         messagebox1("Falta decrição da compra ou tamanho maior 50",manutencao)
         tela.descricao.focus()
         return
       
      
   try:
        banco = sqlite3.connect('contaspagar.db')
        cursor = banco.cursor()
        codigomem=tela.codigo.get()
        documentomem=tela.documento.get()
        tparcelamem = tela.tparcela.get()
        compramem=dataa(tela.compra.get())
        vencimentomem= dataa(tela.vencimento.get())
        #inclusaomem= dataa(tela.inclusao.get())
        descricaomem=tela.descricao.get()
        if tela.pagamento.get()!="":
          pagamentomem=dataa(tela.pagamento.get()) 
        else:    
         pagamentomem=tela.pagamento.get()

        
        valpagarmem= valores(tela.valpagar.get())
        if len(tela.pagamento.get())!=0:
         if vencimentomem > pagamentomem:
             tela.vencimento.delete(0, END)
             tela.vencimento.insert(0, tela.pagamento.get())
             vencimentomem=pagamentomem
             

        res = messagebox.askquestion('Confirma Inclusão', 'yes para sim - no para não')
        if res == 'yes':
          try:
       
            banco = sqlite3.connect('contaspagar.db')
            cursor = banco.cursor()
            '''
                                             (codigo varchar(5)  NOT NULL,
                                               documento varchar(20),
                                               tparcela varchar(3), 
                                               compra TEXT NOT NULL, 
                                               vencimento TEXT NOT NULL,
                                               descricao varchar(50),
                                               pagamento TEXT,
                                               valpagar REAL(14,2) NOT NULL,
                                               PRIMARY KEY (codigo,documento,tparcela),   
                                               FOREIGN KEY(codigo) REFERENCES  cliente(codigo)
            '''
            # Mapeia as colunas explicitamente e passa os valores em uma tupla:
            sql = '''
            INSERT INTO contasrec (
                  codigo, documento, tparcela, compra, vencimento, 
                  descricao, pagamento, valpagar, inclusao
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, DATE('now'))
            '''

            dados = (
                  codigomem, documentomem, tparcelamem, compramem, vencimentomem,
                  descricaomem, pagamentomem, valpagarmem 
               )

            cursor.execute(sql, dados)

            #cursor.execute(f'''INSERT INTO contasrec VALUES('{codigomem}','{documentomem}','{tparcelamem}','{compramem}','{vencimentomem}',
            #                                                 '{descricaomem}','{pagamentomem}',
            #                                                      '{valpagarmem}', '{inclusaomem}'
            #                                                        )''')
               
                     
            banco.commit()
            cursor.close()
            messagebox1("registro Incluido com sucesso",manutencao)     
            limpacamposcontasrec()   
            tela.codigo.focus()
          except Error as ex:
            detalhes = traceback.format_exc()
            messagebox1(f"erro ao gravar tabela contasrec {ex}\n\n{detalhes}", janela4) 
            #messagebox1("erro ao gravar tabela contasrec linha 1062 "+ str(ex),manutencao)       
            limpacamposcontasrec()
        else:
           messagebox1("Registro não foi gravado",manutencao)

   except Error as ex:
       #messagebox1("erro ao conectar com banco de dados linha 995 "+ str(ex),manutencao)
       detalhes = traceback.format_exc()
       messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", manutencao)
       limpacamposcontasrec()   
       tela.codigo.focus()
       return


def verificadatac(memdata1):

    data2=memdata1.split('/')

    dia = int(data2[0])
    mes = int(data2[1] )
    ano = int(data2[2])

    valida = False
    
    # Meses com 31 dias
    if( mes==1 or mes==3 or mes==5 or mes==7 or \
        mes==8 or mes==10 or mes==12):
        if(dia<=31):
            valida = True
    # Meses com 30 dias
    elif( mes==4 or mes==6 or mes==9 or mes==11):
        if(dia<=30):
            valida = True
    elif mes==2:
        # Testa se é bissexto
        if (ano%4==0 and ano%100!=0) or (ano%400==0):
            if(dia<=29):
                valida = True
        elif(dia<=28):
                valida = True

    if(valida) == False:
        manutencao=variaveis.getmanutencao()
        messagebox1("Data Inválida digite novamente",manutencao)
        return valida 
    return valida


def dadosdatac(event):
#############
 # Pega dinamicamente o campo que disparou o evento (ent_inic ou ent_venc)
 memdata = event.widget   
 indice=len(memdata.get())
 if indice==0:
   return
 indice=indice-1
##############
#  indice=len(tela.compra.get())
#  if indice==0:
#    return
#  indice=indice-1
 manutencao=variaveis.getmanutencao()
 
 #memdata=tela.compra.get()
 
 if str(indice) in ("0","1","3","4","6","7","8","9"):
    if memdata[indice].isnumeric():
       if indice ==1 or indice ==4:
          memdata=memdata+"/"
          tela.compra.delete(0,END)
          tela.compra.insert(0,memdata)
          return
       elif indice == 9:
           valida=verificadatac(memdata)
           if valida==False:
             tela.compra.delete(0,END) 
             tela.compra.focus()
             return
           else:
             return 
       else:         
           return
    else:
      messagebox1("data tem que ser numerica nessa posição",manutencao) 
      tela.compra.delete(0,END)
      tela.compra.focus()
      return
 
 elif indice==2 or indice==5:
     if memdata[indice] not in ("/"):
         messagebox1("digite barra automatica nesta posição é data",manutencao)
         tela.compra.delete(0,END)
         tela.compra.focus()
         return   
     else:
        return 
   
 if len(tela.compra.get())==0:
      tela.compra.focus()
      return 
 if len(tela.compra.get()) ==1:
    digitado=tela.compra.get()
    if digitado in ("0","1","2","3","4","5","6","7","8","9"):
       return
    else: 
       messagebox1("digite números é data",manutencao)
       tela.compra.delete(0,END)
       tela.compra.focus()   
       return
 if len(tela.compra.get()) ==2:
      memdata=tela.compra.get()
      if memdata.isnumeric():
         memdata=memdata+"/"
         tela.compra.delete(0,END)
         tela.compra.insert(0,memdata)
      else:
         messagebox1("digite números é data",manutencao)
         tela.compra.delete(0,END)
         tela.compra.focus()
         return   
 elif len(tela.compra.get())==5:
         memdata1=tela.compra.get()
         memdata=tela.compra.get().split('/')
         memdata=memdata[1]
         if memdata[1].isnumeric():
           memdata1=memdata1+"/"
           tela.compra.delete(0,END)
           tela.compra.insert(0,memdata1)
           return
         else:
           messagebox1("digite números é data",manutencao)
           tela.compra.delete(0,END)
           tela.compra.focus()   
           return
 elif len(tela.compra.get())==10:
         memdata=tela.compra.get()
         memdata1=memdata
         memdata=tela.compra.get().split('/')
         memdata=memdata[2]
         if memdata[2].isnumeric():
           tela.compra.delete(0,END)
           tela.compra.insert(0,memdata1)
           valida=verificadatac(memdata1)
           if valida==False:
             tela.compra.delete(0,END) 
             tela.compra.focus()   
           return
         else:
           messagebox1("digite números é data",manutencao) 
           tela.compra.delete(0,END)
           tela.compra.focus()   
           return
                    
         
def dadosdatav(event):
 indice=len(tela.vencimento.get())
 if indice==0:
   return
 indice=indice-1
 manutencao=variaveis.getmanutencao() 
 
 memdata=tela.vencimento.get()
 
 if str(indice) in ("0","1","3","4","6","7","8","9"):
    if memdata[indice].isnumeric():
       if indice ==1 or indice ==4:
          memdata=memdata+"/"
          tela.vencimento.delete(0,END)
          tela.vencimento.insert(0,memdata)
          return
       elif indice == 9:
           valida=verificadatac(memdata)
           if valida==False:
             tela.vencimento.delete(0,END) 
             tela.vencimento.focus()
             return
           else:
             return 
       else:         
           return
    else:
      messagebox1("data tem que ser numerica nessa posição",manutencao) 
      tela.vencimento.delete(0,END)
      tela.vencimento.focus()
      return
 
 elif indice==2 or indice==5:
     if memdata[indice] not in ("/"):
         messagebox1("digite barra automatica nesta posição é data",manutencao)
         tela.vencimento.delete(0,END)
         tela.vencimento.focus()
         return   
     else:
        return 
   
 if len(tela.vencimento.get())==0:
      tela.vencimento.focus()
      return 
 if len(tela.vencimento.get()) ==1:
    digitado=tela.vencimento.get()
    if digitado in ("0","1","2","3","4","5","6","7","8","9"):
       return
    else: 
       messagebox1("digite números é data",manutencao)
       tela.vencimento.delete(0,END)
       tela.vencimento.focus()   
       return
 if len(tela.vencimento.get()) ==2:
      memdata=tela.vencimento.get()
      if memdata.isnumeric():
         memdata=memdata+"/"
         tela.vencimento.delete(0,END)
         tela.vencimento.insert(0,memdata)
      else:
         messagebox1("digite números é data",manutencao)
         tela.vencimento.delete(0,END)
         tela.vencimento.focus()
         return   
 elif len(tela.vencimento.get())==5:
         memdata1=tela.vencimento.get()
         memdata=tela.vencimento.get().split('/')
         memdata=memdata[1]
         if memdata[1].isnumeric():
           memdata1=memdata1+"/"
           tela.vencimento.delete(0,END)
           tela.vencimento.insert(0,memdata1)
           return
         else:
           messagebox1("digite números é data",manutencao)
           tela.vencimento.delete(0,END)
           tela.vencimento.focus()   
           return
 elif len(tela.vencimento.get())==10:
         memdata=tela.vencimento.get()
         memdata1=memdata
         memdata=tela.vencimento.get().split('/')
         memdata=memdata[2]
         if memdata[2].isnumeric():
           tela.vencimento.delete(0,END)
           tela.vencimento.insert(0,memdata1)
           valida=verificadatac(memdata1)
           if valida==False:
             tela.vencimento.delete(0,END) 
             tela.vencimento.focus()   
           return
         else:
           messagebox1("digite números é data",manutencao) 
           tela.vencimento.delete(0,END)
           tela.vencimento.focus()   
           return
                    

              
def dadosdatap(event):
 indice=len(tela.pagamento.get())
 if indice==0:
   return
 indice=indice-1

 
 manutencao=variaveis.getmanutencao()
 memdata=tela.pagamento.get()
 
 if str(indice) in ("0","1","3","4","6","7","8","9"):
    if memdata[indice].isnumeric():
       if indice ==1 or indice ==4:
          memdata=memdata+"/"
          tela.pagamento.delete(0,END)
          tela.pagamento.insert(0,memdata)
          return
       elif indice == 9:
           valida=verificadatac(memdata)
           if valida==False:
             tela.pagamento.delete(0,END) 
             tela.pagamento.focus()
             return
           else:
             return 
       else:         
           return
    else:
      messagebox1("data tem que ser numerica nessa posição",manutencao) 
      tela.pagamento.delete(0,END)
      tela.pagamento.focus()
      return
 
 elif indice==2 or indice==5:
     if memdata[indice] not in ("/"):
         messagebox1("digite barra automatica nesta posição é data",manutencao)
         tela.pagamento.delete(0,END)
         tela.pagamento.focus()
         return   
     else:
        return 
   
 if len(tela.pagamento.get())==0:
      tela.pagamento.focus()
      return 
 if len(tela.pagamento.get()) ==1:
    digitado=tela.pagamento.get()
    if digitado in ("0","1","2","3","4","5","6","7","8","9"):
       return
    else: 
       messagebox1("digite números é data",manutencao)
       tela.pagamento.delete(0,END)
       tela.pagamento.focus()   
       return
 if len(tela.pagamento.get()) ==2:
      memdata=tela.pagamento.get()
      if memdata.isnumeric():
         memdata=memdata+"/"
         tela.pagamento.delete(0,END)
         tela.pagamento.insert(0,memdata)
      else:
         messagebox1("digite números é data",manutencao)
         tela.pagamento.delete(0,END)
         tela.pagamento.focus()
         return   
 elif len(tela.pagamento.get())==5:
         memdata1=tela.pagamento.get()
         memdata=tela.pagamento.get().split('/')
         memdata=memdata[1]
         if memdata[1].isnumeric():
           memdata1=memdata1+"/"
           tela.pagamento.delete(0,END)
           tela.pagamento.insert(0,memdata1)
           return
         else:
           messagebox1("digite números é data",manutencao)
           tela.pagamento.delete(0,END)
           tela.pagamento.focus()   
           return
 elif len(tela.pagamento.get())==10:
         memdata=tela.pagamento.get()
         memdata1=memdata
         memdata=tela.pagamento.get().split('/')
         memdata=memdata[2]
         if memdata[2].isnumeric():
           tela.pagamento.delete(0,END)
           tela.pagamento.insert(0,memdata1)
           valida=verificadatac(memdata1)
           if valida==False:
             tela.pagamento.delete(0,END) 
             tela.pagamento.focus()   
           return
         else:
           messagebox1("digite números é data",manutencao) 
           tela.pagamento.delete(0,END)
           tela.pagamento.focus()   
           return
                    





def dadosvalor(event):

   if len(tela.valpagar.get())==0:
      return
   manutencao=variaveis.getmanutencao()
   valpag=tela.valpagar.get()
   if "," in valpag:
     if len(valpag[valpag.find(','):])==1:
       return
     if not valpag[valpag.find(',')+1:].isnumeric():
        messagebox1("valor inválido digite novamente",manutencao)
        tela.valpagar.delete(0,END)
        tela.valpagar.focus()
        return
     if len(valpag[valpag.find(',')+1:]) == 2:
          valpag=tela.valpagar.get()
          valpag1=valorout(valpag)
          tela.valpagar.delete(0,END)
          tela.valpagar.insert(0, valpag1)
     elif len(valpag[valpag.find(',')+1:]) > 2 or len(valpag)>12:
          messagebox1("digite virgula tem que ter 2 casas decimais ou tem mais de 12 digitos",manutencao)
          tela.valpagar.delete(0,END)  
          tela.valpagar.focus()
     return
   else:
      if not valpag.isnumeric():
        messagebox1("valor inválido digite novamente",manutencao)
        tela.valpagar.delete(0,END)
        tela.valpagar.focus()
      return     

def recupdata(data):
   if len(data)==0:
      return data
   data=  data[8:]+"/"+data[5:7]+"/"+data[0:4]
   return data
                   
def recuperaval(valpag):
   valpag=str(valpag)
   valpag1=valpag
   if len(valpag[valpag.find('.')+1:]) == 1:
         valpag=valpag+"0"
   valpag = valpag.replace('.',',')      
   if len(valpag) == 4:
       valpag1=valpag[0]+valpag[1]+valpag[2]+valpag[3]
   elif len(valpag)== 5:
       valpag1=valpag[0]+valpag[1]+valpag[2]+valpag[3]+valpag[4]
   elif len(valpag)==6:
       valpag1=valpag[0]+valpag[1]+valpag[2]+valpag[3]+valpag[4]+valpag[5]
   elif len(valpag) == 7:
        valpag1=valpag[0]+"."+valpag[1]+valpag[2]+valpag[3]+valpag[4]+valpag[5]+valpag[6]
   elif len(valpag) == 8:
           valpag1=valpag[0]+valpag[1]+"."+valpag[2]+valpag[3]+valpag[4]+valpag[5]+valpag[6] + valpag[7]          
   elif len(valpag) == 9:
           valpag1=valpag[0]+valpag[1]+valpag[2]+"."+valpag[3]+valpag[4]+valpag[5]+valpag[6] + valpag[7]+valpag[8]
   elif len(valpag) == 10:
           valpag1=valpag[0]+"."+valpag[1]+valpag[2]+valpag[3]+"."+valpag[4]+valpag[5]+valpag[6] + valpag[7]+valpag[8]+valpag[9]
   elif len(valpag) == 11:
           valpag1=valpag[0]+valpag[1]+"."+valpag[2]+valpag[3]+valpag[4]+"."+valpag[5]+valpag[6] + valpag[7]+valpag[8]+valpag[9]+valpag[10]
   elif len(valpag) == 12:
           valpag1=valpag[0]+valpag[1]+valpag[2]+"."+valpag[3]+valpag[4]+valpag[5]+"."+valpag[6] + valpag[7]+valpag[8]+valpag[9]+valpag[10]+valpag[11]
         
   return valpag1

def valorout(valpag):
   
   if len(valpag) == 4:
       valpag1=valpag[0]+valpag[1]+valpag[2]+valpag[3]
   elif len(valpag)== 5:
       valpag1=valpag[0]+valpag[1]+valpag[2]+valpag[3]+valpag[4]
   elif len(valpag)==6:
       valpag1=valpag[0]+valpag[1]+valpag[2]+valpag[3]+valpag[4]+valpag[5]
   elif len(valpag) == 7:
        valpag1=valpag[0]+"."+valpag[1]+valpag[2]+valpag[3]+valpag[4]+valpag[5]+valpag[6]
   elif len(valpag) == 8:
           valpag1=valpag[0]+valpag[1]+"."+valpag[2]+valpag[3]+valpag[4]+valpag[5]+valpag[6] + valpag[7]          
   elif len(valpag) == 9:
           valpag1=valpag[0]+valpag[1]+valpag[2]+"."+valpag[3]+valpag[4]+valpag[5]+valpag[6] + valpag[7]+valpag[8]
   elif len(valpag) == 10:
           valpag1=valpag[0]+"."+valpag[1]+valpag[2]+valpag[3]+"."+valpag[4]+valpag[5]+valpag[6] + valpag[7]+valpag[8]+valpag[9]
   elif len(valpag) == 11:
           valpag1=valpag[0]+valpag[1]+"."+valpag[2]+valpag[3]+valpag[4]+"."+valpag[5]+valpag[6] + valpag[7]+valpag[8]+valpag[9]+valpag[10]
   elif len(valpag) == 12:
           valpag1=valpag[0]+valpag[1]+valpag[2]+"."+valpag[3]+valpag[4]+valpag[5]+"."+valpag[6] + valpag[7]+valpag[8]+valpag[9]+valpag[10]+valpag[11]
         
   return valpag1 


    

def vercampos(event):
   manutencao=variaveis.getmanutencao()
   if len(tela.codigo.get())!=5:
        messagebox1("campo chave incompleto digite",manutencao)
        limpacamposcontasrec()
        tela.codigo.focus()
        return
   if len(tela.documento.get()) ==0:
        messagebox1("campo chave incompleto digite",manutencao)
        limpacamposcontasrec()
        tela.codigo.focus()
        return
   if len(tela.tparcela.get()) < 3:
        messagebox1("campo chave incompleto digite",manutencao)
        limpacamposcontasrec() 
        tela.codigo.focus()
        return
   
   if len(tela.compra.get())>10:
       messagebox1("campo data tamanho 10 digite novamente",manutencao)
       tela.compra.delete(0,END)
       tela.compra.focus()

   if len(tela.inclusao.get())>10:
       messagebox1("campo data tamanho 10 digite novamente",manutencao)
       tela.inclusao.delete(0,END)
       tela.inclusao.focus()

   if len(tela.vencimento.get())>10:
       messagebox1("campo data tamanho 10 digite novamente",manutencao)
       tela.vencimento.delete(0,END)
       tela.vencimento.focus()
   if len(tela.pagamento.get())>10:
       messagebox1("campo data tamanho 10 digite novamente",manutencao)
       tela.pagamento.delete(0,END)
       tela.pagamento.focus()
   
  
def incluircontasrec_click(janela1):
    global tela
    #global manutencao
    global codigomem
    global documentomem
    global tparcelamem
    #global opcao
    opcao=variaveis.setopcao(1) 
    opcao1=variaveis.setopcao1(6) 
    opcao=variaveis.getopcao() 
    opcao1=variaveis.getopcao1() 
    #opcao=1
    #opcao1=2 
    codigomem=""
    documentomem=""
    tparcelamem =""
    #manutencao = Toplevel() # janela de nível superior
    manutencao=variaveis.setmanutencao(Toplevel())
    manutencao=variaveis.getmanutencao()
    tela = montatela(manutencao,janela1,opcao,posx,posy,largura, altura,opcao1)
    botao=Button(manutencao, text='Salvar',command=incluircontasrec)
    botao.grid(row=14, column=0,padx=0,pady=50,sticky=W)
    tab_order2()
    tela.codigo.focus()
    tela.codigo.bind("<KeyRelease>", vercliente)  # rastreia as entradas
    tela.tparcela.bind("<KeyRelease>", verchave)
    tela.compra.bind("<KeyRelease>", dadosdatac) 
    tela.inclusao.bind("<KeyRelease>", dadosdatac) #vai ser incluso data atual
    tela.vencimento.bind("<KeyRelease>", dadosdatav)
    tela.pagamento.bind("<KeyRelease>", dadosdatap)
    tela.valpagar.bind("<KeyRelease>", dadosvalor)
    tela.compra.bind("<FocusIn>",vercampos)
    #tela.inclusao.bind("<FocusIn>",vercampos)
    tela.vencimento.bind("<FocusIn>",vercampos)
    tela.valpagar.bind("<FocusIn>",vercampos)
    tela.descricao.bind("<FocusIn>",vercampos)
    tela.pagamento.bind("<FocusIn>",vercampos)
    tela.inclusao.bind("<FocusOut>",vercampos1)
    keyboard.on_press_key("esc", lambda _: manutencao.destroy()) 
             
    
    
    
           
     
def cosultacontasrec_click(janela1):
     #global opcao
     global tela
     #global manutencao
     global codigomem
     global documentomem
     global tparcelamem 
     opcao=variaveis.setopcao(2) 
     opcao1=variaveis.setopcao1(6) 
     opcao=variaveis.getopcao() 
     opcao1=variaveis.getopcao1() 
     #opcao=2
     #opcao1=2
     codigomem=""
     documentomem=""
     tparcelamem =""
     #manutencao = Toplevel() # janela de nível superior
     manutencao=variaveis.setmanutencao(Toplevel())
     manutencao=variaveis.getmanutencao()
     tela = montatela(manutencao,janela1,opcao,posx,posy,largura, altura,opcao1)
     tela.codigo.focus()
     tela.codigo.bind("<KeyRelease>", vercliente)  # rastreia as entradas
     tela.tparcela.bind("<KeyRelease>", verchave)
     tela.compra.bind("<FocusIn>",vercampos)
     tela.vencimento.bind("<FocusIn>",vercampos)
     tela.valpagar.bind("<FocusIn>",vercampos)
     tela.descricao.bind("<FocusIn>",vercampos)
     tela.pagamento.bind("<FocusIn>",vercampos)
     tela.inclusao.bind("<FocusIn>",vercampos)
     keyboard.on_press_key("esc", lambda _: manutencao.destroy()) 
      
def alteracaocontasrec():
    manutencao=variaveis.getmanutencao()
    if len(tela.codigo.get())!=5:
        messagebox1("codigo tamanho 5",manutencao)
        limpacamposcontasrec()
        tela.codigo.focus()
        return
    if len(tela.documento.get()) ==0:
        messagebox1(" digite documento  ",manutencao)
        limpacamposcontasrec()
        tela.documento.focus()
        return
    if len(tela.tparcela.get()) < 3:
        messagebox1("parcela tamanho 3 digite ",manutencao)
        limpacamposcontasrec() 
        tela.tparcela.focus()
        return
    

    if len(tela.compra.get())!=10:
      messagebox1("Informação: digite a compra  esta vazio ",manutencao)
      tela.compra.focus()
      return
    if len(tela.inclusao.get())!=10:
      messagebox1("Informação: digite a data inclusao  esta vazio ",manutencao)
      tela.inclusao.focus()
      return 

    if len(tela.vencimento.get())!=10: 
        messagebox1("Informação: Data de Vencimento esta vazio",manutencao)
        tela.vencimento.focus()
        return
    if len(tela.pagamento.get())!=0:
        if len(tela.pagamento.get())!=10: 
          messagebox1("Informação: Data de pagamento tamanho 10",manutencao)
          tela.pagamento.focus()
          return        
            
    
    if len(tela.descricao.get()) ==0 or len(tela.descricao.get())> 50:
        messagebox1("Informação: descrição tamanho até 50",manutencao)
        tela.descricao.focus()
        return
    if  len(tela.valpagar.get()) == 0  or len(tela.valpagar.get()) > 12:
         messagebox1("Valor a pagar tem que ser tamanho até 12 ",manutencao)
         tela.valpagar.focus()
         return
             
     
    codigomem=tela.codigo.get()
    documentomem=tela.documento.get()
    tparcelamem = tela.tparcela.get()
    compramem=dataa(tela.compra.get()) 
    vencimentomem=dataa(tela.vencimento.get())
    inclusaomem=dataa(tela.inclusao.get())
    descricaomem=tela.descricao.get()
    if tela.pagamento.get()!="":
          pagamentomem=dataa(tela.pagamento.get()) 
    else:    
          pagamentomem=tela.pagamento.get()

    
    valpagarmem=valores(tela.valpagar.get())
    if len(tela.pagamento.get())!=0:
         if vencimentomem > pagamentomem:
             tela.vencimento.delete(0, END)
             tela.vencimento.insert(0, tela.pagamento.get())
             vencimentomem=pagamentomem
     
    
    res = messagebox.askquestion('Confirma Alteração', 'yes para sim - no para não')
    if res == 'yes':
    
      try:
          banco = sqlite3.connect('contaspagar.db')
          cursor = banco.cursor()
          
      except Error as ex:
       #messagebox1("erro ao conectar com banco de dados linha 1478 "+ str(ex),manutencao)
       detalhes = traceback.format_exc()
       messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", manutencao)
       limpacamposcontasrec()   
       tela.codigo.focus()
       return
          

      try:
          

         #   cursor.execute(f'''UPDATE contasrec SET codigo = '{codigomem}',
         #                                            documento='{documentomem}',
         #                                            tparcela='{tparcelamem}',
         #                                            compra ='{compramem}',
         #                                            vencimento ='{vencimentomem}',
         #                                            descricao ='{descricaomem}',
         #                                            pagamento = '{pagamentomem}',
         #                                            valpagar = '{valpagarmem}'
         #                                            WHERE codigo = '{codigomem}' AND documento= '{documentomem}' AND tparcela='{tparcelamem}' ''')
               

           sql = '''
               UPDATE contasrec 
               SET compra = ?,
                  vencimento = ?,
                  descricao = ?,
                  pagamento = ?,
                  valpagar = ?,
                  inclusao = ?
               WHERE codigo = ? AND documento = ? AND tparcela = ?
            '''

            # Atenção: a tupla precisa conter TODOS os valores na ordem exata dos '?' 
            # (os 8 primeiros para o SET e os 3 últimos para o WHERE)
           dados = (
               compramem, vencimentomem,
               descricaomem, pagamentomem, valpagarmem, inclusaomem,  # Valores do SET
               codigomem, documentomem, tparcelamem       # Valores do WHERE
           )

           cursor.execute(sql, dados)
           afetados = cursor.rowcount  #pode usar no UPDATE e DELETE desssa forma não use select
           # para ver se codigo existe, um acesso a menos no Banco de dados

           if afetados == 0:
               messagebox1("Atenção", "Código não encontrado.", manutencao)
           else:
               messagebox1("registro ALTERADO com sucesso",manutencao)  

           banco.commit()
           cursor.close()     
           #messagebox1("registro Alterado com sucesso",manutencao)
           limpacamposcontasrec()   
           tela.codigo.focus()
      except Error as ex:
            #messagebox1("erro ao regravar tabela contasrec linha 1509"+ str(ex),manutencao)    
            detalhes = traceback.format_exc()
            messagebox1(f"erro ao regravar {ex}\n\n{detalhes}", manutencao)   
            limpacamposcontasrec() 
            return
    else:
           messagebox1("Registro não foi Alterado",manutencao)
           return
    
def alteracaocontasrec_click(janela1):
     #global opcao
     global tela
     #global manutencao
     global codigomem
     global documentomem
     global tparcelamem 
     opcao=variaveis.setopcao(3) 
     opcao1=variaveis.setopcao1(6) 
     opcao=variaveis.getopcao() 
     opcao1=variaveis.getopcao1() 
     #opcao=3
     #opcao1=2
     codigomem=""
     documentomem=""
     tparcelamem =""

     #manutencao = Toplevel() # janela de nível superior
     manutencao=variaveis.setmanutencao(Toplevel())
     manutencao=variaveis.getmanutencao()
     tela = montatela(manutencao,janela1,opcao,posx,posy,largura, altura,opcao1)
     #botao=Button(manutencao, text='Consutar',command=consultacontasrec)
     #botao.grid(row=13, column=0,padx=0,pady=50,sticky=W)
     botao1=Button(manutencao, text='Alterar',command=alteracaocontasrec)
     botao1.grid(row=14, column=1,padx=0,pady=50,sticky=W)
     tab_order2()
     tela.codigo.focus()
     tela.codigo.bind("<KeyRelease>", vercliente)  # rastreia as entradas
     tela.tparcela.bind("<KeyRelease>", verchave)
     tela.compra.bind("<KeyRelease>", dadosdatac)
     tela.vencimento.bind("<KeyRelease>", dadosdatav)
     tela.pagamento.bind("<KeyRelease>", dadosdatap)
     tela.valpagar.bind("<KeyRelease>", dadosvalor)
     tela.compra.bind("<FocusIn>",vercampos)
     tela.vencimento.bind("<FocusIn>",vercampos)
     tela.valpagar.bind("<FocusIn>",vercampos)
     tela.descricao.bind("<FocusIn>",vercampos)
     tela.pagamento.bind("<FocusIn>",vercampos)
     tela.inclusao.bind("<FocusIn>",vercampos)
     tela.inclusao.bind("<FocusOut>",vercampos1)
     keyboard.on_press_key("esc", lambda _: manutencao.destroy())
     
      
 
     
      
     
def exclusaocontasrec():
   codigomem=tela.codigo.get()
   documentomem=tela.documento.get()
   tparcelamem = tela.tparcela.get()
   manutencao=variaveis.getmanutencao()
   if len(tela.codigo.get())!=5:
        messagebox1("codigo tamanho 5",manutencao)
        limpacamposcontasrec()
        tela.codigo.focus()
        return
   if len(tela.documento.get()) ==0:
        messagebox1(" digite documento  ",manutencao)
        limpacamposcontasrec()
        tela.codigo.focus()
        return
   if len(tela.tparcela.get()) < 3:
        messagebox1("parcela tamanho 3 digite ",manutencao)
        limpacamposcontasrec() 
        tela.codigo.focus()
        return
    
   res = messagebox.askquestion('Confirma Exclusão', 'yes para sim - no para não')
   if res == 'yes':
       try:
        banco = sqlite3.connect('contaspagar.db')
        cursor = banco.cursor()
        
        try:
           cursor.execute("DELETE  FROM contasrec WHERE codigo = ?  AND documento= ? AND tparcela= ?", (codigomem, documentomem,tparcelamem))
           afetados = cursor.rowcount  #pode usar no UPDATE e DELETE desssa forma não use select
           # para ver se codigo existe, um acesso a menos no Banco de dados

           if afetados == 0:
               messagebox1("Atenção", "Código não encontrado.", manutencao)
           else:
               messagebox1("registro ALTERADO com sucesso",manutencao)  
           banco.commit()
           cursor.close()     
           messagebox1("Registro Excluido com sucesso",manutencao)
           limpacamposcontasrec()   
           tela.codigo.focus()
        except Error as ex:
            detalhes = traceback.format_exc()
            messagebox1(f"erro ao excluir tabela contasrec {ex}\n\n{detalhes}", manutencao)
            #messagebox1("erro ao Excluir tabela contasrec linha 1569"+ str(ex),manutencao)       
            limpacamposcontasrec() 
       except Error as ex:
           #messagebox1("erro ao conectar com banco de dados linha 1572 "+ str(ex),manutencao)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", manutencao)
           limpacamposcontasrec()   
           tela.codigo.focus()
           return
   else:
           messagebox1("Registro não foi Excluido",manutencao)      
   return 
def excluircontasrec_click(janela1): 
     #global opcao
     global codigomem
     global documentomem
     global tparcelamem
     global tela
     #global manutencao
     opcao=variaveis.setopcao(4) 
     opcao1=variaveis.setopcao1(6) 
     opcao=variaveis.getopcao() 
     opcao1=variaveis.getopcao1() 
     #opcao=4
     #opcao1=2
     codigomem=""
     documentomem=""
     tparcelamem =""
     #manutencao = Toplevel() # janela de nível superior
     manutencao=variaveis.setmanutencao(Toplevel())
     manutencao=variaveis.getmanutencao() 
     tela = montatela(manutencao,janela1,opcao,posx,posy,largura, altura,opcao1)
     botao1=Button(manutencao, text='Excluir',command=exclusaocontasrec)
     botao1.grid(row=14, column=0,padx=0,pady=50,sticky=W)
     tela.codigo.bind("<KeyRelease>", vercliente)  # rastreia as entradas
     tela.tparcela.bind("<KeyRelease>", verchave)
     tela.compra.bind("<FocusIn>",vercampos)
     tela.vencimento.bind("<FocusIn>",vercampos)
     tela.valpagar.bind("<FocusIn>",vercampos)
     tela.descricao.bind("<FocusIn>",vercampos)
     tela.pagamento.bind("<FocusIn>",vercampos)
     keyboard.on_press_key("esc", lambda _: manutencao.destroy())
# consultas

def consultacompraopcao(event):
   tv.delete(*tv.get_children())
   data = date.today()
   ano = data.year
   mes = data.month
   dia = data.day
   
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get()) 
   escolhido=variaveis1.getescolhido() 
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        if escolhido == "A":
          cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo   ORDER BY a.compra ASC''')
   
        else:
          cursor.execute('''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  ORDER BY a.compra DESC''')
        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta",janela4)
            cursor.close()
        else:
            for (c,n,co,ve,de,pg,vp,doc,par,inc) in sqlres:
               co=recupdata(co)
               ve=recupdata(ve)
               pg=recupdata(pg)
               vp=recuperaval(vp)
               inc=recupdata(inc)
               tv.insert("","end",value=(c,n,co,ve,de,pg,vp,doc,par,inc)) 
               
      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 1505 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 1632 "+str(ex),janela4)
        cursor.close() 


def consulta_compra(janela3):
   global janela4 
   global tv 
   #global escolhido
   global escolha
   
   janela4 = Toplevel()
   janela4.title("Consultas por Compras ESC para SAIR -  F3 - PARA COSULTAR")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,1330, 650, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   
   #a linha abaixo substituida por tv = AcceleratedTreeview(janela4, ....e o restante na classe definida
   #tv=ttk.Treeview(janela4,columns=('codigo', 'nome', 'compra', 'vencimento','descricao', 'pagamento', 'valpagar', 'documento','tparcela', 'inclusao' ), show= 'headings')
   
   # 2. Agora sim, aqui você usa exatamente o tv = ttk.Treeview (mas herdando da classe acima)
   # Instancia a tabela usando a nova classe personalizada 'AcceleratedTreeview', 
   # passando a janela, as colunas e os parâmetros visuais normais.
   tv = AcceleratedTreeview(janela4, columns=('codigo', 'nome', 'compra', 'vencimento','descricao', 'pagamento', 'valpagar', 'documento','tparcela','inclusao' ), show= 'headings')
   #tv = AcceleratedTreeview(janela, columns=('campoa','campob', etc ), show= 'headings')   
   
   tv.column('codigo', minwidth=5, width=50)
   tv.column('nome', minwidth=0, width=250)
   tv.column('compra', minwidth=0, width=250)
   tv.column('vencimento', minwidth=9, width=100)
   tv.column('descricao', minwidth=1, width=250)
   tv.column('pagamento', minwidth=0, width=100)
   tv.column('valpagar', minwidth=0, width=100)
   tv.column('documento', minwidth=0, width=200)
   tv.column('tparcela', minwidth=0, width=200)
   tv.column('inclusao', minwidth=0, width=100)

   tv.heading('codigo', text='CÓDIGO' )
   tv.heading('nome', text='NOME')
   tv.heading('compra', text='COMPRA')
   tv.heading('vencimento', text='VENCIMENTO')
   tv.heading('descricao', text='DESCRIÇÃO')
   tv.heading('pagamento', text='PAGAMENTO')
   tv.heading('valpagar', text='VALOR A PAGAR')
   tv.heading('documento', text='DOCUMENTO')
   tv.heading('tparcela', text='PARCELADO')
   tv.heading('inclusao', text='INCLUSÂO')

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
   escolhido=variaveis1.setescolhido(escolha.get())
   janela4.bind("<F3>", consultacompraopcao)
        
def consultapagopcao2(event):
   tv.delete(*tv.get_children())
   data = date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
   
   #escolhido=escolha.get()  
   escolhido=variaveis1.setescolhido(escolha.get())
   escolhido=variaveis1.getescolhido() 
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        if escolhido == "A":
          cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar, a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo   ORDER BY a.pagamento ASC''')
   
        else:
          cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar, a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo   ORDER BY a.pagamento DESC''')
        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta",janela4)
            cursor.close()
            
        else:
            for (c,n,co,ve,de,pg,vp,doc,par,inc) in sqlres:
               co=recupdata(co)
               ve=recupdata(ve)
               pg=recupdata(pg)
               vp=recuperaval(vp)
               inc=recupdata(inc)
               tv.insert("","end",value=(c,n,co,ve,de,pg,vp,doc,par,inc)) 
               
      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 1613 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao conectar ler registro {ex}\n\n{detalhes}", janela4)
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 1740 "+str(ex),janela4)
        cursor.close() 

def consulta_pagamento(janela3):
   global janela4 
   global tv 
   #global escolhido
   global escolha
   
   
   janela4 = Toplevel()
   janela4.title("Consultas por Pagamento ESC para SAIR -  F3 - PARA COSULTAR")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,1330, 650, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   #tv=ttk.Treeview(janela4,columns=('codigo', 'nome', 'compra', 'vencimento','descricao', 'pagamento', 'valpagar', 'documento','tparcela','inclusao' ), show= 'headings')

   # 2. Agora sim, aqui você usa exatamente o tv = ttk.Treeview (mas herdando da classe acima)
   # Instancia a tabela usando a nova classe personalizada 'AcceleratedTreeview', 
   # passando a janela, as colunas e os parâmetros visuais normais.
   tv = AcceleratedTreeview(janela4, columns=('codigo', 'nome', 'compra', 'vencimento','descricao', 'pagamento', 'valpagar', 'documento','tparcela','inclusao' ), show= 'headings') 
  
   tv.column('codigo', minwidth=5, width=50)
   tv.column('nome', minwidth=0, width=250)
   tv.column('compra', minwidth=0, width=250)
   tv.column('vencimento', minwidth=9, width=100)
   tv.column('descricao', minwidth=1, width=250)
   tv.column('pagamento', minwidth=0, width=100)
   tv.column('valpagar', minwidth=0, width=100)
   tv.column('documento', minwidth=0, width=200)
   tv.column('tparcela', minwidth=0, width=200)
   tv.column('inclusao', minwidth=0, width=100)
      
   tv.heading('codigo', text='CÓDIGO' )
   tv.heading('nome', text='NOME')
   tv.heading('compra', text='COMPRA')
   tv.heading('vencimento', text='VENCIMENTO')
   tv.heading('descricao', text='DESCRIÇÃO')
   tv.heading('pagamento', text='PAGAMENTO')
   tv.heading('valpagar', text='VALOR A PAGAR')
   tv.heading('documento', text='DOCUMENTO')
   tv.heading('tparcela', text='PARCELADO')
   tv.heading('inclusao', text='INCLUSÃO')
   
 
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
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: consultacodigoopcao())
   janela4.bind("<F3>", consultapagopcao2)


def consultavencopcao2(event):
   tv.delete(*tv.get_children())
   data = date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
   memini=dataini.get()
   memfim=datafim.get()
   if dataini.get() !="":
       if datafim.get()=="":
         messagebox1("Data final precisa ser digitada",janela4)
         dataini.delete(0,END)
         return
   if datafim.get() !="":
       if dataini.get()=="":
         messagebox1("Data inicial precisa ser digitada",janela4)
         datafim.delete(0,END)
         return

      
   memini = memini[6:]+"-"+memini[3:5]+"-"+memini[0:2]
   memfim= memfim[6:]+"-"+memfim[3:5]+"-"+memfim[0:2]
   #   data5=  datetime.strptime(data1,"%d/%m/%Y").date()
   #memini=datetime.strptime(memini,"%Y-%m-%d").date()
   #memfim=datetime.strptime(memfim,"%Y-%m-%d").date()
   #escolhido=escolha.get()  
   escolhido=variaveis1.setescolhido(escolha.get())
   escolhido=variaveis1.getescolhido() 
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        if escolhido == "A" and dataini.get()=="":
          cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar, a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo   ORDER BY a.vencimento ASC''')
   
        elif escolhido=="D" and dataini.get()=="":
          cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar, a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  ORDER BY a.vencimento DESC''')
        elif escolhido == "A" and dataini.get()!="":
           cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND strftime("%Y-%m-%d",a.vencimento) >= '{memini}' AND strftime("%Y-%m-%d",a.vencimento) <='{memfim}' ORDER BY a.vencimento ASC''')  
        
        else:
           cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar, a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND strftime("%Y-%m-%d",a.vencimento) >= '{memini}' AND strftime("%Y-%m-%d",a.vencimento) <='{memfim}' ORDER BY a.vencimento DESC''')  
             
        
        sqlres=cursor.fetchall()
     
    
                         
      
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta",janela4)
            cursor.close()
            
        else:
            for (c,n,co,ve,de,pg,vp,doc,par,inc) in sqlres:
               co=recupdata(co)
               ve=recupdata(ve)
               pg=recupdata(pg)
               vp=recuperaval(vp)
               inc=recupdata(inc)
               tv.insert("","end",value=(c,n,co,ve,de,pg,vp,doc,par,inc)) 
               
      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 1723 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 1850 "+str(ex),janela4)
        cursor.close() 


def dadosdataini(event):
 indice=len(dataini.get())
 if indice==0:
   return
 indice=indice-1

 
 memdata=dataini.get()
 
 if str(indice) in ("0","1","3","4","6","7","8","9"):
    if memdata[indice].isnumeric():
       if indice ==1 or indice ==4:
          memdata=memdata+"/"
          dataini.delete(0,END)
          dataini.insert(0,memdata)
          return
       elif indice == 9:
           valida=verificadatac(memdata)
           if valida==False:
             dataini.delete(0,END) 
             dataini.focus()
             return
           else:
             return 
       else:         
           return
    else:
      messagebox1("data tem que ser numerica nessa posição",janela4) 
      dataini.delete(0,END)
      dataini.focus()
      return
 
 elif indice==2 or indice==5:
     if memdata[indice] not in ("/"):
         messagebox1("digite barra automatica nesta posição é data",janela4)
         dataini.delete(0,END)
         dataini.focus()
         return   
     else:
        return 
   
 if len(dataini.get())==0:
      dataini.focus()
      return 
 if len(tela.dataini.get()) ==1:
    digitado=dataini.get()
    if digitado in ("0","1","2","3","4","5","6","7","8","9"):
       return
    else: 
       messagebox1("digite números é data",janela4)
       dataini.delete(0,END)
       dataini.focus()   
       return
 if len(dataini.get()) ==2:
      memdata=dataini.get()
      if memdata.isnumeric():
         memdata=memdata+"/"
         dataini.delete(0,END)
         dataini.insert(0,memdata)
      else:
         messagebox1("digite números é data",janela4)
         dataini.delete(0,END)
         dataini.focus()
         return   
 elif len(dataini.get())==5:
         memdata1=dataini.get()
         memdata=dataini.get().split('/')
         memdata=memdata[1]
         if memdata[1].isnumeric():
           memdata1=memdata1+"/"
           dataini.delete(0,END)
           dataini.insert(0,memdata1)
           return
         else:
           messagebox1("digite números é data",janela4)
           dataini.delete(0,END)
           dataini.focus()   
           return
 elif len(dataini.get())==10:
         memdata=dataini.get()
         memdata1=memdata
         memdata=dataini.get().split('/')
         memdata=memdata[2]
         if memdata[2].isnumeric():
           dataini.delete(0,END)
           dataini.insert(0,memdata1)
           valida=verificadatac(memdata1)
           if valida==False:
             dataini.delete(0,END) 
             dataini.focus()   
           return
         else:
           messagebox1("digite números é data",janela4) 
           dataini.delete(0,END)
           dataini.focus()   
           return

def dadosdatafim(event):
 indice=len(datafim.get())
 if indice==0:
   return
 indice=indice-1

 
 memdata=datafim.get()
 
 if str(indice) in ("0","1","3","4","6","7","8","9"):
    if memdata[indice].isnumeric():
       if indice ==1 or indice ==4:
          memdata=memdata+"/"
          datafim.delete(0,END)
          datafim.insert(0,memdata)
          return
       elif indice == 9:
           valida=verificadatac(memdata)
           if valida==False:
             datafim.delete(0,END) 
             datafim.focus()
             return
           else:
             return 
       else:         
           return
    else:
      messagebox1("data tem que ser numerica nessa posição",janela4) 
      datafim.delete(0,END)
      datafim.focus()
      return
 
 elif indice==2 or indice==5:
     if memdata[indice] not in ("/"):
         messagebox1("digite barra automatica nesta posição é data",janela4)
         datafim.delete(0,END)
         datafim.focus()
         return   
     else:
        return 
 if len(datafim.get())==0:
      datafim.focus()
      return 
 if len(datafim.get()) ==1:
    digitado=dataini.get()
    if digitado in ("0","1","2","3","4","5","6","7","8","9"):
       return
    else: 
       messagebox1("digite números é data",janela4)
       datafim.delete(0,END)
       datafim.focus()   
       return
 if len(datafim.get()) ==2:
      memdata=datafim.get()
      if memdata.isnumeric():
         memdata=memdata+"/"
         datafim.delete(0,END)
         datafim.insert(0,memdata)
      else:
         messagebox1("digite números é data",janela4)
         datafim.delete(0,END)
         datafim.focus()
         return   
 elif len(datafim.get())==5:
         memdata1=datafim.get()
         memdata=datafim.get().split('/')
         memdata=memdata[1]
         if memdata[1].isnumeric():
           memdata1=memdata1+"/"
           datafim.delete(0,END)
           datafim.insert(0,memdata1)
           return
         else:
           messagebox1("digite números é data",janela4)
           datafim.delete(0,END)
           datafim.focus()   
           return
 elif len(datafim.get())==10:
         memdata=datafim.get()
         memdata1=memdata
         memdata=datafim.get().split('/')
         memdata=memdata[2]
         if memdata[2].isnumeric():
           datafim.delete(0,END)
           datafim.insert(0,memdata1)
           valida=verificadatac(memdata1)
           if valida==False:
             datafim.delete(0,END) 
             datafim.focus()   
           return
         else:
           messagebox1("digite números é data",janela4) 
           datafim.delete(0,END)
           datafim.focus()   
           return



def vercampos1(event):
  manutencao=variaveis.getmanutencao()
  if tela.inclusao.get()=='':
       tela.inclusao.insert(0, converter_para_tela(date.today().isoformat()))
  if len(dataini.get())>10:
       messagebox1("campo data tamanho 10 digite novamente",manutencao)
       dataini.delete(0,END)
       dataini.focus()
  if len(datafim.get())>10:
       messagebox1("campo data tamanho 10 digite novamente",manutencao)
       datafim.delete(0,END)
       datafim.focus()
  if tela.inclusao.get()>10: 
      messagebox1("campo data tamanho 10 digite novamente",manutencao)
      tela.inclusao.delete(0,END)
      tela.inclusao.focus()


def consulta_vencimento(janela3):
   global janela4 
   global tv 
   #global escolhido
   global escolha
   global dataini 
   global datafim
   janela4 = Toplevel()
   janela4.title("Consultas por Vencimento ESC para SAIR -  F3 - PARA COSULTAR")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,1330, 650, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   #tv=ttk.Treeview(janela4,columns=('codigo', 'nome', 'compra', 'vencimento','descricao', 'pagamento', 'valpagar', 'documento','tparcela', 'inclusao'), show= 'headings')
   
   
   # 2. Agora sim, aqui você usa exatamente o tv = ttk.Treeview (mas herdando da classe acima)
   # Instancia a tabela usando a nova classe personalizada 'AcceleratedTreeview', 
   # passando a janela, as colunas e os parâmetros visuais normais.
   tv = AcceleratedTreeview(janela4, columns=('codigo', 'nome', 'compra', 'vencimento','descricao', 'pagamento', 'valpagar', 'documento','tparcela','inclusao' ), show= 'headings')
   
   tv.column('codigo', minwidth=5, width=50)
   tv.column('nome', minwidth=0, width=250)
   tv.column('compra', minwidth=0, width=250)
   tv.column('vencimento', minwidth=9, width=100)
   tv.column('descricao', minwidth=1, width=250)
   tv.column('pagamento', minwidth=0, width=100)
   tv.column('valpagar', minwidth=0, width=100)
   tv.column('documento', minwidth=0, width=200)
   tv.column('tparcela', minwidth=0, width=200)
   tv.column('inclusao', minwidth=0, width=100)

   tv.heading('codigo', text='CÓDIGO' )
   tv.heading('nome', text='NOME')
   tv.heading('compra', text='COMPRA')
   tv.heading('vencimento', text='VENCIMENTO')
   tv.heading('descricao', text='DESCRIÇÃO')
   tv.heading('pagamento', text='PAGAMENTO')
   tv.heading('valpagar', text='VALOR A PAGAR')
   tv.heading('documento', text='DOCUMENTO')
   tv.heading('tparcela', text='PARCELADO')
   tv.heading('inclusao', text='INCLUSÃO')
   

   Label(janela4, text="Data Inicial:", font=('Arial', 9)).place(relx=0.005,rely=0.05)   
   dataini = Entry(janela4,width=15)
   dataini.place(relx=0.06,rely=0.05)
   Label(janela4, text="Data Final:", font=('Arial', 9)).place(relx=0.17,rely=0.05)   
   datafim = Entry(janela4,width=15)
   datafim.place(relx=0.22,rely=0.05)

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
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: consultacodigoopcao())
   dataini.bind("<KeyRelease>", dadosdataini)
   datafim.bind("<KeyRelease>", dadosdatafim)
   dataini.bind("<FocusIn>",vercampos1)
   datafim.bind("<FocusIn>",vercampos1)
   janela4.bind("<F3>", consultavencopcao2)     

def consultacodigoopcao2(event):
   tv.delete(*tv.get_children())
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())
   escolhido=variaveis1.getescolhido()   
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        if escolhido == "A":
          cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  ORDER BY a.codigo ASC''')
   
        else:
          cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  ORDER BY a.codigo DESC''')
        sqlres=cursor.fetchall()
     
    
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta",janela4)
            cursor.close()
            
        else:
            for (c,n,co,ve,de,pg,vp,doc,par,inc) in sqlres:
               co=recupdata(co)
               ve=recupdata(ve)
               pg=recupdata(pg)
               vp=recuperaval(vp)
               inc=recupdata(inc) 
               tv.insert("","end",value=(c,n,co,ve,de,pg,vp,doc,par,inc)) 
               
      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 1947 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 1951 "+str(ex),janela4)
        cursor.close() 
        

def consulta_codigo2(janela3):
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
   centro=centralizacao(janela4,1330, 650, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   #tv=ttk.Treeview(janela4,columns=('codigo', 'nome', 'compra', 'vencimento','descricao', 'pagamento', 'valpagar', 'documento','tparcela','inclusao' ), show= 'headings')
   #substituida pela classe abaixo
   # 2. Agora sim, aqui você usa exatamente o tv = ttk.Treeview (mas herdando da classe acima)
   # Instancia a tabela usando a nova classe personalizada 'AcceleratedTreeview', 
   # passando a janela, as colunas e os parâmetros visuais normais.
   
   tv = AcceleratedTreeview(janela4, columns=('codigo', 'nome', 'compra', 'vencimento','descricao', 'pagamento', 'valpagar', 'documento','tparcela','inclusao' ), show= 'headings') 
   
   tv.column('codigo', minwidth=5, width=50)
   tv.column('nome', minwidth=0, width=250)
   tv.column('compra', minwidth=0, width=250)
   tv.column('vencimento', minwidth=9, width=100)
   tv.column('descricao', minwidth=1, width=250)
   tv.column('pagamento', minwidth=0, width=100)
   tv.column('valpagar', minwidth=0, width=100)
   tv.column('documento', minwidth=0, width=200)
   tv.column('tparcela', minwidth=0, width=200)
   tv.column('inclusao', minwidth=0, width=100)
      
   tv.heading('codigo', text='CÓDIGO' )
   tv.heading('nome', text='NOME')
   tv.heading('compra', text='COMPRA')
   tv.heading('vencimento', text='VENCIMENTO')
   tv.heading('descricao', text='DESCRIÇÃO')
   tv.heading('pagamento', text='PAGAMENTO')
   tv.heading('valpagar', text='VALOR A PAGAR')
   tv.heading('documento', text='DOCUMENTO')
   tv.heading('tparcela', text='PARCELADO')
   tv.heading('inclusao', text='INCLUSAO')
  
 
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
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: consultacodigoopcao())
   janela4.bind("<F3>", consultacodigoopcao2)
   

                     
                        
   
def consutaporcao2(event):
    tv.delete(*tv.get_children())
    
    try: 
        banco = sqlite3.connect('contaspagar.db')
        cursor = banco.cursor()
        try:
            nomemem1= nomemem.get()
            nomemem1="%"+nomemem1+"%"
            cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND b.nome LIKE '{nomemem1}' ORDER BY b.nome ASC''')
      
         
       
                       
            sqlres=cursor.fetchall()
               
          
               
            if len(sqlres) == 0:
                    messagebox1("Não tem dados a mostrar na consulta",janela4)
                    cursor.close()
                    return
            else:
                    for (c,n,co,ve,de,pg,vp,doc,par,inc) in sqlres:
                      co=recupdata(co)
                      ve=recupdata(ve)
                      pg=recupdata(pg)
                      vp=recuperaval(vp)
                      inc=recupdata(inc)
                      tv.insert("","end",value=(c,n,co,ve,de,pg,vp,doc,par,inc)) 
 
                    
                    cursor.close()
                    return
        except Error as ex: 
               #messagebox1("Erro ao tentar ler o registro linha 2075 "+str(ex),janela4)
               detalhes = traceback.format_exc()
               messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
               cursor.close()
               return
               
    except Error as ex:
          detalhes = traceback.format_exc()
          messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)
          #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 2080 "+str(ex),janela4)
          cursor.close()
          return 
    
def consulta_porcao2(janela3):
   global janela4 
   global tv 
   global nomemem
   janela4 = Toplevel()
   janela4.title("Consultas por Codigo ESC para SAIR -  F3 - PARA COSULTAR")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,1330, 650, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   #tv=ttk.Treeview(janela4,columns=('codigo', 'nome', 'compra', 'vencimento','descricao', 'pagamento','valpagar', 'documento','tparcela', 'inclusao'), show= 'headings')
    

   # 2. Agora sim, aqui você usa exatamente o tv = ttk.Treeview (mas herdando da classe acima)
   # Instancia a tabela usando a nova classe personalizada 'AcceleratedTreeview', 
   # passando a janela, as colunas e os parâmetros visuais normais.
   tv = AcceleratedTreeview(janela4, columns=('codigo', 'nome', 'compra', 'vencimento','descricao', 'pagamento', 'valpagar', 'documento','tparcela','inclusao' ), show= 'headings')

   tv.column('codigo', minwidth=5, width=50)
   tv.column('nome', minwidth=0, width=250)
   tv.column('compra', minwidth=0, width=250)
   tv.column('vencimento', minwidth=9, width=100)
   tv.column('descricao', minwidth=1, width=250)
   tv.column('pagamento', minwidth=0, width=100)
   tv.column('valpagar', minwidth=0, width=100)
   tv.column('documento', minwidth=0, width=200)
   tv.column('tparcela', minwidth=0, width=200)
   tv.column('inclusao', minwidth=0, width=100) 

   tv.heading('codigo', text='CÓDIGO' )
   tv.heading('nome', text='NOME')
   tv.heading('compra', text='COMPRA')
   tv.heading('vencimento', text='VENCIMENTO')
   tv.heading('descricao', text='DESCRIÇÃO')
   tv.heading('pagamento', text='PAGAMENTO')
   tv.heading('valpagar', text='VALOR A PAGAR')
   tv.heading('documento', text='DOCUMENTO')
   tv.heading('tparcela', text='PARCELADO')
   tv.heading('inclusao', text='INCLUSAO')
   
   verscrlbar = ttk.Scrollbar(janela4,orient ="vertical",command = tv.yview)
   verscrlbar1 = ttk.Scrollbar(janela4,orient ="horizontal",command = tv.xview)

   tv.configure(yscroll=verscrlbar)
  # tv.configure(xscroll=verscrlbar1.set)
   tv.configure(xscroll=verscrlbar1)
   tv.place(relx=0.01,rely=0.1,relwidth=0.97,relheight=0.75)
   verscrlbar.place(relx=0.96,rely=0.1,relwidth=0.04,relheight=0.75)
   verscrlbar1.place(relx=0.01,rely=0.85,relwidth=0.95,relheight=0.05)
   Label(janela4, text="Entre com parte do nome :", font=('Arial', 15)).grid(row=1, column=3,sticky=W)   
   nomemem = Entry(janela4,width=50)
   nomemem.grid(row=1, column=4,sticky=W)
   nomemem.focus()
   # keyboard.on_press_key("f3", lambda _: consultacodigoopcao())
   janela4.bind("<F3>", consutaporcao2)

def consultacaixaprevisto(event):
   tv.delete(*tv.get_children())
   data = date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
   total=""
   total1=0
   i=0
   i1=0
   if dataini.get() !="":
       if datafim.get()=="":
         messagebox1("Data final precisa ser digitada",janela4)
         dataini.delete(0,END)
         return
   if datafim.get() !="":
       if dataini.get()=="":
         messagebox1("Data inicial precisa ser digitada",janela4)
         datafim.delete(0,END)
         return

   memini=dataini.get()
   memfim=datafim.get()
      
   memini = memini[6:]+"-"+memini[3:5]+"-"+memini[0:2]
   memfim= memfim[6:]+"-"+memfim[3:5]+"-"+memfim[0:2]
      
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())   
   escolhido=variaveis1.getescolhido()
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
                 
        if escolhido == "A":
           cursor.execute(f'''SELECT a.codigo,c.nome,a.pagamento,a.valpagar,a.documento,a.tparcela,a.vencimento FROM  contasrec a, cliente c   WHERE a.codigo = c.codigo AND  strftime("%Y-%m-%d",a.vencimento) >= '{memini}' AND strftime("%Y-%m-%d",a.vencimento) <='{memfim}' ORDER BY a.vencimento ASC''')  
           sqlres=cursor.fetchall()
           cursor.execute(f'''SELECT b.codigo,d.nome,b.pagamento,b.valpagar,b.documento,b.tparcela,b.vencimento FROM  contas b, fornecedor d  WHERE b.codigo = d.codigo AND strftime("%Y-%m-%d",b.vencimento) >= '{memini}' AND strftime("%Y-%m-%d",b.vencimento) <='{memfim}' ORDER BY b.vencimento ASC''')  
           sqlres1=cursor.fetchall()
           i1=len(sqlres1)-1
        else:
           cursor.execute(f'''SELECT a.codigo,c.nome,a.pagamento,a.valpagar,a.documento,a.tparcela,a.vencimento FROM  contasrec a, cliente c   WHERE a.codigo = c.codigo AND  strftime("%Y-%m-%d",a.vencimento) >= '{memini}' AND strftime("%Y-%m-%d",a.vencimento) <='{memfim}' ORDER BY a.vencimento DESC''')  
           sqlres=cursor.fetchall()
           cursor.execute(f'''SELECT b.codigo,d.nome,b.pagamento,b.valpagar,b.documento,b.tparcela,b.vencimento FROM  contas b, fornecedor d  WHERE b.codigo = d.codigo AND strftime("%Y-%m-%d",b.vencimento) >= '{memini}' AND strftime("%Y-%m-%d",b.vencimento) <='{memfim}' ORDER BY b.vencimento DESC''')  

           sqlres1=cursor.fetchall()  
           i1=len(sqlres1)-1 
        
         
        if len(sqlres) == 0 or len(sqlres1) == 0:
            messagebox1("Não tem dados a mostrar na consulta",janela4)
            cursor.close()
            
        else:
            for (c,nomec,dpgc,vpc,cdoc,cpar,vencli) in sqlres:
               co = "-----"    
               nomef = "--------------------------------------------------"
               dpgc= recupdata(dpgc)
               if dpgc=='':
                 dpgc= "Não Pago"
               vencli= recupdata(vencli)
               dpgf="----------"
               venfor="----------" 
               vpc1=vpc
               vpc=recuperaval(vpc)
               vpco="------------"      
               codoc="--------------------"
               copar="---"
               total1=total1+vpc1 
               total=total1
               total=recuperaval(total)
               tv.insert("","end",value=(c,nomec,co,nomef,vencli,venfor,dpgc,dpgf,vpc,vpco,total,cdoc,cpar,codoc,copar))  
              # for (co,nomef,dpgf,vpco,codoc,copar) in sqlres1: 
               if i <= i1:
                c='-----'
                nomec = "--------------------------------------------------"
                vpc="------------"
                dpgc="----------"
                vencli="----------"
                cdoc="--------------------"
                cpar="---"
                co= sqlres1[i][0]
                nomef=sqlres1[i][1]
                dpgf= recupdata(sqlres1[i][2])
                if dpgf=='':
                  dpgf= "Não Pago"
                vpco1=sqlres1[i][3] 
                vpco=recuperaval(sqlres1[i][3])
                total1=total1-vpco1
                total=total1
                total=recuperaval(total)
                codoc=sqlres1[i][4]
                copar=sqlres1[i][5]
                venfor=recupdata(sqlres1[i][6])
                i=i+1
                tv.insert("","end",value=(c,nomec,co,nomef,vencli,venfor,dpgc,dpgf,vpc,vpco,total,cdoc,cpar,codoc,copar)) 
            while i <= i1:
                c='-----'
                nomec = "--------------------------------------------------"
                vpc="------------"
                dpgc="----------"
                cdoc="--------------------"
                cpar="---"
                vencli="----------"
                co= sqlres1[i][0]
                nomef=sqlres1[i][1]
                dpgf= recupdata(sqlres1[i][2])
                if dpgf=='':
                  dpgf= "Não Pago"
                vpco1=sqlres1[i][3] 
                vpco=recuperaval(sqlres1[i][3])
                total1=total1-vpco1
                total=total1
                total=recuperaval(total)
                codoc=sqlres1[i][4]
                copar=sqlres1[i][5]
                venfor= recupdata(sqlres1[i][6])
                i=i+1
                tv.insert("","end",value=(c,nomec,co,nomef,vencli,venfor,dpgc,dpgf,vpc,vpco,total,cdoc,cpar,codoc,copar)) 
            return
      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 2199 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4)
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4)    
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 2203 "+str(ex),janela4)
        cursor.close() 


def consultacaixaopcao2(event):
   tv.delete(*tv.get_children())
   data = date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
   total=""
   total1=0
   i=0
   i1=0
   if dataini.get() !="":
       if datafim.get()=="":
         messagebox1("Data final precisa ser digitada",janela4)
         dataini.delete(0,END)
         return
   if datafim.get() !="":
       if dataini.get()=="":
         messagebox1("Data inicial precisa ser digitada",janela4)
         datafim.delete(0,END)
         return

   memini=dataini.get()
   memfim=datafim.get()
      
   memini = memini[6:]+"-"+memini[3:5]+"-"+memini[0:2]
   memfim= memfim[6:]+"-"+memfim[3:5]+"-"+memfim[0:2]
      
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())   
   escolhido=variaveis1.getescolhido()
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
                 
        if escolhido == "A":
           cursor.execute(f'''SELECT a.codigo,c.nome,a.pagamento,a.valpagar,a.documento,a.tparcela,a.vencimento FROM  contasrec a, cliente c   WHERE a.codigo = c.codigo AND  strftime("%Y-%m-%d",a.pagamento) >= '{memini}' AND strftime("%Y-%m-%d",a.pagamento) <='{memfim}' ORDER BY a.pagamento ASC''')  
           sqlres=cursor.fetchall()
           cursor.execute(f'''SELECT b.codigo,d.nome,b.pagamento,b.valpagar,b.documento,b.tparcela,b.vencimento FROM  contas b, fornecedor d  WHERE b.codigo = d.codigo AND strftime("%Y-%m-%d",b.pagamento) >= '{memini}' AND strftime("%Y-%m-%d",b.pagamento) <='{memfim}' ORDER BY b.pagamento ASC''')  
           sqlres1=cursor.fetchall()
           i1=len(sqlres1)-1
        else:
           cursor.execute(f'''SELECT a.codigo,c.nome,a.pagamento,a.valpagar,a.documento,a.tparcela,a.vencimento FROM  contasrec a, cliente c   WHERE a.codigo = c.codigo AND  strftime("%Y-%m-%d",a.pagamento) >= '{memini}' AND strftime("%Y-%m-%d",a.pagamento) <='{memfim}' ORDER BY a.pagamento DESC''')  
           sqlres=cursor.fetchall()
           cursor.execute(f'''SELECT b.codigo,d.nome,b.pagamento,b.valpagar,b.documento,b.tparcela,b.vencimento FROM  contas b, fornecedor d  WHERE b.codigo = d.codigo AND strftime("%Y-%m-%d",b.pagamento) >= '{memini}' AND strftime("%Y-%m-%d",b.pagamento) <='{memfim}' ORDER BY b.pagamento DESC''')  

           sqlres1=cursor.fetchall()  
           i1=len(sqlres1)-1 
        
         
        if len(sqlres) == 0 or len(sqlres1) == 0:
            messagebox1("Não tem dados a mostrar na consulta",janela4)
            cursor.close()
            
        else:
            for (c,nomec,dpgc,vpc,cdoc,cpar,vencli) in sqlres:
               co = "-----"    
               nomef = "--------------------------------------------------"
               dpgc= recupdata(dpgc)
               vencli= recupdata(vencli)
               dpgf="----------"
               venfor="----------" 
               vpc1=vpc
               vpc=recuperaval(vpc)
               vpco="------------"      
               codoc="--------------------"
               copar="---"
               total1=total1+vpc1 
               total=total1
               total=recuperaval(total)
               tv.insert("","end",value=(c,nomec,co,nomef,vencli,venfor,dpgc,dpgf,vpc,vpco,total,cdoc,cpar,codoc,copar))  
              # for (co,nomef,dpgf,vpco,codoc,copar) in sqlres1: 
               if i <= i1:
                c='-----'
                nomec = "--------------------------------------------------"
                vpc="------------"
                dpgc="----------"
                vencli="----------"
                cdoc="--------------------"
                cpar="---"
                co= sqlres1[i][0]
                nomef=sqlres1[i][1]
                dpgf= recupdata(sqlres1[i][2])
                vpco1=sqlres1[i][3] 
                vpco=recuperaval(sqlres1[i][3])
                total1=total1-vpco1
                total=total1
                total=recuperaval(total)
                codoc=sqlres1[i][4]
                copar=sqlres1[i][5]
                venfor=recupdata(sqlres1[i][6])
                i=i+1
                tv.insert("","end",value=(c,nomec,co,nomef,vencli,venfor,dpgc,dpgf,vpc,vpco,total,cdoc,cpar,codoc,copar)) 
            while i <= i1:
                c='-----'
                nomec = "--------------------------------------------------"
                vpc="------------"
                dpgc="----------"
                cdoc="--------------------"
                cpar="---"
                vencli="----------"
                co= sqlres1[i][0]
                nomef=sqlres1[i][1]
                dpgf= recupdata(sqlres1[i][2])
                vpco1=sqlres1[i][3] 
                vpco=recuperaval(sqlres1[i][3])
                total1=total1-vpco1
                total=total1
                total=recuperaval(total)
                codoc=sqlres1[i][4]
                copar=sqlres1[i][5]
                venfor= recupdata(sqlres1[i][6])
                i=i+1
                tv.insert("","end",value=(c,nomec,co,nomef,vencli,venfor,dpgc,dpgf,vpc,vpco,total,cdoc,cpar,codoc,copar)) 
            return
      except Error as ex: 
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao ler registro {ex}\n\n{detalhes}", janela4) 
           #messagebox1("Erro ao tentar ler o registro linha 2199 "+str(ex),janela4)
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4) 
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 2203 "+str(ex),janela4)
        cursor.close() 

def consultaatrasoopcao2(event):
   tv.delete(*tv.get_children())
   data = date.today() 
   ano = data.year
   mes = data.month
   dia = data.day
   if dataini.get() !="":
       if datafim.get()=="":
         messagebox1("Data final precisa ser digitada",janela4)
         dataini.delete(0,END)
         return
   if datafim.get() !="":
       if dataini.get()=="":
         messagebox1("Data inicial precisa ser digitada",janela4)
         datafim.delete(0,END)
         return

   memini=dataini.get()
   memfim=datafim.get()
      
   memini = memini[6:]+"-"+memini[3:5]+"-"+memini[0:2]
   memfim= memfim[6:]+"-"+memfim[3:5]+"-"+memfim[0:2]
      
   #escolhido=escolha.get()
   escolhido=variaveis1.setescolhido(escolha.get())   
   escolhido=variaveis1.getescolhido()
   try: 
      banco = sqlite3.connect('contaspagar.db')
      cursor = banco.cursor()
      try:
        if escolhido == "A" and dataini.get()=="":
          cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao 
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND a.pagamento='' AND strftime("%Y-%m-%d",a.vencimento) < '{data}' ORDER BY a.vencimento ASC''')
   
        elif escolhido=="D" and dataini.get()=="":
          cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND a.pagamento='' AND strftime("%Y-%m-%d",a.vencimento) < '{data}' ORDER BY a.vencimento DESC''')
          
        elif escolhido == "A" and dataini.get()!="":
           cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND a.pagamento='' AND strftime("%Y-%m-%d",a.vencimento) >= '{memini}' AND strftime("%Y-%m-%d",a.vencimento) <='{memfim}' ORDER BY a.vencimento ASC''')  
        
        else:
           cursor.execute(f'''SELECT a.codigo,b.nome,a.compra,a.vencimento,a.descricao,a.pagamento,
                                    a.valpagar,a.documento,a.tparcela,a.inclusao
                                    FROM  contasrec a, cliente b WHERE a.codigo = b.codigo  AND a.pagamento='' AND strftime("%Y-%m-%d",a.vencimento) >= '{memini}' AND strftime("%Y-%m-%d",a.vencimento) <='{memfim}' ORDER BY a.vencimento DESC''')  
  
        sqlres=cursor.fetchall()
         
        if len(sqlres) == 0:
            messagebox1("Não tem dados a mostrar na consulta",janela4)
            cursor.close()
            
        else:
            for (c,n,co,ve,de,pg,vp,doc,par,inc) in sqlres:
               co=recupdata(co)
               ve=recupdata(ve)
               pg=recupdata(pg)
               vp=recuperaval(vp)
               inc=recupdata(inc)
               tv.insert("","end",value=(c,n,co,ve,de,pg,vp,doc,par,inc)) 
               
      except Error as ex: 
           #messagebox1("Erro ao tentar ler o registro linha 2199 "+str(ex),janela4)
           detalhes = traceback.format_exc()
           messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4) 
           cursor.close()
           
   except Error as ex:
        detalhes = traceback.format_exc()
        messagebox1(f"erro ao conectar com Banco de dados {ex}\n\n{detalhes}", janela4) 
        #messagebox1("Erro ao tentar ao conectar com Banco de Dados contaspagar linha 2203 "+str(ex),janela4)
        cursor.close() 

def consulta_caixaprevisto(janela3):
   global janela4 
   global tv 
   #global escolhido
   global escolha
   global dataini 
   global datafim

   janela4 = Toplevel()
   janela4.title("Consulta Caixa Previso no Período ESC para SAIR -  F3 - PARA COSULTAR")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,1330, 650, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   
# a.codigo,a.nome,c.codigo,c.nome,a.pagamento,c.pagamento,c.valpagar,a.valpagar,a.documento,a.tparcela,b.documento,b.tparcela from contasrec a, cliente b, contas c
   #tv=ttk.Treeview(janela4,columns=('codigoc', 'nomec', 'codigof', 'nomef','vencli','venfor','pagcli', 'pagf','valcli','valf','caixa','docli','tparcli','dof','tparfor'), show= 'headings')
   # linha abaixo substitue linha acima
    
   # 2. Agora sim, aqui você usa exatamente o tv = ttk.Treeview (mas herdando da classe acima)
   # Instancia a tabela usando a nova classe personalizada 'AcceleratedTreeview', 
   # passando a janela, as colunas e os parâmetros visuais normais. 
   tv = AcceleratedTreeview(janela4, columns=('codigoc', 'nomec', 'codigof', 'nomef','vencli','venfor','pagcli', 'pagf','valcli','valf','caixa','docli','tparcli','dof','tparfor'), show= 'headings') 
   
   tv.column('codigoc', minwidth=5, width=50)
   tv.column('nomec', minwidth=0, width=120)
   tv.column('codigof', minwidth=5, width=50)
   tv.column('nomef', minwidth=0, width=120)
   tv.column('vencli', minwidth=0, width=80)
   tv.column('venfor', minwidth=0, width=80)
   tv.column('pagcli', minwidth=0, width=80)
   tv.column('pagf', minwidth=9, width=80)
   tv.column('valcli', minwidth=0, width=100)
   tv.column('valf', minwidth=0, width=100)
   tv.column('caixa', minwidth=0, width=100)
   tv.column('docli', minwidth=0, width=100)
   tv.column('tparcli', minwidth=0, width=50)
   tv.column('dof', minwidth=0, width=100)
   tv.column('tparfor', minwidth=0, width=70)
   
      
   tv.heading('codigoc', text='CÓDIGO CLI' )
   tv.heading('nomec', text='NOME CLIENTE')
   tv.heading('codigof', text='CÓDIGO FOR')
   tv.heading('nomef', text='NOME FORNECEDOR')
   tv.heading('vencli', text='VENC.CLI')
   tv.heading('venfor', text='VENC.FOR')
   tv.heading('pagcli', text='PAG. CLI')
   tv.heading('pagf', text= 'PAG FOR')
   tv.heading('valcli', text='RECEBEU')
   tv.heading('valf', text='PAGOU')
   tv.heading('caixa', text='CAIXA')
   tv.heading('docli', text='DOC.CLIENTE')
   tv.heading('tparcli', text='PARC.CLIENTE')
   tv.heading('dof', text='DOC.FORNEC')
   tv.heading('tparfor', text='PAR.FORNEC')

   Label(janela4, text="Data Inicial:", font=('Arial', 9)).place(relx=0.005,rely=0.05)   
   dataini = Entry(janela4,width=15)
   dataini.place(relx=0.06,rely=0.05)
   Label(janela4, text="Data Final:", font=('Arial', 9)).place(relx=0.17,rely=0.05)   
   datafim = Entry(janela4,width=15)
   datafim.place(relx=0.22,rely=0.05)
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
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: consultacodigoopcao())
   janela4.bind("<F3>", consultacaixaprevisto)
   dataini.bind("<KeyRelease>", dadosdataini)
   datafim.bind("<KeyRelease>", dadosdatafim)
   dataini.bind("<FocusIn>",vercampos1)
   datafim.bind("<FocusIn>",vercampos1)

def consulta_caixa(janela3):
   global janela4 
   global tv 
   #global escolhido
   global escolha
   global dataini 
   global datafim

   janela4 = Toplevel()
   janela4.title("Consulta Caixa Real no Período ESC para SAIR -  F3 - PARA COSULTAR")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,1330, 650, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   
   # a.codigo,a.nome,c.codigo,c.nome,a.pagamento,c.pagamento,c.valpagar,a.valpagar,a.documento,a.tparcela,b.documento,b.tparcela from contasrec a, cliente b, contas c
   tv=ttk.Treeview(janela4,columns=('codigoc', 'nomec', 'codigof', 'nomef','vencli','venfor','pagcli', 'pagf','valcli','valf','caixa','docli','tparcli','dof','tparfor'), show= 'headings')
    
   # 2. Agora sim, aqui você usa exatamente o tv = ttk.Treeview (mas herdando da classe acima)
   # Instancia a tabela usando a nova classe personalizada 'AcceleratedTreeview', 
   # passando a janela, as colunas e os parâmetros visuais normais. 
   tv = AcceleratedTreeview(janela4, columns=('codigoc', 'nomec', 'codigof', 'nomef','vencli','venfor','pagcli', 'pagf','valcli','valf','caixa','docli','tparcli','dof','tparfor'), show= 'headings')  
   tv.column('codigoc', minwidth=5, width=50)
   tv.column('nomec', minwidth=0, width=120)
   tv.column('codigof', minwidth=5, width=50)
   tv.column('nomef', minwidth=0, width=120)
   tv.column('vencli', minwidth=0, width=80)
   tv.column('venfor', minwidth=0, width=80)
   tv.column('pagcli', minwidth=0, width=80)
   tv.column('pagf', minwidth=9, width=80)
   tv.column('valcli', minwidth=0, width=100)
   tv.column('valf', minwidth=0, width=100)
   tv.column('caixa', minwidth=0, width=100)
   tv.column('docli', minwidth=0, width=100)
   tv.column('tparcli', minwidth=0, width=50)
   tv.column('dof', minwidth=0, width=100)
   tv.column('tparfor', minwidth=0, width=70)
   
      
   tv.heading('codigoc', text='CÓDIGO CLI' )
   tv.heading('nomec', text='NOME CLIENTE')
   tv.heading('codigof', text='CÓDIGO FOR')
   tv.heading('nomef', text='NOME FORNECEDOR')
   tv.heading('vencli', text='VENC.CLI')
   tv.heading('venfor', text='VENC.FOR')
   tv.heading('pagcli', text='PAG. CLI')
   tv.heading('pagf', text= 'PAG FOR')
   tv.heading('valcli', text='RECEBEU')
   tv.heading('valf', text='PAGOU')
   tv.heading('caixa', text='CAIXA')
   tv.heading('docli', text='DOC.CLIENTE')
   tv.heading('tparcli', text='PARC.CLIENTE')
   tv.heading('dof', text='DOC.FORNEC')
   tv.heading('tparfor', text='PAR.FORNEC')

   Label(janela4, text="Data Inicial:", font=('Arial', 9)).place(relx=0.005,rely=0.05)   
   dataini = Entry(janela4,width=15)
   dataini.place(relx=0.06,rely=0.05)
   Label(janela4, text="Data Final:", font=('Arial', 9)).place(relx=0.17,rely=0.05)   
   datafim = Entry(janela4,width=15)
   datafim.place(relx=0.22,rely=0.05)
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
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: consultacodigoopcao())
   janela4.bind("<F3>", consultacaixaopcao2)
   dataini.bind("<KeyRelease>", dadosdataini)
   datafim.bind("<KeyRelease>", dadosdatafim)
   dataini.bind("<FocusIn>",vercampos1)
   datafim.bind("<FocusIn>",vercampos1)

def consulta_ematraso(janela3):
   global janela4 
   global tv 
   #global escolhido
   global escolha
   global dataini 
   global datafim

   janela4 = Toplevel()
   janela4.title("Consultas por Pagamento em atraso ESC para SAIR -  F3 - PARA COSULTAR")
   janela4.resizable(False, False) # tamanho fixo             
   janela4.transient(janela3) # de onde vem a janela
   janela4.focus_force() #forçar foco
   janela4.grab_set()    # impede que click na janela principal sem
   #'1500x1500' 
   centro=centralizacao(janela4,1330, 650, posx, posy)
   janela4.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
   keyboard.on_press_key("esc", lambda _: janela4.destroy())
   

   #tv=ttk.Treeview(janela4,columns=('codigo', 'nome', 'compra', 'vencimento','descricao', 'pagamento', 'valpagar','documento','tparcela', 'inclusao'), show= 'headings')
  
   # 2. Agora sim, aqui você usa exatamente o tv = ttk.Treeview (mas herdando da classe acima)
   # Instancia a tabela usando a nova classe personalizada 'AcceleratedTreeview', 
   # passando a janela, as colunas e os parâmetros visuais normais.
   tv = AcceleratedTreeview(janela4, columns=('codigo', 'nome', 'compra', 'vencimento','descricao', 'pagamento', 'valpagar', 'documento','tparcela','inclusao' ), show= 'headings') 
   
   tv.column('codigo', minwidth=5, width=50)
   tv.column('nome', minwidth=0, width=250)
   tv.column('compra', minwidth=0, width=250)
   tv.column('vencimento', minwidth=9, width=100)
   tv.column('descricao', minwidth=1, width=250)
   tv.column('pagamento', minwidth=0, width=100)
   tv.column('valpagar', minwidth=0, width=100)
   tv.column('documento', minwidth=0, width=200)
   tv.column('tparcela', minwidth=0, width=200)
   tv.column('inclusao', minwidth=0, width=100)
      
   tv.heading('codigo', text='CÓDIGO' )
   tv.heading('nome', text='NOME')
   tv.heading('compra', text='COMPRA')
   tv.heading('vencimento', text='VENCIMENTO')
   tv.heading('descricao', text='DESCRIÇÃO')
   tv.heading('pagamento', text='PAGAMENTO')
   tv.heading('valpagar', text='VALOR A PAGAR')
   tv.heading('documento', text='DOCUMENTO')
   tv.heading('inclusao', text='INCLUSÂO')
    
   Label(janela4, text="Data Inicial:", font=('Arial', 9)).place(relx=0.005,rely=0.05)   
   dataini = Entry(janela4,width=15)
   dataini.place(relx=0.06,rely=0.05)
   Label(janela4, text="Data Final:", font=('Arial', 9)).place(relx=0.17,rely=0.05)   
   datafim = Entry(janela4,width=15)
   datafim.place(relx=0.22,rely=0.05)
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
   escolhido=variaveis1.setescolhido(escolha.get())
  # keyboard.on_press_key("f3", lambda _: consultacodigoopcao())
   janela4.bind("<F3>", consultaatrasoopcao2)
   dataini.bind("<KeyRelease>", dadosdataini)
   datafim.bind("<KeyRelease>", dadosdatafim)
   dataini.bind("<FocusIn>",vercampos1)
   datafim.bind("<FocusIn>",vercampos1)

  
  


def contasrec_menu(janela1):
 janela3 = Toplevel() # janela de nível superior
 janela3.title("Menu Manutenção -Cliente  Consultas Relatorios  F1 - PARA SAIR")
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


 filemenu.add_command(label = " Inclusão",command= lambda: incluircontasrec_click(janela3))
 filemenu.add_command(label = " Consulta",command= lambda: cosultacontasrec_click(janela3))
 filemenu.add_command(label = " Alteração",command=lambda: alteracaocontasrec_click(janela3))
 filemenu.add_command(label = " Excluir", command=lambda:  excluircontasrec_click(janela3))
 menujan2.add_cascade(label = "Manutenção Contas Receber", menu = filemenu)


 consultamenu= Menu(menujan2, tearoff=0,)
 consultamenu.add_command(label = " Consulta por Compra",command= lambda: consulta_compra(janela3))
 consultamenu.add_command(label = " Consulta por pagamento",command= lambda: consulta_pagamento(janela3))
 consultamenu.add_command(label = " Consulta em atraso",command= lambda: consulta_ematraso(janela3))
 consultamenu.add_command(label = " Consulta por vencimento",command= lambda: consulta_vencimento(janela3))
 consultamenu.add_command(label = " Consulta por Codigo",command=lambda: consulta_codigo2(janela3))
 consultamenu.add_command(label = " consulta por pedaço do nome: ", command=lambda:  consulta_porcao2(janela3))
 consultamenu.add_command(label = " consulta Fluxo Caixa Real: ", command=lambda:  consulta_caixa(janela3))
 consultamenu.add_command(label = " consulta Fluxo Caixa Previsto: ", command=lambda:  consulta_caixaprevisto(janela3))
 menujan2.add_cascade(label = "Consutas diversas", menu = consultamenu)



 editmenu2 = Menu(menujan2, tearoff=0)
 editmenu2.add_command(label = "Nome", command= lambda: rel_nome2(janela3))
 editmenu2.add_command(label = "Compras", command=lambda: rel_compras(janela3))
 editmenu2.add_command(label = "Pagamento", command=lambda: rel_pagamento(janela3))
 editmenu2.add_command(label = "Vencimento", command= lambda: rel_vencimento(janela3))
 editmenu2.add_command(label = "Em atraso", command= lambda: rel_atraso(janela3))
 editmenu2.add_command(label = "Pedaço do nome",command=lambda: rel_nomep2(janela3))
 editmenu2.add_command(label = "Codigo Cliente", command= lambda: rel_codigo2(janela3))
 editmenu2.add_command(label = "Fluxo de Caixa Real", command= lambda: rel_caixa(janela3))
 editmenu2.add_command(label = "Fluxo de Caixa Previsto", command= lambda: rel_caixap(janela3))
 menujan2.add_cascade(label = "Relatórios", menu = editmenu2)

 nome_tabela_escolhida="contasrec"
 
 menu_grafico = Menu(menujan2, tearoff=0)
 menu_grafico.add_command(label="Inclusão/vencimento mes/ano Gráfico escolha", command=lambda: grafico_tela(nome_tabela_escolhida))
 menu_grafico.add_command(label="Inclusão/vencimento no mês Gráfico escolha", command=lambda: grafico_tela_mes(nome_tabela_escolhida))
 menujan2.add_cascade(label='Gráficos',menu = menu_grafico)

 
 menusair = Menu(menujan2, tearoff=0)
 menusair.add_command(label= "Sair click aqui", command=janela3.destroy) 
 menujan2.add_cascade(label='para Sair',menu = menusair)

 janela3.config(menu=menujan2) #linha necessaria para aprecer o menu na janela de trabalho
 largura= 550
 altura = 450
 centro=centralizacao(janela3,largura, altura, posx, posy)
 sql='''CREATE TABLE IF NOT EXISTS contasrec (codigo varchar(5)  NOT NULL,
                                               documento varchar(20),
                                               tparcela varchar(3), 
                                               compra TEXT NOT NULL, 
                                               vencimento TEXT NOT NULL,
                                               descricao varchar(50),
                                               pagamento TEXT,
                                               valpagar REAL(14,2) NOT NULL,
                                               inclusao TEXT NOT NULL,
                                               PRIMARY KEY (codigo,documento,tparcela),   
                                               FOREIGN KEY(codigo) REFERENCES  cliente(codigo)
                                               )'''

 criartabela2(janela3,sql) 
 janela3.geometry("%dx%d+%d+%d" % (centro.largura1, centro.altura1, centro.posx, centro.posy))
 keyboard.on_press_key("f1", lambda _: janela3.destroy())
 #janela3.mainloop()

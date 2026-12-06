entradas = [] 
retiradas = []

while True :
    
   tipo = input("Entrada,Retirada ou Sair? : (E/R/F) : ").upper()
   if tipo == "F" :
          print("Obrigado Pela Utilizacao dos Nossos Servicos!")
          break
   
   elif tipo !=  "E" and tipo != "R" :
        print("Opção inválida!")
        continue
   if tipo == "E" :
      valor = float(input("Qual e o Valor de Entrada?: "))
   else :
      valor = float(input("Qual e o Valor de Retirada? :")) 
   
   
   if valor <= 0 :
       print("Valor Invalido!")
       continue     

   if tipo == "E" : 
       entradas.append(valor)
   else:
       retiradas.append(valor)


   print("Entradas:",entradas)
   print("Retiradas:",retiradas)  
   
total_entradas = 0
total_retiradas = 0
    
for valor in entradas :
    total_entradas  += valor
for valor in retiradas :
    total_retiradas += valor    
  
saldo = total_entradas - total_retiradas


print(f"Total de Entradas  : {total_entradas:.2f}")
print(f"Total De Retiradas : {total_retiradas:.2f}")
print(f"Saldo Total : {saldo:.2f}")
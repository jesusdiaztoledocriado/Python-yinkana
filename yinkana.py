import socket
import re
import hashlib
import struct
import base64
def identificad(ide):
   
   identificador = "identifier:"
   indice_inicio = ide.find(identificador)
   indice_fin = ide.find('\n', indice_inicio)
   if indice_inicio != -1 and ide is not None:  # Si se encuentra el identificador
      indice_inicio += len(identificador)  #índice  después del identificador
      caracteres_despues = ide[indice_inicio:indice_fin].strip()  
      print (caracteres_despues)
      return caracteres_despues
        
def cksum(pkt):
    # type: (bytes) -> int
    if len(pkt) % 2 == 1:
        pkt += b'\0'
    s = sum(array.array('H', pkt))
    s = (s >> 16) + (s & 0xffff)
    s += s >> 16
    s = ~s

    if sys.byteorder == 'little':
        s = ((s >> 8) & 0xff) | s << 8
    return s & 0xffff

def read1(sock): 
    data=""
    for d in range(5):
        msg=sock.recv(9999)
        data+=msg.decode() 
    return data  
         
def read(sock,final): 
    data=""
    while data.find(final)==-1:
        msg=sock.recv(7000)
        data+=msg.decode("utf-8","replace") 
        print(data)
    return data  

def apartado0():
    sock = socket.socket()
    sock.connect(("rick", 2000))
    mensaje0 = sock.recv(1024)
    print(mensaje0.decode())
    sock.sendall("pro_yak".encode())
    mensaje0 = sock.recv(1024)
    print(mensaje0.decode())
    sock.close()

    apartado1(mensaje0)
    
def  apartado1(resp):
    identificador1=identificad(resp.decode())

#----------------Creamos el servidor UDP en el puerto 7631----------------------
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(('',7631))#host,pueto
    sock.sendto('7631 {0}'.format(identificador1).encode(),('rick',4000))
    resp1,destino = sock.recvfrom(1024)
    sock.sendto((identificador1.upper()).encode(),destino)
    resp1,destino = sock.recvfrom(1024)
    print(resp1.decode())
    sock.close()
    apartado2(resp1)

def apartado2(resp):  
    sock = socket.socket()
    sock.connect(("rick", 3006))
    identificador2=identificad(resp.decode())
    final=""
    resp="╭(◉)╮"
    leer=read(sock,resp)  	
    cor=leer.count("[❤]")
    for i in range (0,cor-1):
    	final+="[❤]"       
    identificador2+= ' '+ final+' --'
    print(identificador2)
    sock.send(identificador2.encode())
    resp4=sock.recv(1024)
    print(resp4.decode("utf-8","replace"))
    sock.close()
    apartado3(resp4)
    
    
def apartado3(resp): 

    sock = socket.socket()
    sock.connect(("rick", 6520))
    identificador=identificad(resp.decode())
    sock.send(identificador.encode())
    data = ""
    ite = 0
    while ite < 5: #recibo el mensaje
        msg = sock.recv(6090)
        data += msg.decode("utf-8", "replace")
        print(data)
        ite += 1
        
    palabras = re.findall(r'\b\w+\b', data)
    numeros = re.findall(r'\d+', data)
    poscion = "" 
    lista = [] 
    p = 0
    for i in palabras:    # busco palabra palindroma
        if i.lower() == i.lower()[::-1] and i not in numeros:
            poscion = i
            palabras = palabras[:palabras.index(i)]

    lista_filtrada = ([palabra for palabra in palabras if palabra not in  numeros])  #elimino los numeros de la lista
    p=len(lista_filtrada)-1

    for a in (palabras): #ordeno la lista
        
        if a in numeros:
            lista.append(invertir_numero(a))
        else:
            lista.append(lista_filtrada[p])
            p-=1
           
    cadena_texto = ' '.join(lista) + ' --'
    print(cadena_texto)
    sock.send(cadena_texto.encode())
    resp4=sock.recv(1024)
    print(resp4.decode("utf-8","replace"))
    sock.close()
    apartado4(resp4)
    
def invertir_numero(numero):
    return (numero[::-1])

def apartado4(resp): 

   sock = socket.socket()
   sock.connect(("rick", 9000))
   identi=identificad(resp.decode())
   sock.send(identi.encode())
   msg = sock.recv(7)
   tam = msg[0:6].decode('ascii')
   print(msg)
   end = 0
   if(tam.isnumeric()):
       end = int(float(tam)) 
       print(end)
   msg = sock.recv(1024)
   while(len(msg)<end):
       msg = msg + sock.recv(1024)
   content = msg
   md5sum = hashlib.md5(content)
   result = md5sum.digest()
   sock.send(result)
   msg = read1(sock)
   sock.close()
   print(msg)


   apartado4(msg)
   
def apartado5(resp): 

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    rick = ("rick", 6002)
    inlp = "INLP"
    tipo = 0
    code = 0
    sequence = 1
    identificador = identificad(resp.encode())
    payload = base64.b64encode(identificador.encode())
    message = struct.pack('!3shbh', inlp.encode(), tipo, code, sequence) + payload
    checksum = cksum(message)
    print(message)
    message = struct.pack('!3shbHh', inlp.encode(), tipo, code, checksum, sequence) + payload
    sock.sendto(message, rick)
    msg, rick = sock.recvfrom(2048)
    reto = base64.b64decode(msg[10:] + b'=' * (2048-len(msg[10:0])))
    print(reto.decode())
    sock.close()
    sock.close()
   


















apartado0()


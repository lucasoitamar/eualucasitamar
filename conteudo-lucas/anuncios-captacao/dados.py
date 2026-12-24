# Gera timeline.json de cada anúncio: python3 dados.py <pasta com ind/farm/bol.json>
import json,sys
K=sys.argv[1]
W=lambda n:json.load(open(f'{K}/{n}.json'))
def caps(words,lines,off):
    out=[];i=0
    for l in lines:
        n,t=l.split('|',1); n=int(n); g=words[i:i+n]; i+=n
        out.append([g[0][0]+off,g[-1][1]+off,t])
    assert i==len(words),(i,len(words))
    return out
def fecha(c,total):
    for i in range(len(c)-1): c[i][1]=min(c[i+1][0],c[i][1]+0.45)
    c[-1][1]=total
    return [[round(a,2),round(b,2),t] for a,b,t in c]
ind=caps(W('ind'),["5|Dono de empresa em *Barretos*","2|e região:","5|se a *indicação* parar amanhã,","4|*quem vai te chamar?*","3|Indicação é ótima,","4|mas você *não controla*.","3|Anúncio, *você controla*.","5|Em uma farmácia de bairro,","4|foram *812*","3|conversas no *WhatsApp*","3|em 90 dias,","6|por *menos de R$ 4* cada.","4|Eu sou o Lucas,","4|da *Código 8X*.","6|A gente cuida do seu anúncio","3|e te mostra","4|*quanto custou* cada pessoa","3|que te chamou.","5|É pra empresa que *já vende*","4|e quer *vender mais*.","5|A gestão começa em","4|*R$ 1.000 por mês*,","5|fora a verba do anúncio.","3|*Toca no botão*,","4|me chama no *WhatsApp*","3|e me conta","4|o que *você vende*.","3|Eu te falo","5|se vale a pena *anunciar*."],0)
O=28.6
farm=[[0.4,3.0,"*812 conversas* no WhatsApp em 90 dias"],[3.0,6.1,"pagando *menos de R$ 4* cada"],[6.3,8.75,"numa *farmácia de bairro* em Barretos"],
 [9.17,11.75,"*1.* Anúncio com *produto e preço*"],[12.17,14.6,"Combo de *R$ 20*, linha bebê"],[14.6,16.8,"nada de post bonito *sem oferta*"],
 [17.17,19.6,"*2.* Datas do varejo"],[19.7,22.7,"mas sempre com *oferta clara*"],[22.95,23.7,"*3.* E terceiro:"],[24.08,26.3,"tudo cai no *WhatsApp*"],[26.3,28.5,"o WhatsApp é o *balcão da farmácia*"]]
farm+=caps(W('farm'),["3|E esse caminho","5|não é só pra *farmácia*.","3|Serve pra *loja*,","2|*clínica, oficina*.","4|A gestão começa em","4|*R$ 1.000 por mês*,","5|fora a verba do anúncio.","3|*Toca no botão*,","4|me chama no *WhatsApp*","3|e me conta","4|o que *você vende*."],O)
bol=[[0,2.12,"Seguidor *não paga boleto*,"],[2.12,3.6,"eu sei que dói ouvir isso."],[3.66,5.9,"Mas dá pra ter *10 mil seguidores*"],[5.9,7.7,"e *não vender nada* pelo Instagram."],[7.94,9.9,"E dá pra ter *300 seguidores*"],[9.9,11.9,"e receber cliente no *WhatsApp*"],[11.9,12.9,"*todo santo dia*."]]
c=[[26.1,26.92,"A *Tá no Jeito*,"],[26.92,29.28,"um marido de aluguel de Barretos,"],[29.28,31.62,"que faz calhas, elétrica,"],[31.62,33.5,"desentupimento e encanamento,"],[33.56,34.42,"começou com a gente"],[34.42,36.7,"com *350 seguidores*."],[36.92,38.44,"Em seis meses recebeu"],[38.44,40.72,"*545 pedidos* de orçamento"],[40.72,41.6,"no *WhatsApp*."]]
b=[[21.18,22.8,"O que *paga as contas* da sua empresa"],[22.8,24.6,"é gente chamando no *WhatsApp*"],[24.6,25.84,"pra *perguntar preço*."]]
bol+=[[x-13.02,y-13.02,t] for x,y,t in c]+[[x+7.58,y+7.58,t] for x,y,t in b]
bol+=caps(W('bol'),["4|Quer saber quanto *custaria*","2|uma conversa","3|no *seu negócio*?","4|A gestão começa em","4|*R$ 1.000 por mês*,","5|fora a verba do anúncio.","3|*Toca no botão*","5|e me chama no *WhatsApp*."],33.46)
T={'indicacao':(37.09,ind),'farmacia':(O+13.83,farm),'boleto':(33.46+9.68,bol)}
json.dump({k:{'total':t,'caps':fecha(sorted(c),t)} for k,(t,c) in T.items()},open('timeline.json','w'),ensure_ascii=False,indent=0)

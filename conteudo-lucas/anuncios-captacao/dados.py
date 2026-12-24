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
obj=caps(W('obj'),["5|Já *pagou alguém* pra fazer","5|anúncio e *não viu resultado*?","5|Então me responde uma coisa:","4|te mostraram *quanto custou*","3|cada pessoa que","4|te chamou no *WhatsApp*?","3|Se não mostraram,","4|você *pagou no escuro*.","4|Eu sou o Lucas,","4|da *Código 8X*.","5|Aqui você vê *quanto investiu*,","3|quantas pessoas *chamaram*","5|e *quanto custou* cada uma.","4|Numa farmácia de bairro,","5|foi *menos de R$ 4*","2|por conversa.","4|A gestão começa em","4|*R$ 1.000 por mês*,","5|fora a verba do anúncio.","3|*Toca no botão*","3|e me conta","3|o que *aconteceu*.","5|Eu olho e te falo","5|o que eu *faria diferente*."],0)
dec=caps(W('dec'),["5|Você *já viu os casos*,","4|*já viu o preço*,","5|e *ficou de pensar*, né?","5|Então deixa eu te mostrar","3|como é *começar*","5|com a *Código 8X*.","4|*Primeiro*, você me conta","6|*o que vende* e pra quem.","6|*Depois*, a gente monta o anúncio,","4|com *produto e oferta*.","5|Aí as pessoas te chamam","2|no *WhatsApp*,","3|e você acompanha","4|*quanto custou* cada uma.","7|São *R$ 1.000 por mês* pra começar,","5|fora a verba do anúncio.","3|*Toca no botão*","3|e me manda:","2|*“quero começar”*.","5|E se ficou alguma dúvida,","3|manda a dúvida,","4|que eu *te respondo*."],0)
prop=caps(W('prop'),["5|Se você já entendeu que","5|precisa de um *profissional capacitado*","5|pra cuidar dos seus anúncios,","4|*fala com a gente*.","5|Aqui na *Código 8X*,","3|a gente *garante*:","3|você *vai aparecer*,","6|e vai ter *cliente te chamando*","2|no *WhatsApp*,","2|*pedindo orçamento*.","5|A gestão é a partir","5|de *R$ 1.000 por mês*,","5|fora a verba do anúncio.","3|*Toca no botão*","4|e *fala comigo agora*."],0)
casos=caps(W('casos'),["3|*Três clientes* nossos,","4|três *resultados de verdade*.","3|*Farmácia de bairro*:","6|*812 conversas* no WhatsApp","3|em 90 dias,","6|por *menos de R$ 4* cada.","4|*Decoração de festa infantil*:","7|*1.127 conversas*","7|em 2026,","6|também por *menos de R$ 4*.","3|*Limpeza de estofados*:","6|*697 conversas*","3|em 10 meses,","6|por *menos de R$ 12* cada.","6|Cada negócio *tem o seu custo*.","3|E o seu,","2|*quanto custaria*?","4|Eu sou o Lucas,","4|da *Código 8X*.","5|A gestão é a partir","5|de *R$ 1.000 por mês*,","5|fora a verba do anúncio.","3|*Toca no botão*","3|e me conta","4|o que *você vende*."],0)
T={'casos':(37.73,casos),'proposta':(19.7,prop),'objecao':(31.5,obj),'decisao':(28.97,dec),'indicacao':(37.09,ind),'farmacia':(O+13.83,farm),'boleto':(33.46+9.68,bol)}
json.dump({k:{'total':t,'caps':fecha(sorted(c),t)} for k,(t,c) in T.items()},open('timeline.json','w'),ensure_ascii=False,indent=0)

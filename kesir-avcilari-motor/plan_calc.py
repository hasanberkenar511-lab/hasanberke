data = {
1:[("Sayılar ve Nicelikler (1)",7,57),("Sayılar ve Nicelikler (2)",1,18),("Sayılar ve Nicelikler (3)",1,7),("İşlemlerden Cebirsel Düşünmeye",4,50),("Nesnelerin Geometrisi (1)",2,15),("Nesnelerin Geometrisi (2)",3,15),("Veriye Dayalı Araştırma",1,10)],
2:[("Nesnelerin Geometrisi (1)",5,25),("Sayılar ve Nicelikler (1)",6,41),("İşlemlerden Cebirsel Düşünmeye",6,55),("Sayılar ve Nicelikler (2)",5,30),("Nesnelerin Geometrisi (2)",2,11),("Veriye Dayalı Araştırma",1,10)],
3:[("Sayılar ve Nicelikler (1)",8,26),("Sayılar ve Nicelikler (2)",8,45),("İşlemlerden Cebirsel Düşünmeye",8,55),("Nesnelerin Geometrisi (1)",5,21),("Nesnelerin Geometrisi (2)",3,10),("Veriye Dayalı Araştırma",1,15)],
4:[("Sayılar ve Nicelikler (1)",5,23),("Sayılar ve Nicelikler (2)",8,43),("İşlemlerden Cebirsel Düşünmeye",9,50),("Nesnelerin Geometrisi (1)",4,17),("Nesnelerin Geometrisi (2)",3,11),("Nesnelerin Geometrisi (3)",3,13),("Olayların Olasılığı ve Veriye Dayalı Araştırma",2,15)],
5:[("Sayılar ve Nicelikler (1)",2,28),("Geometrik Şekiller",7,34),("İstatistiksel Araştırma Süreci",2,24),("İşlemlerle Cebirsel Düşünme",3,14),("Geometrik Nicelikler",4,14),("Sayılar ve Nicelikler (2)",5,20),("Sayılar ve Nicelikler (3)",2,29),("Veriden Olasılığa",2,9)],
6:[("İstatistiksel Araştırma Süreci",2,24),("Sayılar ve Nicelikler",4,53),("Veriden Olasılığa",1,9),("Geometrik Şekiller",4,20),("İşlemlerle Cebirsel Düşünme ve Değişimler",3,33),("Geometrik Nicelikler",6,33)],
7:[("Sayılar ve Nicelikler (1)",4,29),("Geometrik Nicelikler (1)",6,19),("İstatistiksel Araştırma Süreci",2,24),("Dönüşüm",2,8),("Geometrik Şekiller",2,6),("Sayılar ve Nicelikler (2)",3,20),("Veriden Olasılığa",3,9),("İşlemlerle Cebirsel Düşünme ve Değişimler",4,39),("Geometrik Nicelikler (2)",4,18)],
}
tot_ch=tot_p=0
for g,ts in data.items():
    ch=sum(n for _,n,_ in ts); p=0; heavy=0
    for name,n,h in ts:
        per = 32 if h/n>=10 else 24
        if per==32: heavy+=n
        p+=n*per
    pages=p/4
    print(g, "ch",ch,"heavy",heavy,"panels",p,"pages",pages, "hours",sum(h for *_,h in ts))
    tot_ch+=ch; tot_p+=p
print("TOTAL",tot_ch,tot_p,tot_p/4)

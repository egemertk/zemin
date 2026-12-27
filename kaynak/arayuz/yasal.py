# yasal metin taslaklari: hem uygulama ici (yasal.json) hem herkese acik sayfalar (gizlilik.html ...)
import json,sys,html
KIM='[AD SOYAD]';ADR='[AÇIK ADRES]';EPO='[DESTEK E-POSTASI]';TAR='[YAYIN TARİHİ]'
P=[
("kosullar","Kullanım koşulları","Oyunu kullanırken geçerli kurallar",[
("Taraflar",[f"Zemin oyununu {KIM} (\"biz\") sunar. Oyunu indiren, açan veya oynayan herkes \"kullanıcı\"dır. İletişim: {EPO}, {ADR}."]),
("Hizmet",["Zemin; bota karşı, aynı cihazda ve internet üzerinden oynanan bir strateji oyunudur. Dersler, bulmacalar, maç geçmişi ve maç incelemesi içerir.","Oyun ücretsizdir. Bazı görünümler, jetonlar ve Zemin Plus üyeliği ücretlidir. Ücretli içerik maç kazanma şansını artırmaz."]),
("Yaş",["18 yaşından küçükler oyunu velisinin bilgisi ve izniyle kullanır. Satın alma için velinin onayı gerekir."]),
("Hesap",["Oynamak için hesap zorunlu değildir. Hesap açarsan şifreni korumak senin sorumluluğundadır. Hesabını başkasına satamaz veya devredemezsin."]),
("Yasak davranışlar",["Bilgisayar programından veya başka birinden yardım alarak puanlı ya da online maç oynamak.","Bilerek kaybetmek, anlaşmalı maç yapmak, bağlantıyı kasten kesmek.","Sohbette hakaret, tehdit, taciz, reklam veya kişisel bilgi paylaşmak.","Oyunun yazılımını değiştirmek, sunucuyu yormak, jeton veya puan üretmeye çalışmak."]),
("Yaptırım",["Bu kurallar ihlal edilirse durumun ağırlığına göre uyarı verebilir, sohbeti kapatabilir, puanı düzeltebilir, hesabı geçici veya kalıcı olarak kapatabiliriz. Kararın gerekçesini bildiririz. Karara 30 gün içinde e-postayla itiraz edebilirsin."]),
("Jetonlar",["Jeton yalnızca Zemin içinde kullanılır. Para değildir, paraya çevrilemez, başkasına aktarılamaz."]),
("Fikri haklar",["Oyunun adı, yazılımı, çizimleri ve metinleri bize aittir. Sana kişisel kullanım için devredilemeyen bir kullanım hakkı veririz. Kendi maçlarını paylaşabilirsin."]),
("Sorumluluk",["Kesinti ve hataları gidermek için makul çabayı gösteririz, kesintisiz çalışma sözü vermeyiz. Bu madde, tüketici olarak kanundan doğan haklarını sınırlamaz."]),
("Değişiklik ve kapanış",["Koşulları değiştirirsek uygulamada duyururuz. Önemli değişiklikleri en az 15 gün önceden bildiririz. Oyunu kapatırsak en az 60 gün önce haber verir, bu sürede jetonlarını kullanmana izin veririz."]),
("Uygulanacak hukuk",["Türk hukuku uygulanır. Tüketiciler, parasal sınırlara göre yerleşim yerlerindeki Tüketici Hakem Heyetine veya Tüketici Mahkemesine başvurabilir."])]),
("gizlilik","Gizlilik ve KVKK aydınlatma metni","Hangi verini neden tutuyoruz",[
("Veri sorumlusu",[f"6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) kapsamında veri sorumlusu {KIM}. Adres: {ADR}. E-posta: {EPO}.","Bu metin bilgilendirme içindir. Okuman için senden onay istemeyiz."]),
("İşlediğimiz veriler",["Hesap: kullanıcı adı, şifrenin geri çevrilemeyen özeti, kayıt tarihi. Google ile girersen Google'ın verdiği hesap kimliği ve e-posta.","Oyun: maçlar, hamleler, süreler, puanlar, jeton ve satın alınan görünümler, arkadaş listesi.","Sohbet: online maçta yazdığın mesajlar.","İşlem güvenliği: IP adresi, bağlantı zamanı, uygulama sürümü, hile denetimi kayıtları.","Satın alma: mağazanın verdiği sipariş numarası, ürün ve tarih. Kart bilgini görmeyiz ve saklamayız.","Rehberini, konumunu, kameranı ve mikrofonunu kullanmayız. Reklam için takip yapmayız."]),
("Amaç ve hukuki sebep",["Oyunu sunmak, hesabını cihazların arasında taşımak, satın aldığını vermek: sözleşmenin kurulması ve ifası (KVKK m.5/2-c).","Fatura, vergi ve erişim kayıtları: hukuki yükümlülük (m.5/2-ç).","Hileyi önlemek, güvenlik ve hata düzeltme: meşru menfaat (m.5/2-f).","Bildirim veya tanıtım iletisi göndermek istersek ayrıca açık rızanı isteriz. Vermemen oyunu etkilemez."]),
("Toplama yöntemi",["Verileri uygulama ve internet sitesi üzerinden, senin girdiğin bilgilerden ve oyunu kullanmandan otomatik yollarla toplarız."]),
("Kimlere aktarılır",["Sunucu ve veritabanı sağlayıcımız: [SAĞLAYICI ADI VE ÜLKESİ].","Google Play ve Apple App Store: satın almanın doğrulanması için.","Kanunen yetkili kurumlar: usulüne uygun talep gelirse.","Rakibin; oyundaki adını, puanını, hamlelerini ve sohbette yazdıklarını görür.","Verilerini satmayız."]),
("Yurt dışına aktarım",["Sağlayıcının sunucusu yurt dışındaysa aktarım KVKK m.9'daki güvencelerle yapılır. Kullanılan güvence: [STANDART SÖZLEŞME / YETERLİLİK KARARI / AKTARIM YOK]."]),
("Saklama süresi",["Hesap ve oyun verileri: hesabın açık kaldığı sürece. Silme isteğinden sonra en geç 30 gün içinde sileriz.","Sohbet: maçtan sonra 30 gün, şikâyet varsa inceleme bitene kadar.","Güvenlik kayıtları: 1 yıl.","Satın alma kayıtları: vergi mevzuatının öngördüğü süre boyunca."]),
("Hakların",[f"KVKK m.11 uyarınca verinin işlenip işlenmediğini öğrenebilir, bilgi isteyebilir, düzeltilmesini veya silinmesini isteyebilir, aktarıldığı yerleri öğrenebilir, otomatik analizle aleyhine çıkan sonuca itiraz edebilir ve zararının giderilmesini talep edebilirsin.",f"Başvurunu {EPO} adresine gönder. En geç 30 gün içinde ücretsiz yanıtlarız. Yanıtı yetersiz bulursan Kişisel Verileri Koruma Kuruluna şikâyette bulunabilirsin."]),
("Çocuklar",["18 yaşından küçük kullanıcıların verilerini en az düzeyde tutarız. Veli, çocuğunun hesabının silinmesini isteyebilir."]),
("Cihazda saklanan veriler",["Hesapsız oynarsan ayarların, puanın ve maçların yalnızca cihazında tutulur. Uygulamayı silersen bunlar da silinir."])]),
("satinalma","Satın alma, abonelik ve iade","Para kime gider, nasıl iptal edilir",[
("Satıcı",[f"İçeriği sağlayan: {KIM}, {ADR}, {EPO}. Ödemeyi Google Play veya App Store alır, kesintisinden sonra kalan tutarı bize aktarır."]),
("Ürünler",["Jeton paketleri: tek seferlik alınır, hesabına hemen eklenir.","Zemin Plus: aylık veya yıllık abonelik. İçeriği satın alma ekranında yazar.","Vergiler dahil son fiyat, ödeme öncesinde mağazanın ekranında gösterilir."]),
("Aboneliğin yenilenmesi",["Abonelik, dönem bitmeden en az 24 saat önce iptal edilmezse aynı süreyle ve o anki fiyatla kendiliğinden yenilenir. Fiyat artarsa mağaza sana önceden haber verir ve gerekirse onayını ister."]),
("İptal",["Google Play > Profil > Ödemeler ve abonelikler > Abonelikler bölümünden dilediğin an iptal edersin. İptal edince dönem sonuna kadar Plus kullanmaya devam edersin. Uygulamayı silmek aboneliği iptal etmez."]),
("Cayma hakkı ve iade",["Mesafeli satışlarda kural olarak 14 gün cayma hakkın vardır. Elektronik ortamda anında ifa edilen hizmetlerde ve anında teslim edilen dijital içerikte bu hak istisnaya tabidir. Jetonlar satın alma anında teslim edilir. Satın almadan önce bunu ayrıca belirtir ve onayını alırız.","Yanlışlıkla satın alma, teslim edilmeyen ürün veya teknik hata durumunda mağazanın iade sayfasından ya da bizden iade isteyebilirsin.","İade edilen jeton paketi hesabından düşülür."]),
("Küçüklerin satın alması",["18 yaşından küçükler velisinin onayıyla satın alır. Velilere, mağazada her satın alma için şifre istenmesini açmalarını öneririz."]),
("Uyuşmazlık",["Tüketici Hakem Heyetine veya Tüketici Mahkemesine başvurabilirsin."])]),
("silme","Hesabımı ve verilerimi sil","Hesabını kalıcı olarak kapat",[
("Uygulamadan",["Profil > Hesap > Hesabı sil yolunu izle. [SUNUCU AÇILINCA ETKİNLEŞECEK]"]),
("E-postayla",[f"{EPO} adresine kullanıcı adını yazarak silme isteği gönderebilirsin. Hesabın sana ait olduğunu doğruladıktan sonra en geç 30 gün içinde sileriz."]),
("Silinenler",["Kullanıcı adı, giriş bilgileri, puanlar, jetonlar, arkadaş listesi, sohbet ve maç geçmişi."]),
("Saklanması zorunlu olanlar",["Satın alma kayıtları, vergi mevzuatının öngördüğü süre boyunca saklanır. Rakibinin geçmişindeki maçlar \"Silinmiş oyuncu\" adıyla kalır."]),
("Abonelik",["Hesabı silmek mağazadaki aboneliği iptal etmez. Önce mağazadan iptal et."])]),
("kunye","Künye","Bu oyunu kim yaptı",[
("Zemin",[f"Tasarım, geliştirme ve yayın: {KIM}.",f"Adres: {ADR}",f"E-posta: {EPO}","[VARSA VERGİ DAİRESİ VE NUMARASI]"]),
("Kullanılan açık kaynak yazılımlar",["three.js (MIT), MQTT.js (MIT), Archivo yazı tipi (SIL Open Font License 1.1)."])])]
def sayfa(k,t,a,B):
    b=''.join(f'<h2>{html.escape(x)}</h2>'+(f'<p>{html.escape(y[0])}</p>' if len(y)==1 else '<ul>'+''.join(f'<li>{html.escape(z)}</li>' for z in y)+'</ul>') for x,y in B)
    nav=' '.join(f'<a href="{q[0]}.html">{html.escape(q[1])}</a>' for q in P if q[0]!=k)
    return f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Zemin, {html.escape(t)}</title><style>body{{margin:0;background:#1b1c1f;color:#e9e3d6;font:17px/1.6 system-ui,sans-serif}}main{{max-width:720px;margin:auto;padding:28px 20px 60px}}h1{{font-size:28px;line-height:1.2}}h2{{font-size:19px;margin:30px 0 6px;color:#f0c15a}}li{{margin:7px 0}}nav{{margin-top:44px;padding-top:18px;border-top:1px solid #44474d;display:grid;gap:10px}}a{{color:#8fc6e0}}.t{{background:#5a3d10;border-radius:12px;padding:11px 15px}}</style></head><body><main><p class="t">Taslak. Köşeli parantezli yerler doldurulmadan ve bir avukat okumadan yayımlanmaz.</p><h1>{html.escape(t)}</h1><p>Yürürlük: {TAR}</p>{b}<nav>{nav}<a href="./">Zemin</a></nav></main></body></html>'
def yaz(O):
    for q in P:open(f'{O}/{q[0]}.html','w').write(sayfa(*q))
    json.dump([dict(k=k,t=t,a=a,b=B) for k,t,a,B in P],open(O+'/yasal.json','w'),ensure_ascii=False)
if __name__=='__main__':yaz(sys.argv[1])

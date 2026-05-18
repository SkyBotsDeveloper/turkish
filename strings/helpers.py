HELP_1_PROMO = """
<b><u>Terfi / Yetki Alma</u></b>

- /promote [yanıt/@kullanıcı/id] - sınırlı yönetici yetkisi verir.
- /fullpromote [yanıt/@kullanıcı/id] - tam yönetici yetkisi verir.
- /demote [yanıt/@kullanıcı/id] - yönetici yetkisini kaldırır.
- /tempadmin [yanıt/@kullanıcı/id] [süre] - geçici yönetici yetkisi verir.
"""

HELP_1_PUNISH = """
<b><u>Ceza / Denetim</u></b>

- /ban [yanıt/@kullanıcı/id] - kullanıcıyı gruptan yasaklar.
- /unban [yanıt/@kullanıcı/id] - kullanıcının yasağını kaldırır.
- /kick [yanıt/@kullanıcı/id] - kullanıcıyı gruptan atar.
- /kickme - kendinizi gruptan attırır.
- /mute [yanıt/@kullanıcı/id] - kullanıcıyı susturur.
- /tmute [yanıt/@kullanıcı/id] [süre] - kullanıcıyı belirli süre susturur.
- /unmute [yanıt/@kullanıcı/id] - kullanıcının susturmasını kaldırır.
- /tban [yanıt/@kullanıcı/id] [süre] - kullanıcıyı belirli süre yasaklar.
- /sban [yanıt/@kullanıcı/id] - sessiz yasaklama yapar.
- /dban [yalnızca yanıt] - yanıtlanan mesajı siler ve göndereni yasaklar.
"""

HELP_2 = """
<b><u>Yönetici Kontrolleri</u></b>
Grup yöneticileri için temel sesli sohbet kontrolleri. Bağlı kanal varyantları, mevcut olduğunda aynı komutun <code>c</code> önekiyle kullanılır.

- /pause, /cpause - geçerli yayını duraklatır.
- /resume, /cresume - duraklatılan yayını devam ettirir.
- /skip, /cskip, /next, /cnext - geçerli parçayı atlar.
- /end - oynatmayı durdurur ve kuyruğu temizler.
- /player, /cplayer, /playing, /cplaying - oynatıcıyı veya şu an çalan bilgisini açar.
- /queue, /cqueue - kuyruktaki parçaları gösterir.
- /reload, /refresh, /admincache - yönetici önbelleğini yeniler.
- /reboot - bu sohbet için yardımcıyı ve geçerli sesli sohbet oturumunu sıfırlar.
"""

HELP_3 = """
<b><u>Yetkili Kullanıcılar</u></b>

- /auth [yanıt/@kullanıcı/id] - kullanıcıya yönetici oynatma kontrolleri için yetki verir.
- /unauth [yanıt/@kullanıcı/id] - kullanıcının yetkisini kaldırır.
- /authlist, /authusers - sohbetteki yetkili kullanıcıları listeler.
"""

HELP_4 = """
<b><u>Kara Liste - Sohbet</u></b> <i>(sudo)</i>

- /blchat, /blacklistchat [sohbet id] - sohbeti bot kullanımından kara listeye alır.
- /whitelistchat, /unblacklistchat, /unblchat [sohbet id] - sohbeti kara listeden çıkarır.
- /blchats, /blacklistedchats - kara listedeki sohbetleri listeler.
"""

HELP_5 = """
<b><u>Engelli Kullanıcılar</u></b> <i>(sudo)</i>

- /block [yanıt/@kullanıcı/id] - kullanıcıyı bottan engeller.
- /unblock [yanıt/@kullanıcı/id] - kullanıcının bot engelini kaldırır.
- /blocked, /blockedusers, /blusers - engelli kullanıcıları listeler.
"""

HELP_6 = """
<b><u>Kanalda Oynatma</u></b>
Bir gruba bağlı kanal varsa bu komutları kullanın.

- /channelplay [sohbet kullanıcı adı/id] veya /channelplay disable - kanalı bağlar ya da bağlantıyı kaldırır.
- /cplay, /cvplay - bağlı kanal modunda ses veya video oynatır.
- /cplayforce, /cvplayforce - bağlı kanal modunda zorla oynatır.
- /cqueue, /cplayer, /cplaying - bağlı kanal kuyruğunu veya oynatıcısını gösterir.
"""

HELP_7 = """
<b><u>Ek Araçlar</u></b>

- /tgm, /tgt, /telegraph - yanıtlanan medyayı Telegraph'a yükler.
- /tr - metni veya yanıtlanan mesajı çevirir.
- /short, /unshort - URL kısaltır veya kısaltılmış URL'yi açar.
- /speedtest, /spt - ağ hız testi çalıştırır.
- /webdl [url] - web sitesi kaynak/arşiv dosyasını indirir.
- /bug [metin veya yanıt] - sahibine hata raporu gönderir.
- /encrypt, /enc [yanıt] - yalnızca özel mesajda yanıtlanan içerik için rastgele kod üretir.
- /decrypt, /dec [kod] - tek kullanımlık kodu çözer, içeriği gönderir ve kayıtlı veriyi siler.
"""

HELP_8 = """
<b><u>Global Yasak</u></b> <i>(sudo)</i>

- /gban, /globalban [yanıt/@kullanıcı/id] - kullanıcıyı hizmet verilen sohbetlerde global olarak yasaklar.
- /ungban [yanıt/@kullanıcı/id] - global yasağı kaldırır.
- /gbannedusers, /gbanlist - global yasaklı kullanıcıları listeler.
"""

HELP_9 = """
<b><u>Toplu Yayın</u></b> <i>(sudo)</i>

- /broadcast [metin veya yanıt] - botun hizmet verdiği kullanıcı/sohbetlere mesaj yayınlar.
"""

HELP_10 = """
<b><u>Oyunlar</u></b>

- /dice, /dart, /basket, /jackpot, /ball, /football - Telegram zar oyunları.
- /truth - rastgele doğruluk sorusu getirir.
- /dare - rastgele cesaret görevi getirir.
"""

HELP_11 = """
<b><u>AI Sohbet</u></b>

- jarvis [istem] - jarvis tetikleyicisiyle asistanla sohbet eder.
- assis [istem] - AI sesli yanıt alır.
- /gpt, /claude, /bard, /gemini, /llama, /mistral - metin AI yanıtları verir.
- /geminivision - yanıtlanan görseli analiz eder.
- /chatgpt, /ai, /ask, /Master - alternatif metin AI komutlarıdır.
"""

HELP_12 = """
<b><u>Bilgi</u></b>

- /id - sohbet, kullanıcı veya yanıtlanan mesaj ID'lerini gösterir.
- /info, /userinfo, /whois - kullanıcı bilgilerini gösterir.
- /sg - kullanıcı geçmişi ayrıntılarını getirir.
- /groupdata - geçerli grup bilgilerini gösterir.
- /phone - telefon numarası ayrıntılarını sorgular.
"""

HELP_13 = """
<b><u>Görsel</u></b>

- /editimg - yanıtlanan görseli veya görsel albümünü istemle AI düzenler.
- /getdraw - istemden AI görseli üretir.
- /upscale - yanıtlanan görseli yükseltir.
- /rmbg - yanıtlanan görselin arka planını kaldırır.
- /waifu [etiket] - etikete göre waifu görseli getirir.
"""

HELP_14 = """
<b><u>Günlük / Bakım</u></b> <i>(sudo)</i>

- /logger [enable|disable] - canlı günlük kaydını açar veya kapatır.
- /maintenance [enable|disable] - bakım modunu açar veya kapatır.
- /logs, /getlog, /getlogs - geçerli günlükleri getirir.
- /update, /gitpull - en son upstream değişikliklerini çeker.
- /restart - bot sürecini yeniden başlatır.
"""

HELP_15 = """
<b><u>Döngü</u></b>

- /loop [enable|disable|sayı] - geçerli parçayı tekrarlar.
- /cloop [enable|disable|sayı] - aynı işlemi bağlı kanal oynatması için yapar.
"""

HELP_16 = """
<b><u>Grup Yönetimi</u></b>

- /pin, /unpin - mesaj sabitler veya sabitlemeyi kaldırır.
- /settitle - grup başlığını değiştirir.
- /setdiscription - grup açıklamasını değiştirir.
- /setphoto, /removephoto - grup fotoğrafı ayarlar veya kaldırır.
- /welcome [on|off] - karşılama mesajlarını açar veya kapatır.
- /admins, /staff - gruptaki yöneticileri listeler.
- /bots - gruptaki bot hesaplarını listeler.
- /zombies - silinmiş hesapları gruptan temizler.
- /imposter [on|off] - kullanıcı adı/ad değişikliği izleyicisini açar veya kapatır.
- /lang, /setlang, /language - sohbetin bot dilini değiştirir.
- /givelink - geçerli grubun davet bağlantısını dışa aktarır.
- /user - üye listesini CSV veya TXT olarak dışa aktarır.
"""

HELP_17 = """
<b><u>Eğlence</u></b>

- /couple, /love, /wish, /cute, /bored - sosyal eğlence komutları.
- /cutie, /horny, /hot, /sexy, /sad, /lesbian, /chill, /kill - yüzde tarzı eğlence puanları.
- Tepki GIF'leri: /hug, /kiss, /slap, /punch, /bite, /pat, /cuddle, /tickle, /poke, /wave, /highfive, /dance, /smile, /blush, /smug, /wink, /stare, /shrug, /happy, /baka, /feed, /nom, /yawn, /facepalm, /yeet, /think, /shoot, /peck, /nod, /nope, /sleep, /lurk.
"""

HELP_18 = """
<b><u>Toplu İşlemler</u></b>
Dikkatli kullanın.

- /deleteall - onaydan sonra geçerli gruptaki tüm mesajları temizler.
- /purge, /spurge - yanıtlanan mesajdan geçerli mesaja kadar toplu siler.
- /del - yanıtlanan mesajı hızlıca siler.
"""

HELP_19 = """
<b><u>Ping / İstatistik</u></b>

- /start - botu özel mesajda başlatır.
- /help - yardım menüsünü açar.
- /ping - bot gecikmesi ve çalışma süresi bilgisini gösterir.
- /stats, /gstats - bot istatistiklerini gösterir.
"""

HELP_20 = """
<b><u>Oynatma</u></b>

- /play, /vplay - sorgu, URL veya yanıtlanan medya ile ses/video oynatır.
- /playforce, /vplayforce - yeni parçayı hemen zorla başlatır.
- /autoplay, /cautoplay [on|off] - kuyruk bitince benzer şarkılarla devam eder.
- /settings, /setting - grup oynatma ayarlarını açar.
- /playmode, /mode - doğrudan/satır içi oynatma modunu değiştirir.
"""

HELP_21 = """
<b><u>Repo Bilgisi</u></b>

- /pypi [paket] - PyPI paket bilgisini getirir.
- /downloadrepo [github url] - depoyu zip olarak indirir.
"""

HELP_22 = """
<b><u>Arama</u></b>

- /anime [sorgu] - anime ayrıntılarını arar.
- /movie [sorgu] - film bilgilerini getirir.
- /news [konu] - güvenilir kaynaklardan konuyla ilgili son başlıkları gösterir.
- /domain [ad] - alan adını inceler.
- /ip [adres] - IP bilgilerini inceler.
- /mongochk [mongo url] - MongoDB URI'sini kontrol eder.
- /weather [konum] - bir yerin hava durumunu gösterir.
- /population [ülke kodu] - ülke nüfus bilgisini getirir.
"""

HELP_23 = """
<b><u>İleri/Geri Sarma</u></b>

- /seek, /cseek [saniye] - geçerli yayında ileri sarar.
- /seekback, /cseekback [saniye] - geçerli yayında geri sarar.
"""

HELP_24 = """
<b><u>Karıştırma</u></b>

- /shuffle, /cshuffle - kuyruğu karıştırır.
- /queue, /cqueue - karıştırmadan sonra kuyruğu gösterir.
"""

HELP_25 = """
<b><u>İndirme</u></b>

- /song [başlık/url] - YouTube'dan şarkı indirir.
- /spotify [spotify parça bağlantısı] - parça başlığını alır ve şarkıyı ses olarak gönderir.
- /apple [apple music parça bağlantısı] - parça başlığını alır ve şarkıyı ses olarak gönderir.
- /lyrics [başlık veya söz satırı] - eşleşen şarkıları arar, ardından düğmeyle tam sözleri getirir.
- /insta, /ig [instagram url] - Instagram medyası indirir.
- /youtube, /yt [youtube url] - YouTube medyasını sesli indirir.
- /facebook, /fb [facebook url] - Facebook medyası indirir.
- /x, /twitter [gönderi url] - X/Twitter gönderi medyası indirir.
- /snap, /snapchat [snapchat url] - Snapchat medyası indirir.
- /tiktok, /tt [tiktok url] - TikTok medyası indirir.
- /remove [audio|video] - yanıtlanan medyadan ses veya videoyu kaldırır.
"""

HELP_26 = """
<b><u>Hız</u></b>

- /speed, /slow, /playback [değer] - oynatma hızını değiştirir.
- /cspeed, /cslow, /cplayback [değer] - aynı kontrolleri bağlı kanal oynatması için kullanır.
"""

HELP_27 = """
<b><u>Sticker</u></b>

- /mmf - yanıtlanan medyayı meme tarzı stickera çevirir.
- /tiny - yanıtlanan stickerı küçültür.
- /kang - yanıtlanan stickerı/görseli paketinize ekler.
- /packkang - tam sticker paketini öğe öğe kopyalar.
- /stickerid, /stid - yanıtlanan stickerın ID'lerini gösterir.
- /st - dosya ID'siyle sticker gönderir.
- /stdl - yanıtlanan stickerı indirir.
- /meme - meme görseli üretir.
"""

HELP_28 = """
<b><u>Herkesi Etiketle</u></b>

- /utag, /all, /mention [metin] - özel metinle veya yanıtlanan mesajla herkesi etiketler.
- /cancel, /ustop - utag etiketleme akışını durdurur.
- /tagall - rastgele eğlenceli herkesi etiketleme modu.
- /tagoff, /tagstop - rastgele herkesi etiketleme modunu durdurur.
- /gmtag, /gmstop - günaydın etiketi modu ve durdurma.
- /gntag, /gnstop - iyi geceler etiketi modu ve durdurma.
- /hitag, /histop - Hindi alıntı etiketi modu ve durdurma.
- /lifetag, /lifestop - İngilizce alıntı etiketi modu ve durdurma.
- /shayari, /shayarioff - shayari etiketi modu ve durdurma.
"""

HELP_29 = """
<b><u>Metin Düzenleme</u></b>

- /font, /fonts - metni yazı tipi düğmeleriyle biçimlendirir.
- /figlet - figlet tarzı metin üretir.
- /encode, /decode - metni hex'e ve hex'ten metne dönüştürür.
- /genpassword, /genpw - parola üretir.
- /write - metni defter yazısı tarzında oluşturur.
- /day - tarihi haftanın gününe çevirir.
- /qr - QR kod üretir.
- /q - yanıtlanan mesajlardan alıntı stickerı oluşturur.
"""

HELP_30 = """
<b><u>Video Üretme</u></b>

- /genvid [istem] - metinden kısa AI videosu üretir.
- Bir görsele /genvid [hareket istemi] ile yanıt verin - o görseli canlandırır.
- Bot yapılandırılmış video servisleri arasında otomatik yeniden dener.
"""

HELP_31 = """
<b><u>Ses</u></b>

- /vcinfo, /vcmembers - geçerli sesli sohbet katılımcılarını gösterir.
- /activevc, /activevoice, /vc - aktif sesli sohbetleri listeler.
- /activev, /activevideo, /avc - aktif görüntülü sohbetleri listeler.
- /ac, /av - aktif ses/görüntülü sohbet sayılarını gösterir.
- /vcnotify [on|off] - biri sesli sohbete katılınca gruba uyarı gönderir.
- /voices [metin] - yönlendirmeli TTS ses seçicisini açar.
- /tts [ses] [metin] - doğrudan metinden sese dönüştürür.
- /voiceall - tam ses modeli listesini dışa aktarır.
- /autoend [enable|disable] - sesli sohbet boş olduğunda otomatik çıkışı açar/kapatır.
- /botschk - izlenen bot hesapları için sahip kontrolü yapar.
"""

HELP_32 = """
<b><u>Yardımcı</u></b>

- /assistantjoin, /userbotjoin - yardımcı hesabı sohbete davet eder.
- /userbotleave - yardımcıyı geçerli sohbetten çıkarır.
- /link, /invitelink [grup id] - başka bir grup için davet/ayrıntı dışa aktarır.
- /leavegroup - botun geçerli gruptan çıkmasını sağlar.
"""

HELP_33 = """
<b><u>Sudo / Sahip</u></b>

- /sudolist, /listsudo, /sudoers - geçerli sudo kullanıcılarını gösterir.
- /addsudo [yanıt/@kullanıcı/id] - sudo kullanıcısı ekler.
- /delsudo, /rmsudo [yanıt/@kullanıcı/id] - sudo kullanıcısını kaldırır.
- /delallsudo - sahip dışındaki tüm sudo kullanıcılarını kaldırır.
- /post - yanıtlanan mesajı yapılandırılmış dump/log sohbetine kopyalar.
- /leaveall - yalnızca geliştirici: yardımcının tüm sohbetlerden çıkmasını sağlar.
"""

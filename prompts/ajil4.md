# Ажил 4 — Synthetic өгөгдөл

- AI туслах: Web ChatGPT
- Сонгосон загвар: 6.2 Sol High
- Огноо: 2026-12-18
- Хавсралтаар бэлтгэсэн файл: ajil4-data-requirements.md

## AI-д өгөхөөр бэлтгэсэн шаардлага

# Лаборатори 14 — Ажил 4. Synthetic өгөгдөл

- CSV толгой мөр: `name,email,age,country,role`
- Толгой мөрөөс гадна 20 өгөгдлийн мөр үүсгэнэ.
- Бүх хэрэглэгчийн мэдээлэл бүрэн зохиомол, бодит хүний PII агуулаагүй байна.
- И-мэйл давхардалгүй, `example.com`, `example.org`, `example.net` зэрэг жишээ домэйн ашиглана.
- Нас нь бүхэл тоо бөгөөд `0 < age < 120` нөхцөлийг хангана.
- Аль ч талбар хоосон байхгүй.

## Бэлтгэсэн prompt

```text
Хавсаргасан шаардлагын дагуу 20 мөр бүрэн зохиомол
хэрэглэгчийн өгөгдөл CSV форматаар үүсгэ.

Бодит хүний PII агуулаагүй өгөгдөл ашигла.
name,email,age,country,role гэсэн толгой мөрийг баримтал.

Хариултаа нэг CSV кодын блокт бүтнээр нь өг.
```

## AI-ийн хариулт

Оюутнаас дамжуулсан Web ChatGPT-ийн CSV өгөгдлийг эх агуулгаар нь хадгалав.

```csv
name,email,age,country,role
Avelin Morrow,avelin.morrow@example.com,24,Mongolia,user
Zerina Vale,zerina.vale@example.org,31,Canada,admin
Lioren Ashford,lioren.ashford@example.net,19,Australia,user
Mirella Norwick,mirella.norwick@example.com,28,Germany,editor
Kaelen Westmere,kaelen.westmere@example.org,42,Japan,moderator
Elvara Briston,elvara.briston@example.net,35,France,user
Taviren Solmere,taviren.solmere@example.com,22,South Korea,user
Norelia Fendale,norelia.fendale@example.org,47,United Kingdom,admin
Darevon Crestley,darevon.crestley@example.net,33,United States,editor
Selvina Brookmere,selvina.brookmere@example.com,26,Sweden,user
Orenis Halwick,orenis.halwick@example.org,54,Norway,moderator
Velmira Alderwyn,velmira.alderwyn@example.net,18,Finland,user
Calven Thornmere,calven.thornmere@example.com,39,Netherlands,editor
Ardelia Mooncrest,ardelia.mooncrest@example.org,29,Italy,user
Nerivan Oakmere,nerivan.oakmere@example.net,61,Spain,admin
Zavella Rainford,zavella.rainford@example.com,45,Singapore,moderator
Torvian Glenwick,torvian.glenwick@example.org,37,New Zealand,user
Meloria Stonevale,meloria.stonevale@example.net,52,Switzerland,editor
Ravelyn Brightmere,ravelyn.brightmere@example.com,23,India,user
Fendris Silverwyn,fendris.silverwyn@example.org,67,Brazil,user
```

## WSL дээр шалгасан үр дүн

`check_data.py` скриптийг Codex-ийн тусламжтай хэрэгжүүлж, мөрийн тоо, email давхардал, email формат, насны муж болон хоосон талбарыг шалгасан. Санаатай найман асуудалтай `users-bad.csv` дээр бүх асуудал илэрсэн. Эхний AI өгөгдөл 20 мөртэй, шалгалтаар 0 асуудалтай гарсан тул prompt-ын дахин сайжруулалт шаардлагагүй байв.

- [check-bad.txt](../results/check-bad.txt) — 19 өгөгдлийн мөр, 8 асуудал.
- [check-v1.txt](../results/check-v1.txt) — 20 өгөгдлийн мөр, 0 асуудал.

# Ажил 3 — Self-healing болон семантик локатор

- AI туслах: Web ChatGPT
- Загвар: 6.2 Sol High
- Огноо: 2026-12-18
- Хавсралт: demo-v2.html

## Хавсаргасан DOM

```html
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>
```

## Илгээсэн prompt

```text
Playwright-ийн хуучин тест demo-v1.html дээр await page.locator('#loginBtn').click() командаар амжилттай ажилласан. demo-v2.html дээр ижил тестийг ажиллуулахад TimeoutError: locator.click: Timeout 10000ms exceeded. Call log: waiting for locator('#loginBtn') гэсэн алдаа гарсан.

Хавсаргасан demo-v2.html файлын DOM-ыг судалж, эвдэрсэн #loginBtn локаторын оронд өөрчлөгдсөн "Нэвтрэх" товчийг олох нэг шинэ CSS локатор санал болго (self-healing туршилт). Playwright-ийн page.locator(...) ашигласан жишээ код, тухайн элемент мөн болохыг DOM-оос хэрхэн тогтоосон болон итгэлцлийн үндэслэлээ тайлбарла. Локатор давхцах эрсдэл байгаа эсэхийг дурд. HTML болон хуучин тестийг өөрчлөх шаардлагагүй. Хариултыг монгол хэлээр өг.
```

## AI-ийн түүхий хариулт

## **1. Санал болгож буй шинэ CSS локатор**

Хавсаргасан `demo-v2.html` файлын DOM бүтцийг шалгахад дараах CSS локаторыг ашиглах нь тохиромжтой байна.

```
form.auth-form button[type="submit"]
```

**Playwright тестийн жишээ:**

```
await page.locator('form.auth-form button[type="submit"]').click();
```

## **2. DOM шинжилгээ**

`demo-v2.html` файлын 7–11-р мөрөнд нэвтрэх форм дараах бүтэцтэй байна.

```
<form class="auth-form">
    <div class="field">
        <input name="user_email" type="email" placeholder="И-мэйл хаяг">
    </div>
    <div class="field">
        <input name="user_password" type="password" placeholder="Нууц үг">
    </div>
    <button class="btn btn-primary" type="submit">Нэвтрэх</button>
</form>
```

Тухайн товч мөн болохыг дараах шинжүүдээр тогтоосон.

| DOM шинж          | Тайлбар                       |
| ----------------- | ----------------------------- |
| `form.auth-form`  | Нэвтрэх формын үндсэн элемент |
| `button`          | Товчны HTML төрөл             |
| `type="submit"`   | Формыг илгээх зориулалттай    |
| `Нэвтрэх`         | Товчны харагдах текст         |
| `btn btn-primary` | Товчны CSS классууд           |

Шинэ хувилбарт `id="loginBtn"` атрибут байхгүй болсон нь хуучин локаторын `TimeoutError` алдааны шалтгаан юм.

## **3. Итгэлцлийн үндэслэл**

**Итгэлцлийн түвшин**

Маш өндөр

Хуучин локаторын тохирох элемент

## **0**

Шинэ локаторын тохирох элемент

## **1**

- Товч нь и-мэйл болон нууц үгийн талбар бүхий нэвтрэх форм дотор байрладаг.
- Товчны текст болон `submit` төрөл нь нэвтрэх үйлдэлтэй нийцэж байна.
- Шинэ локатор нь HTML-ийн одоогийн бүтцэд яг нэг элементтэй тохирч байна.
- Загварын `btn-primary` классаас хамаарахгүй тул дизайны зарим өөрчлөлтөд илүү тэсвэртэй.

## **4. Локатор давхцах эрсдэл**

Одоогийн DOM-д давхцах эрсдэл байхгүй. Харин ирээдүйд `auth-form` класс бүхий формд өөр `submit` товч нэмэгдсэн тохиолдолд олон элементтэй тохирох эрсдэл үүсэж болно.

## **5. Дүгнэлт**

Энэхүү self-healing шийдэл нь эвдэрсэн ID-д суурилсан локаторыг элементийн бүтэц, зориулалтад суурилсан CSS локатороор орлуулж байна.

Шинэ локаторын тохирлыг HTML бүтцээс шалгаж баталгаажуулсан бөгөөд Playwright дээр бодитоор товших тест ажиллуулаагүй. HTML файл болон хуучин тестэд ямар нэгэн өөрчлөлт оруулаагүй.

## WSL дээрх шалгалт

| Туршилт | Үр дүн | Лог |
| --- | --- | --- |
| Хуучин ID, v1 | 1 passed | [pw-v1.txt](../results/pw-v1.txt) |
| Хуучин ID, v2 | 1 failed, TimeoutError | [pw-v2-broken.txt](../results/pw-v2-broken.txt) |
| AI-ийн CSS локатор, v2 | 1 passed | [pw-v2-healed.txt](../results/pw-v2-healed.txt) |
| Семантик локатор, v1 | 1 passed | [pw-semantic-v1.txt](../results/pw-semantic-v1.txt) |
| Семантик локатор, v2 | 1 passed | [pw-semantic-v2.txt](../results/pw-semantic-v2.txt) |
| Үндсэн тестийн багц | 3 passed | [pw-final.txt](../results/pw-final.txt) |

## Харьцуулалт

v1 дээр `#loginBtn` ажиллаж байсан боловч v2-д ID устсан учраас 10 секунд хүлээгээд TimeoutError гарсан. AI-ийн санал болгосон `form.auth-form button[type="submit"]` нь v2-ийн нэвтрэх форм доторх нэг товчтой тохирч, текст болон товших үйлдэл нь шалгалтаар батлагдсан. Self-healing аргаар аль хэдийн эвдэрсэн локаторыг DOM-д үндэслэн нөхөн засварлаж болно. Семантик `getByRole('button', { name: 'Нэвтрэх' })` локатор нь товчны ID, CSS класс солигдсон ч хоёр хувилбарт хоёуланд нь ажилласан. Дахин өөрчлөгдөх UI-д семантик локатор сонгосноор засвар хийх давтамж багасах боломжтой учраас урьдчилан сэргийлэх аргыг илүүд үзэж байна.

WSL дээр Node.js v22.24.0, Playwright 1.62.1 ашигласан.

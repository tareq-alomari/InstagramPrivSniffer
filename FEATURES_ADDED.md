# ✨ الميزات الجديدة المضافة

## 📅 التاريخ: 2026-02-23

---

## 🎯 الميزات المضافة:

### 1️⃣ جمع معلومات الحساب التفصيلية (`-i`)

**الوصف:** جمع معلومات شاملة عن أي حساب Instagram

**الاستخدام:**
```bash
python main.py -i USERNAME
```

**المعلومات المجموعة:**
- ✅ اسم المستخدم (@username)
- ✅ الاسم الكامل
- ✅ البايو (Biography)
- ✅ نوع الحساب (خاص/عام/موثق/تجاري)
- ✅ عدد المتابعين
- ✅ عدد المتابَعين
- ✅ عدد المنشورات
- ✅ الموقع الإلكتروني (إن وُجد)
- ✅ رابط الصورة الشخصية (HD)
- ✅ معرف المستخدم (User ID)
- ✅ التصنيف (للحسابات التجارية)

**مثال:**
```bash
python main.py -i b.f.f.b.l.y
```

**الملف:** `core/accountInfoFetcher.py`

---

### 2️⃣ البحث في الأرشيفات (`-a`)

**الوصف:** البحث عن نسخ محفوظة من الحساب في Wayback Machine و Google

**الاستخدام:**
```bash
python main.py -a USERNAME
```

**الميزات:**
- ✅ البحث في Wayback Machine عن نسخ محفوظة
- ✅ عرض عدد النسخ المحفوظة حسب السنة
- ✅ عرض روابط آخر 5 نسخ محفوظة
- ✅ توليد استعلامات Google متقدمة للبحث
- ✅ 6 استعلامات بحث مختلفة:
  - `site:instagram.com/username`
  - `site:instagram.com "username"`
  - `"username" instagram`
  - `cache:instagram.com/username`
  - `site:instagram.com/username inurl:p`
  - `site:instagram.com/username inurl:reel`

**مثال:**
```bash
python main.py -a cristiano
```

**الملف:** `core/archiveSearcher.py`

---

### 3️⃣ البحث OSINT عبر المنصات (`-o`)

**الوصف:** البحث عن نفس اسم المستخدم في 15 منصة مختلفة

**الاستخدام:**
```bash
python main.py -o USERNAME
```

**المنصات المدعومة:**
1. Instagram
2. Twitter/X
3. Facebook
4. TikTok
5. LinkedIn
6. GitHub
7. YouTube
8. Reddit
9. Pinterest
10. Snapchat
11. Telegram
12. Medium
13. Twitch
14. Discord
15. Tumblr

**الميزات:**
- ✅ فحص تلقائي لوجود الحساب في كل منصة
- ✅ عرض الحالة (موجود ✓ / غير موجود ✗ / يحتاج فحص يدوي ?)
- ✅ عرض الروابط المباشرة
- ✅ ملخص بعدد الحسابات الموجودة
- ✅ معلومات عن استخدام أداة Sherlock

**مثال:**
```bash
python main.py -o cristiano
```

**الملف:** `core/osintSearcher.py`

---

## 📊 ملخص الأوامر المتاحة:

| الأمر | الوصف | مثال |
|------|------|------|
| `-n` | جلب المنشورات المتعاونة | `python main.py -n username` |
| `-d` | تحميل منشور | `python main.py -d POST_URL` |
| `-i` | جمع معلومات الحساب | `python main.py -i username` |
| `-a` | البحث في الأرشيفات | `python main.py -a username` |
| `-o` | البحث OSINT عبر المنصات | `python main.py -o username` |
| `-h` | عرض المساعدة | `python main.py -h` |
| `--version` | عرض الإصدار | `python main.py --version` |

---

## 🔧 التعديلات على الملفات:

### ملفات جديدة:
1. ✅ `core/accountInfoFetcher.py` - جمع معلومات الحساب
2. ✅ `core/archiveSearcher.py` - البحث في الأرشيفات
3. ✅ `core/osintSearcher.py` - البحث OSINT
4. ✅ `DEVELOPMENT_IDEAS.md` - أفكار التطوير المستقبلية
5. ✅ `FEATURES_ADDED.md` - هذا الملف

### ملفات معدلة:
1. ✅ `main.py` - إضافة استدعاء الميزات الجديدة
2. ✅ `utils/parser.py` - إضافة الخيارات الجديدة
3. ✅ `utils/colorPrinter.py` - إضافة ألوان جديدة

---

## 🎨 تحسينات الواجهة:

- ✅ عرض منسق للمعلومات مع جداول
- ✅ ألوان مميزة لكل نوع معلومة
- ✅ Timestamps لكل عملية
- ✅ رسائل واضحة للحالات المختلفة
- ✅ معالجة الأخطاء بشكل أفضل

---

## 📈 الإحصائيات:

- **عدد الميزات الجديدة:** 3
- **عدد الملفات الجديدة:** 5
- **عدد الملفات المعدلة:** 3
- **عدد المنصات المدعومة في OSINT:** 15
- **عدد استعلامات Google:** 6
- **عدد المعلومات المجموعة:** 11+

---

## 🚀 الاستخدام الموصى به:

### سيناريو 1: تحليل حساب شامل
```bash
# 1. جمع المعلومات الأساسية
python main.py -i username

# 2. البحث عن المنشورات المتعاونة
python main.py -n username

# 3. البحث في الأرشيفات
python main.py -a username

# 4. البحث عبر المنصات
python main.py -o username
```

### سيناريو 2: OSINT سريع
```bash
# بحث شامل في منصة واحدة
python main.py -o username
```

### سيناريو 3: استرجاع محتوى قديم
```bash
# البحث في الأرشيفات
python main.py -a username
```

---

## ⚠️ ملاحظات مهمة:

1. **الخصوصية:** جميع الميزات تحترم خصوصية المستخدمين وتجمع فقط المعلومات العامة المتاحة
2. **Rate Limiting:** قد تواجه قيود من Instagram عند الاستخدام المكثف
3. **الاتصال بالإنترنت:** جميع الميزات تحتاج اتصال إنترنت نشط
4. **Timeout:** بعض المنصات قد تستغرق وقتاً في الاستجابة

---

## 🔮 التطويرات المستقبلية:

راجع ملف `DEVELOPMENT_IDEAS.md` للاطلاع على:
- 100+ ميزة مقترحة
- خطة التطوير على 3 مراحل
- التقنيات المقترحة
- معايير الجودة

---

## 📝 الترخيص:

جميع الميزات الجديدة مرخصة تحت نفس ترخيص المشروع الأصلي (MIT License)

---

## 👨‍💻 المطور:

تم تطوير هذه الميزات بواسطة: Kiro AI Assistant
التاريخ: 2026-02-23
الإصدار: 2.4.3+

---

## 🙏 شكر خاص:

- المطور الأصلي: [@obitouka](https://github.com/obitouka)
- المشروع الأصلي: [InstagramPrivSniffer](https://github.com/obitouka/InstagramPrivSniffer)

---

**للأسئلة والاقتراحات، يرجى فتح Issue في المشروع الأصلي.**

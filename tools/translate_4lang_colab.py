import argparse
import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path

PROJECTS = {
    "peerzulfiqar": {
        "name": "Maktaba Khutbaat-e-Faqeer (PeerZulfiqarSB)",
        "repo": "https://github.com/yasinULLAH/PeerZulfiqarSB",
        "raw_base": "https://raw.githubusercontent.com/yasinULLAH/PeerZulfiqarSB/main/maktaba",
        "pages_base": "https://yasinullah.github.io/PeerZulfiqarSB/maktaba",
        "drive_folder": "Maktaba PeerZulfiqarSB - 4-Language Matan Progress",
        "zip_prefix": "peerzulfiqarsb_matan_4lang",
        "author_urdu": "حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ",
        "author_english": "Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)",
        "author_arabic": "حضرة مولانا بير ذو الفقار أحمد النقشبندي رحمه الله تعالى",
        "author_roman_urdu": "Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi Rahmatullahi Alayh",
        "lang_overrides": {"love-for-allah": "en"},
        "author_name_patterns": [
            r"(?:peer|pir)\s+zulfiqar(?:\s+ahmad)?(?:\s+naqshbandi)?",
            r"پیر\s+ذوالفقار(?:\s+احمد)?(?:\s+نقشبندی)?",
            r"بير\s+ذو\s*الفقار(?:\s+أحمد)?(?:\s+النقشبندي)?",
        ],
    },
    "mufti": {
        "name": "Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib (muftiSB)",
        "repo": "https://github.com/yasinULLAH/muftiSB",
        "raw_base": "https://raw.githubusercontent.com/yasinULLAH/muftiSB/main/maktaba",
        "pages_base": "https://yasinullah.github.io/muftiSB/maktaba",
        "drive_folder": "Maktaba MuftiSB - 4-Language Matan Progress",
        "zip_prefix": "muftisb_matan_4lang",
        "author_urdu": "مفتی سید مختار الدین شاہ صاحب رحمۃ اللہ علیہ",
        "author_english": "Mufti Syed Mukhtaruddin Shah (Rahmatullahi Alayh)",
        "author_arabic": "فضيلة المفتي السيد مختار الدين شاه رحمه الله تعالى",
        "author_roman_urdu": "Mufti Syed Mukhtaruddin Shah Rahmatullahi Alayh",
        "lang_overrides": {},
        "author_name_patterns": [
            r"mukhtar[\s\-]*ud[\s\-]*din(?:\s+shah)?(?:\s+sahib)?",
            r"مختار\s*الدین(?:\s+شاہ)?(?:\s+صاحب)?",
            r"مختار\s+الدين(?:\s+شاه)?",
        ],
    },
}

LANG_CODES = {
    "ur": "urd_Arab",
    "en": "eng_Latn",
    "ar": "arb_Arab",
}

TASHKEEL_RE = re.compile(r"[\u064B-\u065F\u0670\u06D6-\u06ED]")
ARABIC_LETTER_RE = re.compile(r"[\u0621-\u064A\u066E-\u06D3]")
URDU_ONLY_RE = re.compile(r"[ٹڈڑںےۓہھچپژگک]")
BRACKET_AR_RE = re.compile(r"(﴿[^﴾]{2,1200}﴾)")
SENT_SPLIT_UR_RE = re.compile(r"(?<=[۔؟!])(?:\s+|$)")
SENT_SPLIT_EN_RE = re.compile(r"(?<=[.?!])(?:\s+|$)")
DEVANAGARI_RE = re.compile(r"[\u0900-\u097F]")
LIVING_HONORIFIC_EN = re.compile(
    r"\b(?:damat\s+barakatuhum|maddazilluhu(?:\s+al[\-\s]?aali)?|mad\s+zilluhu|hafizahullah|\(\s*db\s*\))\b",
    re.IGNORECASE,
)
LIVING_HONORIFIC_UR = re.compile(
    r"(?:دامت\s+برکاتہم(?:\s+العالیہ)?|مد\s*ظلہ(?:\s+العالی)?|مدظلہ(?:\s+العالی)?|حفظہ\s+اللہ)"
)
LIVING_HONORIFIC_AR = re.compile(
    r"(?:دامت\s+بركاتهم|مد\s*ظله(?:\s+العالي)?|حفظه\s+الله)"
)

URDU_WORD_MAP = {
    "اللہ": "Allah",
    "تعالیٰ": "Ta'ala",
    "تعالی": "Ta'ala",
    "خدا": "Khuda",
    "قرآن": "Qur'an",
    "قران": "Qur'an",
    "مجید": "Majeed",
    "کریم": "Kareem",
    "پاک": "Pak",
    "حدیث": "Hadith",
    "احادیث": "Ahadith",
    "شریف": "Sharif",
    "نبی": "Nabi",
    "رسول": "Rasool",
    "محمد": "Muhammad",
    "احمد": "Ahmad",
    "مصطفیٰ": "Mustafa",
    "صحابہ": "Sahaba",
    "کرام": "Kiram",
    "صحابی": "Sahabi",
    "اولیاء": "Awliya",
    "علماء": "Ulama",
    "عالم": "Aalim",
    "حضرت": "Hazrat",
    "مولانا": "Maulana",
    "مفتی": "Mufti",
    "شیخ": "Shaykh",
    "پیر": "Peer",
    "سید": "Syed",
    "امام": "Imam",
    "اسلام": "Islam",
    "مسلمان": "Musalman",
    "مسلمانوں": "Musalmanon",
    "مومن": "Momin",
    "مومنین": "Momineen",
    "ایمان": "Iman",
    "توحید": "Tawheed",
    "شرک": "Shirk",
    "سنت": "Sunnah",
    "فرض": "Farz",
    "واجب": "Wajib",
    "حلال": "Halal",
    "حرام": "Haram",
    "گناہ": "Gunah",
    "گناہوں": "Gunahon",
    "ثواب": "Sawab",
    "توبہ": "Tauba",
    "تقویٰ": "Taqwa",
    "تقوی": "Taqwa",
    "نماز": "Namaz",
    "روزہ": "Roza",
    "زکوٰۃ": "Zakat",
    "زکوۃ": "Zakat",
    "حج": "Hajj",
    "عمرہ": "Umrah",
    "دعا": "Dua",
    "دعائیں": "Duain",
    "ذکر": "Zikr",
    "تصوف": "Tasawwuf",
    "سلوک": "Sulook",
    "اصلاح": "Islah",
    "نفس": "Nafs",
    "شیطان": "Shaitan",
    "دنیا": "Dunya",
    "آخرت": "Akhirat",
    "جنت": "Jannat",
    "جہنم": "Jahannam",
    "قبر": "Qabr",
    "موت": "Maut",
    "زندگی": "Zindagi",
    "دل": "Dil",
    "قلب": "Qalb",
    "روح": "Rooh",
    "محبت": "Mohabbat",
    "عشق": "Ishq",
    "نسبت": "Nisbat",
    "ادب": "Adab",
    "حیا": "Haya",
    "شرم": "Sharm",
    "نکاح": "Nikah",
    "طلاق": "Talaq",
    "مسئلہ": "Mas'ala",
    "مسائل": "Masail",
    "فائدہ": "Faida",
    "حکم": "Hukm",
    "احکام": "Ahkam",
    "علم": "Ilm",
    "عمل": "Amal",
    "اعمال": "A'mal",
    "نیک": "Nek",
    "نیکی": "Neki",
    "صبر": "Sabr",
    "شکر": "Shukr",
    "اخلاق": "Akhlaq",
    "والدین": "Walidain",
    "اولاد": "Aulad",
    "بچوں": "Bachon",
    "عورت": "Aurat",
    "خواتین": "Khawateen",
    "مرد": "Mard",
    "کتاب": "Kitab",
    "جلد": "Jild",
    "صفحہ": "Safha",
    "باب": "Baab",
    "فصل": "Fasl",
    "پیش": "Pesh",
    "لفظ": "Lafz",
    "مقدمہ": "Muqaddima",
    "خلاصہ": "Khulasa",
    "واقعہ": "Waqia",
    "واقعات": "Waqiaat",
    "خطبات": "Khutbaat",
    "مجالس": "Majalis",
    "فقیر": "Faqeer",
    "ذوالفقار": "Zulfiqar",
    "نقشبندی": "Naqshbandi",
    "مختار": "Mukhtar",
    "الدین": "ud-Din",
    "دیوبند": "Deoband",
    "شاہ": "Shah",
    "صاحب": "Sahib",
    "میں": "mein",
    "ہے": "hai",
    "ہیں": "hain",
    "ہو": "ho",
    "ہوا": "hua",
    "ہوئی": "hui",
    "ہوئے": "hue",
    "ہوتے": "hote",
    "ہوتا": "hota",
    "ہوتی": "hoti",
    "تھا": "tha",
    "تھی": "thi",
    "تھے": "thay",
    "کا": "ka",
    "کی": "ki",
    "کے": "ke",
    "کو": "ko",
    "سے": "se",
    "پر": "par",
    "نے": "ne",
    "اور": "aur",
    "یا": "ya",
    "کہ": "keh",
    "تو": "to",
    "بھی": "bhi",
    "نہیں": "nahi",
    "نہ": "na",
    "یہ": "yeh",
    "وہ": "woh",
    "اس": "is",
    "ان": "un",
    "جو": "jo",
    "جب": "jab",
    "تب": "tab",
    "پھر": "phir",
    "اب": "ab",
    "آج": "aaj",
    "کل": "kal",
    "سب": "sab",
    "کچھ": "kuch",
    "کوئی": "koi",
    "ہر": "har",
    "ایک": "aik",
    "دو": "do",
    "تین": "teen",
    "چار": "char",
    "پانچ": "paanch",
    "بہت": "bohat",
    "زیادہ": "ziyada",
    "کم": "kam",
    "ساتھ": "saath",
    "لیے": "liye",
    "لئے": "liye",
    "کیونکہ": "kyunke",
    "اگر": "agar",
    "مگر": "magar",
    "لیکن": "lekin",
    "بلکہ": "balkeh",
    "تاکہ": "takeh",
    "جبکہ": "jabkeh",
    "چاہیے": "chahiye",
    "چاہئے": "chahiye",
    "کرتے": "karte",
    "کرتا": "karta",
    "کرتی": "karti",
    "کرنے": "karne",
    "کرنا": "karna",
    "کر": "kar",
    "کیا": "kya",
    "فرمایا": "farmaya",
    "فرماتا": "farmata",
    "فرماتی": "farmati",
    "فرماتے": "farmate",
    "فرمائی": "farmai",
    "فرمائے": "farmaye",
    "فرمان": "farman",
    "روشنی": "roshni",
    "عظیم": "azeem",
    "نعمت": "ne'mat",
    "نعمتیں": "ne'matein",
    "جنتی": "jannati",
    "جہنمی": "jahannami",
    "معاملہ": "mu'amala",
    "معاملات": "mu'amalat",
    "عبادات": "ibadaat",
    "کیجیے": "kijiye",
    "لیجیے": "lijiye",
    "دیجیے": "dijiye",
    "آتا": "aata",
    "آتی": "aati",
    "آتے": "aate",
    "آیا": "aaya",
    "آئی": "aayi",
    "آئے": "aaye",
    "دیکھا": "dekha",
    "دیکھ": "dekh",
    "دیکھتے": "dekhte",
    "سمجھ": "samajh",
    "سمجھتے": "samajhte",
    "پڑھ": "parh",
    "پڑھنے": "parhne",
    "لکھ": "likh",
    "لکھا": "likha",
    "سنا": "suna",
    "سنتے": "sunte",
    "رکھ": "rakh",
    "رکھتے": "rakhte",
    "رکھنا": "rakhna",
    "ملتا": "milta",
    "ملتی": "milti",
    "ملتے": "milte",
    "بنتا": "banta",
    "بنتی": "banti",
    "بنتے": "bante",
    "بن": "ban",
    "رہتا": "rehta",
    "رہتی": "rehti",
    "رہتے": "rehte",
    "رہا": "raha",
    "رہی": "rahi",
    "رہے": "rahe",
    "دی": "di",
    "دیا": "diya",
    "دیے": "diye",
    "لیا": "liya",
    "لی": "li",
    "دے": "de",
    "لے": "le",
    "بندہ": "banda",
    "بندے": "banday",
    "بندگی": "bandagi",
    "مالک": "Malik",
    "رب": "Rabb",
    "پروردگار": "Parwardigar",
    "عبودیت": "uboodiyat",
    "شکرگزاری": "shukr-guzari",
    "استقامت": "istiqamat",
    "اخلاص": "ikhlas",
    "تواضع": "tawazu",
    "عاجزی": "aajizi",
    "تکبر": "takabbur",
    "حسد": "hasad",
    "غیبت": "gheebat",
    "بہتان": "buhtan",
    "ریاکاری": "riyakari",
    "محاسبہ": "muhasaba",
    "مراقبہ": "muraqaba",
    "صحبت": "suhbat",
    "بیعت": "bay'at",
    "مرشد": "murshid",
    "مرید": "mureed",
    "سالک": "salik",
    "اول": "awwal",
    "دوم": "dom",
    "سوم": "som",
    "چہارم": "chaharum",
    "مکمل": "mukammal",
    "مختصر": "mukhtasar",
    "تفصیل": "tafseel",
    "مضبوط": "mazboot",
    "کمزور": "kamzor",
    "صالح": "salih",
    "متقی": "muttaqi",
    "پرہیزگار": "parhezgar",
    "مقربین": "muqarrabeen",
    "اولیا": "awliya",
    "ملائکہ": "malaika",
    "فرشتے": "farishte",
    "فرشتہ": "farishta",
    "قربانی": "qurbani",
    "نیت": "niyyat",
    "طہارت": "taharat",
    "وضو": "wuzu",
    "غسل": "ghusl",
    "مسجد": "masjid",
    "مدینہ": "Madinah",
    "مکہ": "Makkah",
    "کعبہ": "Ka'bah",
    "حرمین": "Haramain",
    "تکلیف": "takleef",
    "آسانی": "aasani",
    "مشکل": "mushkil",
    "کامیاب": "kamyab",
    "کامیابی": "kamyabi",
    "ناکام": "nakam",
    "دولت": "daulat",
    "عزت": "izzat",
    "ذلت": "zillat",
    "خوشی": "khushi",
    "سکون": "sukoon",
    "اطمینان": "itminan",
    "برکات": "barakaat",
    "درجات": "darajaat",
    "حسنات": "hasanaat",
    "سیئات": "sayyi'at",
    "مبارک": "mubarak",
    "خیر": "khair",
    "شر": "shar",
    "حلالہ": "halala",
    "عدت": "iddat",
    "مہر": "mehr",
    "شوہر": "shohar",
    "بیوی": "biwi",
    "رشتہ": "rishta",
    "رشتے": "rishte",
    "خاندان": "khandan",
    "تربیت": "tarbiyat",
    "معاشرہ": "mu'ashra",
    "معاشرے": "mu'ashre",
    "بزرگ": "buzurg",
    "بزرگوں": "buzurgon",
    "بزرگان": "buzurgan",
    "دوست": "dost",
    "دوستوں": "doston",
    "دشمن": "dushman",
    "معلوم": "maloom",
    "ثابت": "sabit",
    "بیان": "bayan",
    "ارشاد": "irshad",
    "ارشادات": "irshadaat",
    "ملفوظات": "malfoozat",
    "مکتوبات": "maktoobat",
    "بے شک": "beshak",
    "یقیناً": "yaqeenan",
    "البتہ": "albatta",
    "چنانچہ": "chunancheh",
    "لہٰذا": "lihaza",
    "لہذا": "lihaza",
    "ورنہ": "warna",
    "شاید": "shayad",
    "ہاں": "haan",
    "جی": "ji",
    "اوہ": "oh",
    "کبھی": "kabhi",
    "ہمیشہ": "hamesha",
    "اکثر": "aksar",
    "قریب": "qareeb",
    "دور": "door",
    "چھوٹا": "chhota",
    "چھوٹی": "chhoti",
    "چھوٹے": "chhote",
    "نیا": "naya",
    "نئی": "nayi",
    "نئے": "naye",
    "پرانا": "purana",
    "سارا": "sara",
    "ساری": "sari",
    "سارے": "sare",
    "دوسرا": "doosra",
    "دوسری": "doosri",
    "دوسرے": "doosre",
    "پہلا": "pehla",
    "پہلی": "pehli",
    "تیسرا": "teesra",
    "آخری": "aakhiri",
    "اسباب": "asbab",
    "اوصاف": "awsaf",
    "صفات": "sifaat",
    "مقام": "muqam",
    "منزل": "manzil",
    "راستہ": "rasta",
    "راہ": "raah",
    "سفر": "safar",
    "نقصان": "nuqsan",
    "نفع": "nafa",
    "فکر": "fikr",
    "غور": "ghaur",
    "توجہ": "tawajjuh",
    "مراد": "murad",
    "صفت": "sifat",
    "قسم": "qism",
    "اقسام": "aqsam",
    "درجہ": "darja",
    "صورت": "soorat",
    "حالت": "halat",
    "کیفیت": "kaifiyat",
    "جذبہ": "jazba",
    "ہمت": "himmat",
    "حوصلہ": "hausla",
    "قدرت": "qudrat",
    "حکمت": "hikmat",
    "عظمت": "azmat",
    "جلال": "jalal",
    "جمال": "jamal",
    "نور": "noor",
    "انوار": "anwar",
    "برہان": "burhan",
    "توفیق": "taufeeq",
    "قبول": "qubool",
    "قبولیت": "qubooliyat",
    "رد": "radd",
    "تفسیر": "tafseer",
    "ترجمہ": "tarjuma",
    "مطلب": "matlab",
    "مفہوم": "mafhoom",
    "مضمون": "mazmoon",
    "عنوان": "unwan",
    "فہرست": "fehrist",
    "اختتام": "ikhtitam",
    "آغاز": "aaghaz",
    "پیدائش": "paidaish",
    "وفات": "wafat",
    "جنازہ": "janaza",
    "حیات": "hayat",
    "پوری": "poori",
    "پورا": "poora",
    "پورے": "poore",
    "ہوتا": "hota",
    "رہا": "raha",
    "ہوگی": "hogi",
    "ہوگا": "hoga",
    "ہوں گے": "hon ge",
    "کرے": "kare",
    "کریں": "karein",
    "کرو": "karo",
    "کروں": "karoon",
    "ہوں": "hoon",
    "کرچکے": "kar chuke",
    "لگا": "laga",
    "لگی": "lagi",
    "لگے": "lage",
    "آپؐ": "Aap ﷺ",
    "ص": "ﷺ",
    "رض": "RA",
    "رح": "RA",
    "کہا": "kaha",
    "کہتے": "kehte",
    "گیا": "gaya",
    "گئی": "gayi",
    "گئے": "gaye",
    "جاتا": "jata",
    "جاتی": "jati",
    "جاتے": "jate",
    "جائے": "jaye",
    "سکتے": "sakte",
    "سکتا": "sakta",
    "سکتی": "sakti",
    "والے": "wale",
    "والا": "wala",
    "والی": "wali",
    "اپنے": "apne",
    "اپنی": "apni",
    "اپنا": "apna",
    "ہم": "hum",
    "ہمارے": "hamare",
    "ہماری": "hamari",
    "ہمارا": "hamara",
    "تم": "tum",
    "آپ": "aap",
    "لوگ": "log",
    "لوگوں": "logon",
    "انسان": "insan",
    "بات": "baat",
    "چیز": "cheez",
    "طرح": "tarah",
    "وقت": "waqt",
    "دن": "din",
    "رات": "raat",
    "سال": "saal",
    "گھر": "ghar",
    "حق": "Haq",
    "جھوٹ": "jhoot",
    "سچ": "sach",
    "اچھا": "achha",
    "اچھی": "achhi",
    "اچھے": "achhe",
    "برا": "bura",
    "بڑی": "badi",
    "بڑا": "bada",
    "بڑے": "bade",
    "پاس": "paas",
    "اندر": "andar",
    "باہر": "bahar",
    "اوپر": "upar",
    "نیچے": "neeche",
    "پہلے": "pehle",
    "بعد": "baad",
    "طریقہ": "tariqa",
    "فائدے": "faide",
    "اہمیت": "ahmiyat",
    "فضیلت": "fazilat",
    "فضائل": "fazail",
    "رحمت": "rahmat",
    "برکت": "barakat",
    "ہدایت": "hidayat",
    "مغفرت": "maghfirat",
    "شفاعت": "shafa'at",
    "قیامت": "Qiyamat",
    "عبادت": "ibadat",
    "تلاوت": "tilawat",
    "درود": "durood",
    "سلام": "salam",
    "الحمد": "Alhamdulillah",
    "آمین": "Ameen",
    "انشاءاللہ": "InshaAllah",
    "ماشاءاللہ": "MashaAllah",
    "سبحان": "Subhan",
    "استغفار": "istighfar",
    "شریعت": "Shariat",
    "طریقت": "Tariqat",
    "معرفت": "Ma'rifat",
    "فقہ": "Fiqh",
    "عقیدہ": "Aqeedah",
    "عقیدت": "Aqidat",
    "دلیل": "daleel",
    "دلائل": "dalail",
    "سوال": "sawal",
    "جواب": "jawab",
    "یعنی": "ya'ni",
    "مثلاً": "masalan",
    "بغیر": "baghair",
    "سوائے": "siwaye",
    "دوران": "doran",
    "تمام": "tamam",
    "صرف": "sirf",
    "ضروری": "zaroori",
    "لازم": "lazim",
    "خصوصاً": "khusoosan",
    "عموماً": "umooman",
    "حقیقت": "haqeeqat",
    "نتیجہ": "nateeja",
    "مقصد": "maqsad",
    "سبب": "sabab",
    "وجہ": "wajah",
    "خوش": "khush",
    "غم": "gham",
    "خوف": "khauf",
    "امید": "umeed",
    "مراد": "murad",
    "اہل": "ahl",
    "کامل": "kamil",
    "بے": "be",
    "اسے": "use",
    "انہیں": "unhein",
    "ہمیں": "humein",
    "تمہیں": "tumhein",
    "کس": "kis",
    "کون": "kaun",
    "کب": "kab",
    "کہاں": "kahan",
    "کیسے": "kaise",
    "کیوں": "kyun",
    "اتنا": "itna",
    "اتنی": "itni",
    "اتنے": "itne",
    "جتنا": "jitna",
    "جتنی": "jitni",
    "جتنے": "jitne",
}

URDU_PHRASE_MAP = [
    ("صلی اللہ علیہ وسلم", "ﷺ"),
    ("صَلَّى اللّٰهُ عَلَيْهِ وَسَلَّمَ", "ﷺ"),
    ("رحمۃ اللہ علیہ", "Rahmatullahi Alayh"),
    ("رحمہ اللہ", "Rahimahullah"),
    ("رضی اللہ عنہ", "RadiAllahu Anhu"),
    ("رضی اللہ عنہا", "RadiAllahu Anha"),
    ("رضی اللہ عنہم", "RadiAllahu Anhum"),
    ("علیہ السلام", "Alayhis Salam"),
    ("علیہم السلام", "Alayhimus Salam"),
    ("دامت برکاتہم", "Damat Barakatuhum"),
    ("مدظلہ العالی", "Maddazilluhul Aali"),
    ("مدظلہ", "Maddazilluhu"),
    ("حفظہ اللہ", "Hafizahullah"),
    ("اللہ تعالیٰ", "Allah Ta'ala"),
    ("ان شاء اللہ", "InshaAllah"),
    ("ما شاء اللہ", "MashaAllah"),
    ("الحمد للہ", "Alhamdulillah"),
    ("سبحان اللہ", "SubhanAllah"),
    ("جزاک اللہ", "JazakAllah"),
    ("بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّحِيْمِ", "بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّحِيْمِ"),
    ("أما بعد", "Amma Ba'd"),
    ("اما بعد", "Amma Ba'd"),
    ("صلوٰۃ", "Salat"),
]

URDU_CHAR_MAP = {
    "آ": "aa",
    "أ": "a",
    "إ": "i",
    "ؤ": "o",
    "ئ": "y",
    "ء": "'",
    "ا": "a",
    "ب": "b",
    "پ": "p",
    "ت": "t",
    "ٹ": "t",
    "ث": "s",
    "ج": "j",
    "چ": "ch",
    "ح": "h",
    "خ": "kh",
    "د": "d",
    "ڈ": "d",
    "ذ": "z",
    "ر": "r",
    "ڑ": "r",
    "ز": "z",
    "ژ": "zh",
    "س": "s",
    "ش": "sh",
    "ص": "s",
    "ض": "z",
    "ط": "t",
    "ظ": "z",
    "ع": "a",
    "غ": "gh",
    "ف": "f",
    "ق": "q",
    "ک": "k",
    "ك": "k",
    "گ": "g",
    "ل": "l",
    "م": "m",
    "ن": "n",
    "ں": "n",
    "و": "o",
    "ہ": "h",
    "ھ": "h",
    "ۃ": "t",
    "ة": "t",
    "ه": "h",
    "ی": "i",
    "ي": "i",
    "ے": "e",
    "ۓ": "ye",
    "ٰ": "a",
    "َ": "a",
    "ِ": "i",
    "ُ": "u",
    "ّ": "",
    "ْ": "",
    "ً": "an",
    "ٍ": "in",
    "ٌ": "un",
    "۔": ".",
    "،": ",",
    "؟": "?",
    "؛": ";",
    "۰": "0",
    "۱": "1",
    "۲": "2",
    "۳": "3",
    "۴": "4",
    "۵": "5",
    "۶": "6",
    "۷": "7",
    "۸": "8",
    "۹": "9",
}

def is_arabic_quote_line(line):
    stripped = line.strip()
    if not stripped:
        return False
    if URDU_ONLY_RE.search(stripped):
        return False
    letters = ARABIC_LETTER_RE.findall(stripped)
    if len(letters) < 6:
        return False
    marks = TASHKEEL_RE.findall(stripped)
    if len(marks) / len(letters) >= 0.14:
        return True
    if any(tok in stripped for tok in ("بِسْمِ", "الْحَمْدُ", "اَللّٰهُمَّ", "قَالَ اللّٰهُ", "رَبَّنَا", "إِنَّا", "يَا أَيُّهَا")):
        return True
    return False

def split_protected_arabic(text):
    parts = []
    pos = 0
    for m in BRACKET_AR_RE.finditer(text):
        if m.start() > pos:
            parts.append((False, text[pos:m.start()]))
        parts.append((True, m.group(1)))
        pos = m.end()
    if pos < len(text):
        parts.append((False, text[pos:]))
    out = []
    for is_ar, seg in parts:
        if is_ar:
            out.append((True, seg))
            continue
        lines = seg.split("\n")
        for li, line in enumerate(lines):
            if is_arabic_quote_line(line):
                out.append((True, line))
            else:
                out.append((False, line))
            if li < len(lines) - 1:
                out.append((True, "\n"))
    return out

def chunk_segment(text, src_lang, max_chars=340):
    if len(text) <= max_chars:
        return [text]
    splitter = SENT_SPLIT_EN_RE if src_lang == "en" else SENT_SPLIT_UR_RE
    pieces = splitter.split(text)
    chunks = []
    cur = ""
    for pc in pieces:
        if not pc:
            continue
        if len(pc) > max_chars:
            if cur:
                chunks.append(cur)
                cur = ""
            words = pc.split(" ")
            buf = ""
            for w in words:
                cand = (buf + " " + w).strip() if buf else w
                if len(cand) <= max_chars:
                    buf = cand
                else:
                    if buf:
                        chunks.append(buf)
                    buf = w
            if buf:
                chunks.append(buf)
            continue
        cand = (cur + " " + pc).strip() if cur else pc
        if len(cand) <= max_chars:
            cur = cand
        else:
            if cur:
                chunks.append(cur)
            cur = pc
    if cur:
        chunks.append(cur)
    return chunks

def transliterate_word(word):
    clean = re.sub(r"[\u060C\u061B\u061F\u06D4\u0640\u0660-\u0669\u06F0-\u06F9\u066A-\u066D]|[^\u0600-\u06FF]", "", word)
    if clean in URDU_WORD_MAP:
        rep = URDU_WORD_MAP[clean]
        out_w = word.replace(clean, rep, 1)
        return out_w.replace("۔", ".").replace("،", ",").replace("؟", "?").replace("؛", ";")
    if not clean:
        return word.replace("۔", ".").replace("،", ",").replace("؟", "?").replace("؛", ";")
    out = []
    chars = list(word)
    n = len(chars)
    for i, ch in enumerate(chars):
        if ch in URDU_CHAR_MAP:
            mapped = URDU_CHAR_MAP[ch]
            if ch == "و" and 0 < i < n - 1:
                mapped = "u" if i == 1 else "o"
            elif ch == "ی" and i == n - 1:
                mapped = "i"
            elif ch == "ہ" and i == n - 1:
                mapped = "a"
            elif ch == "ھ":
                mapped = "h"
            out.append(mapped)
        else:
            out.append(ch)
    res = "".join(out)
    res = re.sub(r"([aeiou])\1{2,}", r"\1\1", res)
    return res

def urdu_to_roman(text):
    if not text:
        return ""
    segments = split_protected_arabic(text)
    rendered = []
    for is_ar, seg in segments:
        if is_ar:
            rendered.append(seg)
            continue
        s = seg
        for src, dst in URDU_PHRASE_MAP:
            if src in s:
                s = s.replace(src, dst)
        tokens = re.split(r"(\s+)", s)
        conv = [t if t.isspace() else transliterate_word(t) for t in tokens]
        rendered.append("".join(conv))
    out = "".join(rendered)
    return out.replace("```", "")

def normalize_author_honorific(text, lang, cfg):
    if not text:
        return text
    pats = cfg["author_name_patterns"]
    if lang == "en":
        rep = "Rahmatullahi Alayh"
        rx = LIVING_HONORIFIC_EN
    elif lang == "ar":
        rep = "رحمه الله تعالى"
        rx = LIVING_HONORIFIC_AR
    elif lang == "roman_ur":
        rep = "Rahmatullahi Alayh"
        rx = LIVING_HONORIFIC_EN
    else:
        return text
    for p in pats:
        full_rx = re.compile(r"(" + p + r"[^.\n]{0,60}?)" + rx.pattern, re.IGNORECASE)
        text = full_rx.sub(lambda m: m.group(1) + rep, text)
    return text

def sanitize_output(text):
    if not text:
        return ""
    text = text.replace("\ufffd", "")
    text = DEVANAGARI_RE.sub("", text)
    text = text.replace("```", "")
    return text

def fetch_json(url, fallback_url=None):
    for target in [u for u in (url, fallback_url) if u]:
        for attempt in range(4):
            try:
                proc = subprocess.run(
                    ["curl", "-fsSL", "--retry", "3", "--retry-delay", "2", target],
                    capture_output=True,
                    check=True,
                )
                return json.loads(proc.stdout.decode("utf-8"))
            except Exception:
                time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"Failed to download JSON from {url}")

def write_json_atomic(path, obj, compact=True):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        if compact:
            json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
        else:
            json.dump(obj, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def audit_book(book_obj):
    pages = book_obj.get("pages", [])
    expected = book_obj.get("page_count", len(pages))
    seen = set()
    missing = 0
    dups = 0
    empty_nb = 0
    ufffd = 0
    dev = 0
    fence = 0
    for p in pages:
        pn = p.get("page_number")
        if pn in seen:
            dups += 1
        seen.add(pn)
        if not p.get("is_blank"):
            for k in ("text_ur", "text_en", "text_ar", "text_roman_ur"):
                val = p.get(k, "")
                if not val or not val.strip():
                    empty_nb += 1
                ufffd += val.count("\ufffd")
                dev += len(DEVANAGARI_RE.findall(val))
                fence += val.count("```")
    for pn in range(1, expected + 1):
        if pn not in seen:
            missing += 1
    return {
        "ok": (missing == 0 and dups == 0 and empty_nb == 0 and ufffd == 0 and dev == 0 and fence == 0 and len(pages) == expected),
        "missing_pages": missing,
        "duplicate_pages": dups,
        "empty_nb": empty_nb,
        "ufffd": ufffd,
        "devanagari": dev,
        "code_fences": fence,
        "page_count_match": len(pages) == expected,
    }

def import_existing_zip(zip_path, out_dir):
    imported_books = []
    imported_chunks = 0
    with zipfile.ZipFile(zip_path) as z:
        done_slugs = set()
        infos = z.infolist()
        for info in infos:
            name = info.filename.replace("\\", "/")
            m_book = re.search(r"(?:^|/)books/([^/]+)/matan_4lang\.json$", name)
            if m_book:
                slug = m_book.group(1)
                done_slugs.add(slug)
                dest = out_dir / "books" / slug / "matan_4lang.json"
                if not dest.exists():
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(z.read(info.filename))
                imported_books.append(slug)
        for info in infos:
            name = info.filename.replace("\\", "/")
            if name.endswith("/"):
                continue
            m_chunk = re.search(r"(?:^|/)checkpoints/([^/]+)/chunk_(\d+)_(\d+)\.json$", name)
            if m_chunk:
                slug = m_chunk.group(1)
                if slug not in done_slugs and not (out_dir / "books" / slug / "matan_4lang.json").exists():
                    dest = out_dir / "checkpoints" / slug / Path(name).name
                    if not dest.exists():
                        dest.parent.mkdir(parents=True, exist_ok=True)
                        dest.write_bytes(z.read(info.filename))
                        imported_chunks += 1
    return sorted(set(imported_books)), imported_chunks

def load_checkpoint_pages(out_dir, slug):
    cdir = out_dir / "checkpoints" / slug
    found = {}
    if not cdir.exists():
        return found
    for f in sorted(cdir.glob("*.json")):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        items = data.get("pages", data) if isinstance(data, dict) else data
        if not isinstance(items, list):
            continue
        for item in items:
            if not isinstance(item, dict) or "page_number" not in item:
                continue
            pn = int(item["page_number"])
            if pn not in found:
                found[pn] = item
    return found

class CT2NLLBTranslator:
    def __init__(self, model_id, cache_dir, quantization="float16", device="cuda", beam_size=2):
        import ctranslate2
        from transformers import AutoTokenizer

        self.model_id = model_id
        self.beam_size = beam_size
        self.device = device
        slug_name = re.sub(r"[^a-zA-Z0-9._-]+", "_", model_id) + f"_{quantization}"
        ct2_dir = Path(cache_dir) / slug_name
        if not (ct2_dir / "model.bin").exists():
            print(f"[model] Converting {model_id} -> {ct2_dir} ({quantization})")
            ct2_dir.parent.mkdir(parents=True, exist_ok=True)
            cmd = [
                sys.executable, "-m", "ctranslate2.converters.transformers",
                "--model", model_id,
                "--output_dir", str(ct2_dir),
                "--quantization", quantization,
                "--force",
            ]
            subprocess.run(cmd, check=True)
        print(f"[model] Loading CT2 translator from {ct2_dir} on {device}")
        self.tokenizer_cache = {}
        self.translator = ctranslate2.Translator(
            str(ct2_dir),
            device=device,
            compute_type=quantization if device == "cuda" else "int8",
            inter_threads=2,
            intra_threads=4,
        )
        self.AutoTokenizer = AutoTokenizer

    def _get_tokenizer(self, src_code):
        if src_code not in self.tokenizer_cache:
            self.tokenizer_cache[src_code] = self.AutoTokenizer.from_pretrained(self.model_id, src_lang=src_code)
        return self.tokenizer_cache[src_code]

    def translate_many(self, texts, src_lang, tgt_lang, batch_size=64):
        if not texts:
            return []
        src_code = LANG_CODES[src_lang]
        tgt_code = LANG_CODES[tgt_lang]
        tok = self._get_tokenizer(src_code)
        indexed = sorted(enumerate(texts), key=lambda x: len(x[1]))
        results = [""] * len(texts)
        for start in range(0, len(indexed), batch_size):
            batch = indexed[start:start + batch_size]
            src_tokens = []
            for _, t in batch:
                ids = tok(t, truncation=True, max_length=480, add_special_tokens=True)["input_ids"]
                src_tokens.append(tok.convert_ids_to_tokens(ids))
            tgt_prefix = [[tgt_code]] * len(batch)
            hyps = self.translator.translate_batch(
                src_tokens,
                target_prefix=tgt_prefix,
                beam_size=self.beam_size,
                max_decoding_length=384,
                max_batch_size=batch_size,
                batch_type="examples",
            )
            for (orig_idx, _), h in zip(batch, hyps):
                out_toks = h.hypotheses[0]
                if out_toks and out_toks[0] == tgt_code:
                    out_toks = out_toks[1:]
                out_ids = tok.convert_tokens_to_ids(out_toks)
                results[orig_idx] = sanitize_output(tok.decode(out_ids, skip_special_tokens=True).strip())
        return results

def translate_texts_preserving_arabic(raw_pages, src_lang, tgt_lang, translator, batch_size):
    slots = []
    to_translate = []
    for raw in raw_pages:
        segs = split_protected_arabic(raw)
        page_slots = []
        for is_ar, seg in segs:
            if is_ar or not seg.strip():
                page_slots.append(("lit", seg))
                continue
            lead_ws = seg[:len(seg) - len(seg.lstrip())]
            trail_ws = seg[len(seg.rstrip()):]
            core = seg.strip()
            chunks = chunk_segment(core, src_lang, max_chars=340)
            chunk_refs = []
            for ch in chunks:
                idx = len(to_translate)
                to_translate.append(ch)
                chunk_refs.append(idx)
            page_slots.append(("tr", lead_ws, trail_ws, chunk_refs))
        slots.append(page_slots)
    translated = translator.translate_many(to_translate, src_lang, tgt_lang, batch_size=batch_size) if to_translate else []
    out_pages = []
    for page_slots in slots:
        buf = []
        for item in page_slots:
            if item[0] == "lit":
                buf.append(item[1])
            else:
                _, lead_ws, trail_ws, refs = item
                joined = " ".join(translated[r] for r in refs if translated[r])
                buf.append(lead_ws + joined + trail_ws)
        out_pages.append(sanitize_output("".join(buf)))
    return out_pages

def translate_book(book_meta, cfg, out_dir, translator, batch_size, force=False):
    slug = book_meta["slug"]
    out_file = out_dir / "books" / slug / "matan_4lang.json"
    if out_file.exists() and not force:
        try:
            existing = json.loads(out_file.read_text(encoding="utf-8"))
            if audit_book(existing)["ok"]:
                print(f"[skip] {slug} already complete & audited ({existing['page_count']} pages)")
                return existing, False
        except Exception:
            pass

    t0 = time.time()
    book_url = f"{cfg['raw_base']}/books/{slug}/book.json"
    fallback_url = f"{cfg['pages_base']}/books/{slug}/book.json"
    src_book = fetch_json(book_url, fallback_url)
    raw_lang = cfg["lang_overrides"].get(slug, src_book.get("language", book_meta.get("language", "ur")))
    src_lang = "en" if raw_lang.startswith("en") else "ur"
    pages = src_book["pages"]
    cp_map = load_checkpoint_pages(out_dir, slug)

    pending_indices = []
    pending_texts = []
    assembled = [None] * len(pages)

    for i, p in enumerate(pages):
        pn = int(p["page_number"])
        src_text = p.get("text", "") or ""
        is_blank = not src_text.strip()
        if is_blank:
            assembled[i] = {
                "page_number": pn,
                "printed_page": p.get("printed_page"),
                "is_blank": True,
                "source_lang": src_lang,
                "text_ur": "",
                "text_en": "",
                "text_ar": "",
                "text_roman_ur": "",
            }
            continue
        cp = cp_map.get(pn)
        if cp and all(str(cp.get(k, "")).strip() for k in ("text_ur", "text_en", "text_ar", "text_roman_ur")):
            assembled[i] = {
                "page_number": pn,
                "printed_page": p.get("printed_page"),
                "is_blank": False,
                "source_lang": src_lang,
                "text_ur": sanitize_output(cp["text_ur"]) if src_lang == "en" else sanitize_output(src_text),
                "text_en": sanitize_output(src_text) if src_lang == "en" else sanitize_output(cp["text_en"]),
                "text_ar": sanitize_output(cp["text_ar"]),
                "text_roman_ur": sanitize_output(cp["text_roman_ur"]),
            }
            continue
        pending_indices.append(i)
        pending_texts.append(src_text)

    if pending_texts:
        print(f"[run]  {slug} | lang={src_lang} | total={len(pages)} | cached={len(pages)-len(pending_texts)} | translating={len(pending_texts)}")
        if src_lang == "ur":
            en_list = translate_texts_preserving_arabic(pending_texts, "ur", "en", translator, batch_size)
            ar_list = translate_texts_preserving_arabic(pending_texts, "ur", "ar", translator, batch_size)
            ur_list = [sanitize_output(x) for x in pending_texts]
            ro_list = [sanitize_output(urdu_to_roman(x)) for x in pending_texts]
        else:
            ur_list = translate_texts_preserving_arabic(pending_texts, "en", "ur", translator, batch_size)
            ar_list = translate_texts_preserving_arabic(pending_texts, "en", "ar", translator, batch_size)
            en_list = [sanitize_output(x) for x in pending_texts]
            ro_list = [sanitize_output(urdu_to_roman(x)) for x in ur_list]

        for j, i in enumerate(pending_indices):
            p = pages[i]
            pn = int(p["page_number"])
            t_ur = ur_list[j] or sanitize_output(pending_texts[j])
            t_en = normalize_author_honorific(en_list[j] or t_ur, "en", cfg)
            t_ar = normalize_author_honorific(ar_list[j] or t_ur, "ar", cfg)
            t_ro = normalize_author_honorific(ro_list[j] or urdu_to_roman(t_ur), "roman_ur", cfg)
            assembled[i] = {
                "page_number": pn,
                "printed_page": p.get("printed_page"),
                "is_blank": False,
                "source_lang": src_lang,
                "text_ur": t_ur,
                "text_en": t_en,
                "text_ar": t_ar,
                "text_roman_ur": t_ro,
            }

    char_counts = {
        "ur": sum(len(x["text_ur"]) for x in assembled),
        "en": sum(len(x["text_en"]) for x in assembled),
        "ar": sum(len(x["text_ar"]) for x in assembled),
        "roman_ur": sum(len(x["text_roman_ur"]) for x in assembled),
    }

    book_obj = {
        "schema_version": "1.0",
        "slug": slug,
        "source_language": src_lang,
        "languages": ["ur", "en", "ar", "roman_ur"],
        "title_urdu": book_meta.get("title_urdu"),
        "title_english": book_meta.get("title_english"),
        "title_arabic": book_meta.get("title_arabic"),
        "title_roman_urdu": book_meta.get("title_roman_urdu"),
        "author_urdu": cfg["author_urdu"],
        "author_english": cfg["author_english"],
        "author_arabic": cfg["author_arabic"],
        "author_roman_urdu": cfg["author_roman_urdu"],
        "category": book_meta.get("category"),
        "page_count": len(assembled),
        "text_pages_count": sum(1 for x in assembled if not x["is_blank"]),
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "engine": f"ctranslate2:{translator.model_id}",
        "char_counts": char_counts,
        "pages": assembled,
    }
    report = audit_book(book_obj)
    if not report["ok"]:
        raise RuntimeError(f"Audit failed for {slug}: {report}")
    write_json_atomic(out_file, book_obj, compact=True)
    dt = time.time() - t0
    print(f"[done] {slug} | {len(assembled)}p | {dt:.1f}s | chars={char_counts}")
    return book_obj, True

def build_bundles(catalog, cfg, out_dir):
    bdir = out_dir / "bundles"
    bdir.mkdir(parents=True, exist_ok=True)
    by_lang = {k: {} for k in ("ur", "en", "ar", "roman_ur")}
    entries = []
    complete_files = []
    for meta in catalog["books"]:
        slug = meta["slug"]
        fp = out_dir / "books" / slug / "matan_4lang.json"
        if not fp.exists():
            continue
        d = json.loads(fp.read_text(encoding="utf-8"))
        for lg in ("ur", "en", "ar", "roman_ur"):
            by_lang[lg][slug] = [p.get(f"text_{lg}", "") for p in d["pages"]]
        entries.append({
            "slug": slug,
            "source_language": d.get("source_language"),
            "page_count": d["page_count"],
            "text_pages_count": d["text_pages_count"],
            "char_counts": d["char_counts"],
            "sha256": sha256_file(fp),
            "generated_at": d.get("generated_at"),
            "audit": audit_book(d),
        })
        complete_files.append((slug, fp))

    gz_info = {}
    for lg in ("ur", "en", "ar", "roman_ur"):
        gz_path = bdir / f"matan_index_{lg}.json.gz"
        payload = json.dumps({"v": 1, "lang": lg, "books": by_lang[lg]}, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        with gzip.open(gz_path, "wb", compresslevel=9) as gf:
            gf.write(payload)
        gz_info[lg] = {"file": gz_path.name, "bytes": gz_path.stat().st_size, "books": len(by_lang[lg])}
        print(f"[bundle] {gz_path.name} -> {gz_path.stat().st_size / (1024*1024):.2f} MB ({len(by_lang[lg])} books)")

    cat_out = {
        "schema_version": "1.0",
        "project": cfg["name"],
        "repo": cfg["repo"],
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "completed_books": len(entries),
        "total_books": len(catalog["books"]),
        "total_pages": sum(e["page_count"] for e in entries),
        "bundles": gz_info,
        "books": entries,
    }
    write_json_atomic(bdir / "matan_4lang_catalog.json", cat_out, compact=False)

    max_zip_bytes = 240 * 1024 * 1024
    part = 1
    zf = None
    cur_size = 0
    for slug, fp in complete_files:
        sz = fp.stat().st_size
        if zf is None or (cur_size + sz > max_zip_bytes and cur_size > 0):
            if zf is not None:
                zf.close()
            zp = bdir / f"{cfg['zip_prefix']}_part{part}.zip"
            zf = zipfile.ZipFile(zp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6)
            part += 1
            cur_size = 0
        zf.write(fp, arcname=f"books/{slug}/matan_4lang.json")
        cur_size += sz
    if zf is not None:
        zf.close()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", choices=list(PROJECTS.keys()), default="peerzulfiqar")
    ap.add_argument("--out-dir", default="/content/drive/MyDrive/Maktaba PeerZulfiqarSB - 4-Language Matan Progress")
    ap.add_argument("--model-cache", default="/content/ct2_models")
    ap.add_argument("--model-id", default="facebook/nllb-200-3.3B")
    ap.add_argument("--quantization", default="float16")
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--batch-size", type=int, default=64)
    ap.add_argument("--beam-size", type=int, default=2)
    ap.add_argument("--import-zip", default="")
    ap.add_argument("--slugs", default="")
    ap.add_argument("--max-books", type=int, default=0)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--bundles-only", action="store_true")
    args = ap.parse_args()

    cfg = PROJECTS[args.project]
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.import_zip and Path(args.import_zip).exists():
        imp_books, imp_chunks = import_existing_zip(args.import_zip, out_dir)
        print(f"[import] Adopted {len(imp_books)} completed books and {imp_chunks} checkpoint chunks")

    catalog = fetch_json(f"{cfg['raw_base']}/catalog.json", f"{cfg['pages_base']}/catalog.json")
    books = sorted(catalog["books"], key=lambda x: (x.get("text_char_count", 0), x["slug"]))
    if args.slugs:
        wanted = {s.strip() for s in args.slugs.split(",") if s.strip()}
        books = [b for b in books if b["slug"] in wanted]

    if not args.bundles_only:
        translator = CT2NLLBTranslator(
            args.model_id,
            args.model_cache,
            quantization=args.quantization,
            device=args.device,
            beam_size=args.beam_size,
        )
        done_now = 0
        for meta in books:
            _, ran = translate_book(meta, cfg, out_dir, translator, args.batch_size, force=args.force)
            if ran:
                done_now += 1
            if args.max_books and done_now >= args.max_books:
                break

    build_bundles(catalog, cfg, out_dir)
    done_total = sum(1 for b in catalog["books"] if (out_dir / "books" / b["slug"] / "matan_4lang.json").exists())
    progress = {
        "project": cfg["name"],
        "repo": cfg["repo"],
        "overall_status": "COMPLETE" if done_total == len(catalog["books"]) else "IN_PROGRESS",
        "completed_books_count": done_total,
        "total_books": len(catalog["books"]),
        "last_updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    write_json_atomic(out_dir / "progress_colab.json", progress, compact=False)
    print(f"[summary] {done_total}/{len(catalog['books'])} books complete in {out_dir}")

if __name__ == "__main__":
    main()

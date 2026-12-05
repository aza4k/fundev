from datetime import date
from django.core.management.base import BaseCommand
from blog.models import Post

ARTICLES = [
    {
        'slug': 'fundev-2026-milestones-and-2027-vision',
        'published_date': date(2026, 12, 1),
        'read_time': 3,
        'static_cover': 'images/projects/brand-purple.webp',
        'category': 'Company',
        'category_uz': 'Kompaniya',
        'category_ru': 'Компания',

        'title': 'FunDev Heading into 2027: Building Practical Software & AI for Business',
        'subtitle': 'How five major competition wins shaped our Nukus software development team.',
        'excerpt': 'From 48-hour hackathons to real business platforms — here is what FunDev builds heading into 2027.',
        'content': (
            '<p>Before launching <strong>FunDev</strong> in Nukus, our core team tested its skills across five major national and international tech competitions, earning three 1st-place trophies and a 30 million UZS platform award.</p>'
            '<h2>What We Build for Clients</h2>'
            '<p>Today we turn that speed and engineering quality into practical products for businesses: modern websites, CRM systems, 24/7 Telegram bots, mobile apps, and custom AI tools.</p>'
            '<p>Heading into 2027, our goal is simple — help companies launch fast, reliable software that customers love to use.</p>'
        ),

        'title_uz': 'FunDev 2027-yil ostonasida: Biznes uchun zamonaviy dasturlar va AI yechimlar',
        'subtitle_uz': 'Yirik IT-tanlovlardagi beshta g‘alaba jamoamiz tajribasini qanday shakllantirdi.',
        'excerpt_uz': '48 soatlik musobaqalardan real biznes loyihalargacha — FunDev jamoasi 2027-yilda qanday dasturlar yaratadi.',
        'content_uz': (
            '<p>Nukus shahrida <strong>FunDev</strong> kompaniyasini yo‘lga qo‘yishdan avval, jamoamiz beshta nufuzli respublika va xalqaro IT-musobaqada qatnashib, uch marta 1-o‘rinni va 30 million so‘mlik mukofotni qo‘lga kiritdi.</p>'
            '<h2>Mijozlar uchun nimalar quramiz</h2>'
            '<p>Bugun biz ushbu tajribani tadbirkorlar va kompaniyalar uchun ishga solyapmiz: zamonaviy veb-saytlar, ichki CRM tizimlar, 24/7 ishlaydigan Telegram botlar, mobil ilovalar va sun’iy intellekt yordamchilarini tayyorlab beramiz.</p>'
            '<p>Yangi 2027-yildagi asosiy maqsadimiz — biznesingiz ishini osonlashtiradigan ishonchli va tushunarli dasturlarni tez muddatda topshirishdir.</p>'
        ),

        'title_ru': 'FunDev на пороге 2027 года: современные сайты, приложения и ИИ для бизнеса',
        'subtitle_ru': 'Как пять побед на крупных хакатонах сформировали опыт нашей команды в Нукусе.',
        'excerpt_ru': 'От 48-часовых хакатонов до готовых бизнес-систем — какие цифровые продукты создаёт FunDev.',
        'content_ru': (
            '<p>До запуска компании <strong>FunDev</strong> в Нукусе наша команда прошла пять республиканских и международных хакатонов, завоевав три первых места и грант 30 млн сум за лучшую платформу.</p>'
            '<h2>Что мы создаём для бизнеса</h2>'
            '<p>Сегодня мы применяем этот опыт в коммерческих проектах: разрабатываем удобные сайты, CRM-системы, умных Telegram-ботов 24/7, мобильные приложения и ИИ-сервисы.</p>'
            '<p>В 2027 году наша цель остаётся неизменной — выпускать быстрые и понятные цифровые продукты, которые приносят пользу бизнесу.</p>'
        ),
    },
    {
        'slug': 'verdante-space-hackathon-uzbekcosmos',
        'published_date': date(2026, 10, 6),
        'read_time': 3,
        'static_cover': 'images/projects/brand-purple.webp',
        'category': 'AgroTech',
        'category_uz': 'AgroTexnologiya',
        'category_ru': 'АгроТех',

        'title': '1st Place at Space Hackathon with Uzbekcosmos: Verdanté Smart Irrigation',
        'subtitle': 'Helping farms save water and operating costs using satellite field analytics.',
        'excerpt': 'FunDev won 1st Place at the Space Hackathon hosted with Uzbekcosmos by building the Verdanté smart irrigation platform.',
        'content': (
            '<p>On October 5–6, 2026, at the <strong>Space Hackathon</strong> organized with the <strong>Uzbekcosmos Agency</strong> and Nukus State Technical University, the FunDev team won <strong>1st Place</strong> with <strong>Verdanté</strong>.</p>'
            '<h2>How Verdanté Helps Farmers</h2>'
            '<p>Verdanté analyzes Sentinel-2 satellite images to measure crop health and soil moisture across every field, then calculates exact watering amounts and shows potential savings in liters and UZS.</p>'
        ),

        'title_uz': 'Uzbekcosmos «Space Hackathon» tanlovida 1-o‘rin: Verdanté aqlli sug‘orish tizimi',
        'subtitle_uz': 'Sun’iy yo‘ldosh ma’lumotlari orqali suv va xarajatlarni tejaydigan raqamli yechim.',
        'excerpt_uz': 'O‘zbekkosmos agentligi bilan o‘tkazilgan Space Hackathon musobaqasida jamoamiz Verdanté loyihasi bilan 1-o‘rinni egalladi.',
        'content_uz': (
            '<p>2026-yil 5–6-oktabr kunlari <strong>«O‘zbekkosmos» agentligi</strong> va Nukus davlat texnika universiteti hamkorligidagi <strong>Space Hackathon</strong> tanlovida FunDev jamoasi <strong>Verdanté</strong> platformasi bilan <strong>1-o‘rinni</strong> qo‘lga kiritdi.</p>'
            '<h2>Platformaning amaliy foydasi</h2>'
            '<p>Dastur sun’iy yo‘ldosh tasvirlari orqali har bir dalaning namlik va ekin holatini tekshiradi hamda qancha suv quyish kerakligini litr va so‘mda aniq hisoblab beradi.</p>'
        ),

        'title_ru': '1-е место на Space Hackathon при поддержке Узбеккосмос: проект Verdanté',
        'subtitle_ru': 'Спутниковая система расчёта полива для экономии воды в сельском хозяйстве.',
        'excerpt_ru': 'Команда FunDev заняла 1-е место на Space Hackathon с умной платформой расчёта норм орошения полей.',
        'content_ru': (
            '<p>5–6 октября 2026 года на конкурсе <strong>Space Hackathon</strong>, проведённом совместно с агентством <strong>«Узбеккосмос»</strong>, команда FunDev заняла <strong>1-е место</strong> с платформой <strong>Verdanté</strong>.</p>'
            '<h2>Практическая польза</h2>'
            '<p>Система анализирует космоснимки полей, определяет влажность и состояние посевов, а затем рассчитывает точную норму полива и экономию воды в литрах и сумах.</p>'
        ),
    },
    {
        'slug': 'enkivision-green-digital-central-asia',
        'published_date': date(2026, 6, 26),
        'read_time': 5,
        'static_cover': 'images/projects/enkivision.webp',
        'category': 'GeoAI',
        'category_uz': 'Xarita va AI',
        'category_ru': 'Геоаналитика',

        'title': 'EnkiVision: 1st Place at M360 Eurasia & Central Asia Grand Finals in Issyk-Kul',
        'subtitle': 'Representing Uzbekistan at the GIZ & ITU regional finals with online field and water monitoring.',
        'excerpt': 'Our satellite field and water monitoring platform won 1st Place in Samarkand and represented Uzbekistan in Kyrgyzstan.',
        'content': (
            '<p>Built by our team, <strong>EnkiVision</strong> won <strong>1st Place</strong> at the National Semi-Finals during <strong>M360 Eurasia</strong> in Samarkand on May 21, 2026, and represented Uzbekistan at the <strong>International Grand Finals</strong> at Lake Issyk-Kul, Kyrgyzstan on June 26, 2026.</p>'
            '<h2>Online Map Monitoring</h2>'
            '<p>EnkiVision combines Sentinel-2 and Landsat satellite imagery into a clean interactive map dashboard so specialists can track field irrigation status, shoreline changes, and seasonal water dynamics in real time.</p>'
            '<h2>Who Was in the Semi-Final</h2>'
            '<p>Five Uzbek teams competed in the regional hackathon semi-final held during <strong>GSMA M360 Eurasia 2026</strong>: ECOFEED (Bukhara), SolarMatch UZ (Samarkand), EnkiVision (Nukus), AquaTrace (Tashkent) and Eco-life (Tashkent). The jury singled out EnkiVision for using satellite data to calculate the exact irrigation needs of crops and cut water waste. The winners went on to the regional final in Issyk-Kul, Kyrgyzstan, competing for a total prize pool of <strong>$5,000</strong>.</p>'
            '<aside class="article-sources"><h2>Sources</h2>'
            '<p>This information was also published by official and independent outlets:</p>'
            '<ul><li><a href="https://startupbase.uz/en/news/winners-of-the-regional-hackathon-announced-at-gsm" target="_blank" rel="noopener"><span class="src-outlet">Startupbase.uz</span><span class="src-title">Winners of the regional hackathon announced at GSMA M360 Eurasia 2026</span></a></li></ul></aside>'
        ),

        'title_uz': 'EnkiVision: Samarqandda 1-o‘rin va Issiqko‘ldagi Xalqaro Grand-final',
        'subtitle_uz': 'GIZ va ITU xalqaro tanlovida O‘zbekiston sharafini himoya qilgan onlayn monitoring tizimi.',
        'excerpt_uz': 'Dalalar va suv havzalarini xaritada onlayn kuzatuvchi EnkiVision tizimimiz Samarqandda 1-o‘rinni olib, xalqaro finalga chiqdi.',
        'content_uz': (
            '<p>Jamoamiz yaratgan <strong>EnkiVision</strong> platformasi 2026-yil 21-may kuni Samarqanddagi <strong>M360 Eurasia</strong> anjumanida <strong>1-o‘rinni</strong> egalladi va 26-iyun kuni Qirg‘izistonning Issiqko‘l bo‘yidagi <strong>Xalqaro Grand-finalda</strong> O‘zbekiston nomidan qatnashdi.</p>'
            '<h2>Xaritada qulay nazorat</h2>'
            '<p>Platforma sun’iy yo‘ldosh tasvirlarini interaktiv xaritada ko‘rsatib, ekin maydonlari, sug‘orish talabi va suv resurslari o‘zgarishini onlayn kuzatish imkonini beradi.</p>'
            '<h2>Yarim finalda kimlar bellashdi</h2>'
            '<p><strong>GSMA M360 Eurasia 2026</strong> doirasidagi mintaqaviy xakaton yarim finalida O‘zbekistonning beshta jamoasi qatnashdi: ECOFEED (Buxoro), SolarMatch UZ (Samarqand), EnkiVision (Nukus), AquaTrace (Toshkent) va Eco-life (Toshkent). Hakamlar EnkiVision’ni sun’iy yo‘ldosh ma’lumotlari asosida ekinlarning sug‘orish ehtiyojini aniq hisoblab, suv isrofini kamaytirgani uchun birinchi o‘ringa munosib ko‘rdi. G‘oliblar Qirg‘izistonning Issiqko‘l shahridagi mintaqaviy finalda jami <strong>5 000 AQSh dollari</strong> mukofot jamg‘armasi uchun bellashdi.</p>'
            '<aside class="article-sources"><h2>Manbalar</h2>'
            '<p>Ushbu ma’lumotlar rasmiy va mustaqil manbalarda ham e’lon qilingan:</p>'
            '<ul><li><a href="https://startupbase.uz/en/news/winners-of-the-regional-hackathon-announced-at-gsm" target="_blank" rel="noopener"><span class="src-outlet">Startupbase.uz</span><span class="src-title">Winners of the regional hackathon announced at GSMA M360 Eurasia 2026</span></a></li></ul></aside>'
        ),

        'title_ru': 'EnkiVision: 1-е место в Самарканде и Международный финал на Иссык-Куле',
        'subtitle_ru': 'Онлайн-карта мониторинга полей и водных ресурсов Центральной Азии при поддержке GIZ и ITU.',
        'excerpt_ru': 'Платформа EnkiVision победила на полуфинале M360 Eurasia в Самарканде и представила Узбекистан в Кыргызстане.',
        'content_ru': (
            '<p>Разработанная нами система <strong>EnkiVision</strong> заняла <strong>1-е место</strong> на национальном этапе <strong>M360 Eurasia</strong> в Самарканде и представила Узбекистан в <strong>Международном Гранд-финале</strong> на озере Иссык-Куль.</p>'
            '<h2>Наглядный контроль на карте</h2>'
            '<p>Платформа выводит актуальные спутниковые данные на интерактивную карту, позволяя отслеживать состояние полей, потребность в поливе и динамику водоёмов.</p>'
            '<h2>Кто вышел в полуфинал</h2>'
            '<p>В полуфинале регионального хакатона в рамках <strong>GSMA M360 Eurasia 2026</strong> соревновались пять команд из Узбекистана: ECOFEED (Бухара), SolarMatch UZ (Самарканд), EnkiVision (Нукус), AquaTrace (Ташкент) и Eco-life (Ташкент). Жюри отдало первое место EnkiVision — за точный расчёт потребности посевов в поливе по спутниковым данным и экономию воды. Победители представили Узбекистан в региональном финале на Иссык-Куле (Кыргызстан) с общим призовым фондом <strong>5 000 долларов США</strong>.</p>'
            '<aside class="article-sources"><h2>Источники</h2>'
            '<p>Эта информация также опубликована в официальных и независимых источниках:</p>'
            '<ul><li><a href="https://startupbase.uz/en/news/winners-of-the-regional-hackathon-announced-at-gsm" target="_blank" rel="noopener"><span class="src-outlet">Startupbase.uz</span><span class="src-title">Winners of the regional hackathon announced at GSMA M360 Eurasia 2026</span></a></li></ul></aside>'
        ),
    },
    {
        'slug': 'guardy-proactive-android-cybersecurity',
        'published_date': date(2026, 3, 26),
        'read_time': 3,
        'static_cover': 'images/projects/brand-powered.webp',
        'category': 'Security',
        'category_uz': 'Xavfsizlik',
        'category_ru': 'Безопасность',

        'title': 'GuarDy Wins 1st Place at AI Hackathon: Protecting Android Users from Harmful APKs',
        'subtitle': 'Scanning suspicious APK files in real time before they can harm a user’s phone.',
        'excerpt': 'At the Nukus State Technical University AI Hackathon, our team won 1st Place with the GuarDy mobile security shield.',
        'content': (
            '<p>On March 26, 2026, our team won <strong>1st Place</strong> at the <strong>AI Hackathon</strong> hosted by Nukus State Technical University with <strong>GuarDy</strong>.</p>'
            '<h2>Stopping Threats Early</h2>'
            '<p>Fake banking and scam APK files shared in messengers often steal SMS data right after installation. GuarDy inspects permissions, digital signatures, and internal code structure before installation to keep smartphones safe.</p>'
        ),

        'title_uz': 'AI Hackathon tanlovida 1-o‘rin: GuarDy mobil himoya dasturi',
        'subtitle_uz': 'Zararli APK fayllarni telefonga o‘rnatilishidan oldin aniqlaydigan xavfsizlik tizimi.',
        'excerpt_uz': 'Nukus davlat texnika universitetidagi AI Hackathon tanlovida jamoamiz GuarDy loyihasi bilan 1-o‘rinni qo‘lga kiritdi.',
        'content_uz': (
            '<p>2026-yil 26-mart kuni Nukus davlat texnika universitetida o‘tkazilgan <strong>AI Hackathon</strong> musobaqasida jamoamiz <strong>GuarDy</strong> loyihasi bilan <strong>1-o‘rinni</strong> egalladi.</p>'
            '<h2>Telefonlarni viruslardan oldindan asrash</h2>'
            '<p>Messenjerlarda tarqaladigan soxta APK dasturlar bank kartalari va SMS kodlarga xavf tug‘diradi. GuarDy bunday fayllarni o‘rnatilishidan oldin tekshirib, xavfli dasturlarni avtomatik bloklaydi.</p>'
        ),

        'title_ru': '1-е место на AI Hackathon: защита смартфонов GuarDy',
        'subtitle_ru': 'Проверка подозрительных APK-файлов на вирусы и мошенничество до установки на телефон.',
        'excerpt_ru': 'Команда FunDev заняла 1-е место на AI Hackathon в Нукусе с системой защиты Android-устройств GuarDy.',
        'content_ru': (
            '<p>26 марта 2026 года на конкурсе <strong>AI Hackathon</strong> в Нукусском государственном техническом университете наша команда заняла <strong>1-е место</strong> с проектом <strong>GuarDy</strong>.</p>'
            '<h2>Защита до запуска файла</h2>'
            '<p>Вредоносные APK-файлы из мессенджеров часто воруют SMS и банковские данные. GuarDy проверяет разрешения и код файла ещё до установки, блокируя опасные программы.</p>'
        ),
    },
    {
        'slug': 'study-ai-adaptive-learning-platform',
        'published_date': date(2025, 12, 25),
        'read_time': 4,
        'static_cover': 'images/projects/study-ai.webp',
        'category': 'AI & EdTech',
        'category_uz': 'AI va ta’lim',
        'category_ru': 'ИИ и образование',

        'title': 'StudyAi Wins “Best Platform” & 30,000,000 UZS at InnovAItion Hack',
        'subtitle': 'An online platform where anyone can generate a custom interactive course in seconds.',
        'excerpt': 'Awarded 2nd Place in Best Platform and 30M UZS at IT Park Karakalpakstan — explore StudyAi at study-ai.uz.',
        'content': (
            '<p>On December 25, 2025, at the Republican <strong>InnovAItion Hack</strong> at <strong>IT Park Karakalpakstan</strong>, our platform <strong>StudyAi</strong> (<a href="https://study-ai.uz" target="_blank" rel="noopener">study-ai.uz</a>) earned <strong>2nd Place in the Best Platform category</strong> and a <strong>30,000,000 UZS</strong> award.</p>'
            '<h2>Learn Any Topic Faster</h2>'
            '<p>Users simply type what they want to master — from Python basics to IELTS Writing — and StudyAi creates structured lessons, daily quests, and interactive quizzes tailored to their level.</p>'
            '<h2>About the Competition</h2>'
            '<p><strong>InnovAItion Hack-2025</strong> was held as the <strong>Chairman’s Cup of the Jokargy Kenes</strong> (Supreme Council) of the Republic of Karakalpakstan, together with <strong>IT Park Karakalpakstan</strong>. The hackathon itself ran on 28–29 November 2025 in the new <em>Jaslar orayı</em> (Youth Centre) building in Nukus, bringing together young developers from across the republic.</p>'
            '<aside class="article-sources"><h2>Sources</h2>'
            '<p>This information was also published by official and independent outlets:</p>'
            '<ul><li><a href="https://t.me/ITPark_Kr/3994" target="_blank" rel="noopener"><span class="src-outlet">IT Park Karakalpakstan (Telegram), 27.11.2025</span><span class="src-title">InnavAItion Hack-2025 — Joqarı Keńes Baslıǵı kubogı</span></a></li><li><a href="https://t.me/ITPark_Kr/4006" target="_blank" rel="noopener"><span class="src-outlet">IT Park Karakalpakstan (Telegram), 01.12.2025</span><span class="src-title">Innovation HACK-2025: Iqtidorli yoshlar bellashuvi</span></a></li></ul></aside>'
        ),

        'title_uz': '«InnovAItion Hack» tanlovida 30 000 000 so‘m mukofot: StudyAi platformasi',
        'subtitle_uz': 'Istalgan mavzuda shaxsiy o‘quv kurslari va testlarni avtomatik yaratib beradigan sayt.',
        'excerpt_uz': 'IT Park Qoraqalpog‘istonda o‘tkazilgan respublika xakatonida StudyAi (study-ai.uz) 30 mln so‘m mukofotni qo‘lga kiritdi.',
        'content_uz': (
            '<p>2025-yil 25-dekabr kuni <strong>IT Park Qoraqalpog‘iston</strong> majmuasida o‘tkazilgan Respublika <strong>InnovAItion Hack</strong> tanlovida <strong>StudyAi</strong> (<a href="https://study-ai.uz" target="_blank" rel="noopener">study-ai.uz</a>) loyihamiz <em>«Eng yaxshi platforma»</em> yo‘nalishida <strong>2-o‘rin</strong> va <strong>30 000 000 so‘m</strong> mukofotga sazovor bo‘ldi.</p>'
            '<h2>Istalgan fanni oson o‘rganing</h2>'
            '<p>Foydalanuvchi o‘zi o‘rganmoqchi bo‘lgan mavzuni yozadi — tizim esa bir necha soniyada tayyor darslar, kunlik topshiriqlar va testlarni tuzib beradi.</p>'
            '<h2>Tanlov haqida</h2>'
            '<p><strong>InnovAItion Hack-2025</strong> Qoraqalpog‘iston Respublikasi <strong>Jo‘qorg‘i Kengesi Raisi kubogi</strong> sifatida <strong>IT Park Qoraqalpog‘iston</strong> bilan hamkorlikda o‘tkazildi. Xakatonning o‘zi 2025-yil 28–29-noyabr kunlari Nukusdagi yangi <em>«Jaslar orayı»</em> (Yoshlar markazi) binosida bo‘lib o‘tdi va respublikaning iqtidorli yosh dasturchilarini bir joyga jamladi.</p>'
            '<aside class="article-sources"><h2>Manbalar</h2>'
            '<p>Ushbu ma’lumotlar rasmiy va mustaqil manbalarda ham e’lon qilingan:</p>'
            '<ul><li><a href="https://t.me/ITPark_Kr/3994" target="_blank" rel="noopener"><span class="src-outlet">IT Park Karakalpakstan (Telegram), 27.11.2025</span><span class="src-title">InnavAItion Hack-2025 — Joqarı Keńes Baslıǵı kubogı</span></a></li><li><a href="https://t.me/ITPark_Kr/4006" target="_blank" rel="noopener"><span class="src-outlet">IT Park Karakalpakstan (Telegram), 01.12.2025</span><span class="src-title">Innovation HACK-2025: Iqtidorli yoshlar bellashuvi</span></a></li></ul></aside>'
        ),

        'title_ru': 'Приз 30 000 000 сум на республиканском InnovAItion Hack: платформа StudyAi',
        'subtitle_ru': 'Онлайн-сервис генерации персональных курсов, заданий и квизов по любой теме.',
        'excerpt_ru': 'Платформа StudyAi (study-ai.uz) завоевала премию «Лучшая платформа» и 30 млн сум в IT Park Karakalpakstan.',
        'content_ru': (
            '<p>25 декабря 2025 года на республиканском хакатоне <strong>InnovAItion Hack</strong> в <strong>IT Park Karakalpakstan</strong> наш проект <strong>StudyAi</strong> (<a href="https://study-ai.uz" target="_blank" rel="noopener">study-ai.uz</a>) получил <strong>2-е место в номинации «Лучшая платформа»</strong> и приз <strong>30 000 000 сум</strong>.</p>'
            '<h2>Персональное обучение за секунды</h2>'
            '<p>Достаточно ввести нужную тему — от программирования до подготовки к IELTS — и платформа автоматически соберёт пошаговый курс с уроками и проверочными тестами.</p>'
            '<h2>О конкурсе</h2>'
            '<p><strong>InnovAItion Hack-2025</strong> прошёл как <strong>Кубок Председателя Жокаргы Кенеса</strong> Республики Каракалпакстан совместно с <strong>IT Park Karakalpakstan</strong>. Сам хакатон состоялся 28–29 ноября 2025 года в новом здании <em>«Jaslar orayı»</em> (Молодёжный центр) в Нукусе и собрал талантливых молодых разработчиков со всей республики.</p>'
            '<aside class="article-sources"><h2>Источники</h2>'
            '<p>Эта информация также опубликована в официальных и независимых источниках:</p>'
            '<ul><li><a href="https://t.me/ITPark_Kr/3994" target="_blank" rel="noopener"><span class="src-outlet">IT Park Karakalpakstan (Telegram), 27.11.2025</span><span class="src-title">InnavAItion Hack-2025 — Joqarı Keńes Baslıǵı kubogı</span></a></li><li><a href="https://t.me/ITPark_Kr/4006" target="_blank" rel="noopener"><span class="src-outlet">IT Park Karakalpakstan (Telegram), 01.12.2025</span><span class="src-title">Innovation HACK-2025: Iqtidorli yoshlar bellashuvi</span></a></li></ul></aside>'
        ),
    },
    {
        'slug': 'heald-clinical-ai-healthtech',
        'published_date': date(2025, 10, 6),
        'read_time': 4,
        'static_cover': 'images/projects/heald.webp',
        'category': 'HealthTech',
        'category_uz': 'Tibbiyot',
        'category_ru': 'МедТех',

        'title': 'HealD at the Nukus AI HealthTech Hackathon: Simple Health Tracking & Doctor Reports',
        'subtitle': 'Helping patients log glucose and health readings while generating clean PDF charts for doctors.',
        'excerpt': 'Our team’s debut project placed Top-4 at the Nukus AI HealthTech Hackathon — live at heald.vercel.app.',
        'content': (
            '<p>On October 6, 2025, our team debuted at the <strong>AI HealthTech Hackathon</strong> in Nukus, placing <strong>4th overall</strong> with <strong>HealD</strong> (<a href="https://heald.vercel.app" target="_blank" rel="noopener">heald.vercel.app</a>).</p>'
            '<h2>Clear Charts for Patients and Doctors</h2>'
            '<p>HealD makes it easy to log daily glucose, weight, and health indicators, visualizes trends on clean charts, and exports a structured 28-day PDF summary ready for a doctor visit.</p>'
            '<h2>About the Hackathon</h2>'
            '<p>The <strong>HealthTech AI Hackathon</strong> opened in Nukus on 2 October 2025 as the first stage of a national series of AI hackathons running across all 14 regions of Uzbekistan. More than 100 participants in 26 teams — IT and medical students, young doctors and healthcare specialists — worked on digital solutions for the health system. It was organised by the Ministry of Health and the Ministry of Digital Technologies together with IT Park Uzbekistan, Uzinfocom, the Youth Affairs Agency and the Jokargy Kenes of Karakalpakstan; the best ideas receive grants, acceleration and incubation support.</p>'
            '<aside class="article-sources"><h2>Sources</h2>'
            '<p>This information was also published by official and independent outlets:</p>'
            '<ul><li><a href="https://kun.uz/news/2025/10/03/nukusda-sogliqni-saqlash-sohasida-ai-hackathon-boshlandi" target="_blank" rel="noopener"><span class="src-outlet">Kun.uz, 03.10.2025</span><span class="src-title">Nukusda sog‘liqni saqlash sohasida AI Hackathon boshlandi</span></a></li></ul></aside>'
        ),

        'title_uz': 'Nukusdagi AI HealthTech xakatonida HealD loyihasi: salomatlik kundaligi',
        'subtitle_uz': 'Kunlik ko‘rsatkichlarni grafikda kuzatish va shifokor uchun tayyor PDF hisobot olish tizimi.',
        'excerpt_uz': 'Jamoamizning ilk musobaqadagi loyihasi HealD (heald.vercel.app) kuchli to‘rtlikdan joy oldi.',
        'content_uz': (
            '<p>2025-yil 6-oktabr kuni Nukusdagi <strong>AI HealthTech Hackathon</strong> tanlovida jamoamiz <strong>HealD</strong> (<a href="https://heald.vercel.app" target="_blank" rel="noopener">heald.vercel.app</a>) platformasi bilan <strong>4-o‘rinni</strong> egalladi.</p>'
            '<h2>Bemor va shifokor uchun qulay grafiklar</h2>'
            '<p>Foydalanuvchi qand miqdori va vazn ko‘rsatkichlarini kiritib boradi, tizim esa o‘zgarishlarni tushunarli chizmalarda ko‘rsatib, 28 kunlik tayyor PDF hisobotni yuklab beradi.</p>'
            '<h2>Xakaton haqida</h2>'
            '<p><strong>HealthTech AI Hackathon</strong> 2025-yil 2-oktabr kuni Nukusda boshlandi — bu O‘zbekistonning barcha 14 hududida o‘tkaziladigan milliy AI xakatonlar turkumining birinchi bosqichi. Unda 26 ta jamoadan iborat 100 dan ortiq ishtirokchi — IT va tibbiyot talabalari, yosh shifokorlar va sog‘liqni saqlash mutaxassislari — tibbiyot uchun raqamli yechimlar ustida ishladi. Tanlovni Sog‘liqni saqlash vazirligi va Raqamli texnologiyalar vazirligi IT Park, Uzinfocom, Yoshlar ishlari agentligi va Qoraqalpog‘iston Jo‘qorg‘i Kengesi bilan birga tashkil etdi; eng yaxshi g‘oyalar grant, akseleratsiya va inkubatsiya ko‘magini oladi.</p>'
            '<aside class="article-sources"><h2>Manbalar</h2>'
            '<p>Ushbu ma’lumotlar rasmiy va mustaqil manbalarda ham e’lon qilingan:</p>'
            '<ul><li><a href="https://kun.uz/news/2025/10/03/nukusda-sogliqni-saqlash-sohasida-ai-hackathon-boshlandi" target="_blank" rel="noopener"><span class="src-outlet">Kun.uz, 03.10.2025</span><span class="src-title">Nukusda sog‘liqni saqlash sohasida AI Hackathon boshlandi</span></a></li></ul></aside>'
        ),

        'title_ru': 'Проект HealD на AI HealthTech Hackathon: удобный дневник здоровья',
        'subtitle_ru': 'Отслеживание уровня глюкозы на графиках и выгрузка готового PDF-отчёта для врача.',
        'excerpt_ru': 'Дебютный проект команды HealD (heald.vercel.app) вошёл в четвёрку лучших на хакатоне в Нукусе.',
        'content_ru': (
            '<p>6 октября 2025 года наша команда дебютировала на <strong>AI HealthTech Hackathon</strong> в Нукусе и заняла <strong>4-е место</strong> с сервисом <strong>HealD</strong> (<a href="https://heald.vercel.app" target="_blank" rel="noopener">heald.vercel.app</a>).</p>'
            '<h2>Понятная аналитика для врача и пациента</h2>'
            '<p>Сервис позволяет быстро записывать показатели глюкозы и веса, следить за динамикой на графиках и скачивать готовый PDF-отчёт за 28 дней перед приёмом у врача.</p>'
            '<h2>О хакатоне</h2>'
            '<p><strong>HealthTech AI Hackathon</strong> стартовал в Нукусе 2 октября 2025 года как первый этап национальной серии ИИ-хакатонов во всех 14 регионах Узбекистана. Более 100 участников в 26 командах — студенты IT- и медицинских вузов, молодые врачи и специалисты здравоохранения — разрабатывали цифровые решения для системы здравоохранения. Организаторами выступили Минздрав и Министерство цифровых технологий совместно с IT Park, Uzinfocom, Агентством по делам молодёжи и Жокаргы Кенесом Каракалпакстана; лучшие идеи получают гранты, акселерацию и поддержку инкубации.</p>'
            '<aside class="article-sources"><h2>Источники</h2>'
            '<p>Эта информация также опубликована в официальных и независимых источниках:</p>'
            '<ul><li><a href="https://kun.uz/news/2025/10/03/nukusda-sogliqni-saqlash-sohasida-ai-hackathon-boshlandi" target="_blank" rel="noopener"><span class="src-outlet">Kun.uz, 03.10.2025</span><span class="src-title">Nukusda sog‘liqni saqlash sohasida AI Hackathon boshlandi</span></a></li></ul></aside>'
        ),
    },
]

class Command(BaseCommand):
    help = "Seeds official FunDev multilingual articles."

    def handle(self, *args, **options):
        created_count = 0
        updated_count = 0
        for data in ARTICLES:
            slug = data['slug']
            defaults = {k: v for k, v in data.items() if k != 'slug'}
            defaults['is_published'] = True
            _, created = Post.objects.update_or_create(slug=slug, defaults=defaults)
            if created:
                created_count += 1
            else:
                updated_count += 1
        self.stdout.write(
            self.style.SUCCESS(f"FunDev articles synced: {created_count} created, {updated_count} updated.")
        )

# VARiM — что работает (живой файл)

Обновляет вечерний отчёт, читает утренняя задача. Держать коротким: не больше ~80 строк.
Каждый день вечерний отчёт переписывает разделы «Правила на завтра» и «Счёт форматов», а в «Журнал» добавляет одну строку сверху.

## Неделя до 2026-12-06 — правила (недельный отчёт 23–29.11, reports/week-2026-11-23.md)
1. **Verdict — только TikTok (1–2 в неделю), в IG не публиковать.** IG 18 просм., пропуск 96%; TikTok 117. Второй слот IG — Score Quiz или 3 Stats.
2. **3 Stats — первая секунда как у Quiz** (вопрос/слот счёта в 1-м кадре, статистика со 2-й с). Цель IG: пропуск ≤ 85% (сейчас 88.0%), ср. время ≥ 3 с (сейчас 2.0). Quiz цель уже держит: 79.6%, 3.3 с.
3. **Баннер итога в ленту IG — только Reel 8 с** (`engine/slideshow.sh` из result_feed.jpg). Фото — только IG Story, Threads, Pinterest. 17 фото-баннеров = 41 просмотр (2.4). Цель ≥ 15 на итог.
4. **Каждая карусель → видео-слайдшоу в TikTok в тот же день** (тест 23.11 — 112, порог 100+ пройден; сделано 1 из 4).
5. **Threads: до 2 превью в день.** Превью 7.5 = итоги 7.1. Первая строка — факт-контраст («United are 19th…», «Chelsea lost 4–1 at home…» — 13–16), не «Exact score, called» (0–1).

## Правила на завтра (утренняя задача применяет их и перечисляет в сообщении на согласование)

1. **Публиковать каждый день** (новое 22.11): 22.11 не вышло ни одного поста — потерян день теста. Если к 12:00 нет «да» от пользователя, отправить повторное напоминание с готовым планом.
2. **График:** первый матч — сразу после «да» (≈+10 мин), следующие — через 1 час. Внутри часа: TikTok + IG Reel → +5 мин IG Story → +15 мин Threads → +30 мин Pinterest. **Ограничение «не раньше 17:00» снято 22.11:** за ~32 ч дневные рилсы 21.11 (58/77, сред. 67.5) догнали вечерние 20.11 (48–94, сред. 68.7) — время влияет только на скорость набора.
3. **Первая секунда — движение** (шаблоны обновлены 22.11, ещё не публиковались): tpl_quiz (счёт-слот, щиты влетают) и tpl_top3 (крупная дуэль щитов, прогресс-бар). Завтра выпустить 1 Score Quiz + 1 3 Stats на новых шаблонах. Проверка: IG пропуск 3 с < 85% (сейчас Quiz 81.9%, 3 Stats 88.8%).
4. **Итоги матчей в IG — Reel 7–12 с, не фото** (с 21.11, не сделано): 7 фото-итогов — 2.0 просмотра в среднем, рилсы — 28–90. Картинка — только IG Story, Threads, Pinterest.
5. **Матчи и форматы:** только топ-лиги Европы (+ Лига чемпионов), Бразилия — только если их нет (топ-лиги 48–94 vs Бразилия 14–50). Score Quiz — минимум 1 в день (IG 90, лучший пропуск). 3 Stats — максимум 1 (TikTok 124, лучший там). Verdict 12 — не больше 1 (IG 28) (отменено: с 30.11 Verdict только в TikTok, IG 18 / пропуск 96% за неделю 23–29.11). **TikTok — только видео:** фото-карусель итогов 27 против 114–122 у видео того же дня.
6. (отменено: неделя 23–29.11 — превью 7.5 = итоги 7.1, «Exact score, called» 0–1; см. «Неделя до 2026-12-06» п.5) ~~**Threads — итоги с цифрой/утверждением в первой строке, превью максимум 1 в день:**~~ итоги 13.0 (7) vs превью 3.1 (14); «Exact score, called 🎯 Lazio 3–0» — 51. Только картинки. TikTok — правила модерации ниже.

Снято 22.11: «рилсы-превью не раньше 17:00» (см. п.2), «проверить, что TikTok-пост появился» — посты 21.11 появились. Снято 21.11: «вопрос в первой строке Threads», «хук крупно в 1-м кадре» как достаточная мера.

## Счёт форматов (накопительно, значения на вечер 22.11)

| Формат | Роликов | IG просмотры (сред.) | IG пропуск 3 с (сред.) | IG ср. время | TikTok просмотры (сред.) |
|---|---|---|---|---|---|
| Score Quiz | 3 | 90 | 81.9% | 3.0 с (14% от 21 с) | 100 (3) |
| 3 Stats | 3 | 77 | 88.8% | 2.9 с (14%) | 124 (3) |
| Underdog Story | 1 | 64 | 91.7% | 2.7 с (13%) | 144 |
| Verdict 12 (6 v1 + 1 v2) | 7 | 28 | 86.2% (v2: 80%) | 2.7 с (22% от 12 с) | 115 (5) |
| Карусель | 2 | 5.5 | — | — | 27 (1, итоги) |
| Итог-фото | 7 | 2.0 | — | — | Threads 13.0 |

## Журнал (новые сверху, одна строка на день)

- 2026-11-22 (вечер) — постов 22.11 нет ни на одной площадке (шаблоны «первая секунда — движение» обновлены утром, но не опубликованы). Добор 21.11: IG Liverpool Quiz 58, Atalanta 3 Stats 77 — дневные рилсы догнали вечерние; TikTok 21.11 появился: Liverpool 122, Atalanta 114, фото-карусель итогов 27; Threads Lazio 51. Pinterest 0. Подписчики IG 27, Threads 1, Pinterest 2. Комментариев 0.
- 2026-11-21 (вечер) — Quiz Liverpool 36 (пропуск 87.9%) и 3 Stats Atalanta 50 (95.7% — хук в 1-м кадре не помог) вышли в 13–14 ч, медленнее вечерних. 20.11 добрали: Gladbach 93, City 63, Chelsea v2 47. 5 фото-итогов в IG — 1–5 просм., карусель-итоги 1. Threads: итог Lazio «Exact score, called» — 48 (рекорд), остальные 0–8. TikTok 21.11 в Metricool нет; 20.11 City 107, Gladbach 43. Pinterest новые пины 0. Подписчики IG 27, Threads 1. Комментариев 0.
- 2026-11-20 (вечер) — топ-лиги + новые хуки: IG 92 на 3 рилса за 2.5–4.5 ч (vs 18 вчера). Quiz Gladbach 48 (пропуск 79.5%), 3 Stats City 38 (пропуск 94.6% — общий заголовок в 1-м кадре), Verdict v2 Chelsea 6 (пропуск 66.7%), карусель Big 5 3. 19.11 выросли до 13–25. TikTok 19.11 54–66 (ниже 18.11), 20.11 н/д, Bayern так и не появился. Threads 20.11 0–1. Pinterest: первые показы у пинов 16–17.11. Подписчики IG 27, Threads 1. Комментариев 0.
- 2026-11-19 (вечер) — Verdict 12 с хуками-вопросами (São Paulo–Flu, Bayern–Köln, Athletic–Espanyol), старт 17:52: IG 18 на 3 рилса через 2–4 ч, пропуск 80–86%, ср. время 1.1–2.3 с — вопрос в подписи не помог, т.к. ответ модели в том же первом кадре. TikTok Bayern завис на модерации, остальные TikTok 19.11 ещё без статистики. Threads 19 (картинки 9–10, видео 0). 18.11 добрали: IG 78, TikTok 370. Подписчики IG 27, Threads 1 (без изменений). Комментариев 0.
- 2026-11-18 (вечер) — Verdict 12, 3 матча Бразилии: IG 49 просмотров на 3 рилса (vs 273 на 17.11), пропуск 81–100%, но Flamengo держал 6.9 с из 12. TikTok 86 (нормально для 1-го дня). Threads 0, Pinterest пинов не видно. Подписчики: IG 27, Threads 1. Комментариев 0. Правило «вопрос в первом кадре» и «топ-лиги» — новые.
- 2026-11-18 — по просьбе пользователя добавлен новый формат **Verdict 12** (tpl_verdict.html): 12 с вместо 21, вердикт модели с первого кадра, цвета команд, новая музыка phonk 140 BPM (sound_verdict.wav). Все 3 ролика дня — в этом формате. Сравнивать с прежними форматами по пропуску 3 с и ср. времени просмотра (в долях от длины ролика).

- 2026-11-17 — первый день: 3 матча Лиги наций. Quiz лучший по просмотрам, 3 Stats — по времени просмотра, Underdog хуже всех. Лайков/комментариев 0. Threads 2–5 просмотров. Pinterest 0 показов (нормально для первого дня). Windsor на пробном тарифе — при ошибке брать статистику из Metricool.

## 2026-11-19 — фирменный баннер итога матча (утверждён пользователем)
- Итог матча публикуем СРАЗУ после финального свистка (~30 мин), не на следующий день — на следующий день уже поздно.
- Стиль утверждён: `engine/poster_result.html` (v3: ткань в цветах команд, шрифт Big Shoulders, щиты с кодами, блок Model check). Рендер: `python3 engine/shot_result.py engine/data/<slug>.json` → `result_feed.jpg` (1080×1350) и `result_story.jpg` (1080×1920).
- Поля JSON: slug, home, away, code{home,away}, colors{home,away}, league, round, venue, date, final, probs, pick, pickOk, score, story.short (одна строка о матче, только факты из 2 источников).
- Без реальных гербов и логотипов клубов/федераций — только щиты с кодами.
- Публикация: Instagram пост + Story, Threads, Pinterest. Дальше — анимация в этом же стиле для TikTok/Reels.
- Другие форматы: `tpl_paper.html` (газета, lo-fi музыка `sound_paper.wav`) — запасной стиль для разнообразия.

## 2026-11-19 вечер — TikTok: ролик Bayern — Köln застрял на модерации (AWAITING_CONFIRMATION)
- Остальные TikTok того же шаблона прошли → причина не в описании/хештегах, а в автомодерации видео (похоже на «ставки»).
- Правила для TikTok с 20.11 (Instagram/Threads/Pinterest без изменений):
  - подача как футбольная аналитика: «Who's the favourite?», «By the numbers», статистика и форма; в TikTok-подписи и title не использовать слова pick, verdict, tip, bet, odds;
  - в TikTok чередовать: 1 ролик-прогноз максимум в день, остальное — итоги матчей (баннер/анимация в стиле poster_result), квиз «угадай счёт», «3 facts before…»;
  - заблокированный ролик никогда не перезаливать.
- Если TikTok снова отклонит — фиксировать в отчёте: какой матч, формат, текст на экране.

## 2026-11-20 — подписи и хештеги (решение пользователя)
- Хештеги команд НЕ ставим. Только лига + общие:
  - Instagram: #<Лига> #football #soccer + 2 по формату (#footballpredictions / #scoreprediction / #footballstats);
  - TikTok: #<Лига> #football #soccer + 1 по формату (#footballquiz / #footballstats);
  - Threads: только #<Лига>; Pinterest: #<Лига> #football #FootballPredictions + 1 по формату.
- Подпись Instagram: 1) крючок-факт с цифрой, 2) вопрос/интрига, пустая строка, 3) призыв «Comment your score below 👇 / We'll check after full time», 4) «Full preview: link in bio · Model estimate, not a guarantee. 18+», 5) хештеги. Без полного расклада процентов в подписи — ответ модели в ролике.
- Ночная задача баннеров итогов 20.11 — тоже по этим правилам.

## 2026-11-20 — карусели в Instagram (решение пользователя: разбавлять ленту)
- Шаблон `engine/carousel.html` + `python3 engine/shot_carousel.py data/<slug>.json` → out/<slug>/slide_N.jpg (1080×1350). Типы слайдов: cover / match / cta (пример: data/carousel-sat21.json).
- Баланс ленты в день: 2 Reels + 1 карусель или пост-картинка + баннеры итогов вечером.
- Карусели 3–4 в неделю: «Weekend preview / Big 5» (пт или сб), «Model scorecard» (раз в неделю, честно ✓/✗), «Form check».
- Публикация: Instagram POST с несколькими media + тот же набор в Threads через 15 мин.

## 2026-11-20 — план роста (пользователь доверил стратегию)
Цель: лайки, подписки, взаимодействия. Автоматически с 21.11:
1. Петля вовлечения: каждый прогноз зовёт оставить счёт в комментариях → баннер итога ночью говорит «Who called it? Check the comments» → в «Model scorecard» (пн) упоминаем, сколько подписчиков угадали. Призыв к сохранению в каруселях.
2. Рубрики по дням (узнаваемость): Пн — Model scorecard (карусель), Вт/Ср — Form check или 3 facts, Чт — квиз, Пт — Weekend Big 5 (карусель), Сб/Вс — итоги матчей вечером.
3. Тест Trial Reels (instagramData.type TRIAL_REEL) — 1 в день для охвата неподписчиков; сравнивать в отчёте.
4. Тест трендовой музыки Instagram (audioConfiguration, audioVolume ~30, videoVolume 100) на 1 Reel в день против нашей музыки.
5. Вечерний отчёт: главные метрики — сохранения, репосты, подписки с поста, комментарии; лайки вторично.
Нужно от пользователя (вручную): опрос-стикер в сторис 1/X/2, ответы на комментарии в первый час, закрепить карусель Big 5 и будущий scorecard.

## 2026-11-21 — TikTok: фото-карусели (решение пользователя)
- Карусели публиковать и в TikTok (photo mode): тот же набор slide_N.jpg, provider tiktok, tiktokData {title, autoAddMusic:true, photoCoverIndex:0}. Подпись — по правилам TikTok (аналитика, без pick/verdict/tip/bet/odds).
- В TikTok в первую очередь карусели-ИТОГИ (results, scorecard, form check) — они безопасны для модерации. Карусель с процентами на будущие матчи считается прогнозом (лимит 1 прогноз в день).
- TikTok Stories через Metricool/API не публикуются — только вручную из приложения.
- Первая: карусель «Big 5: how did the model do?» 21.11 в 20:30 — IG + Threads + TikTok (20:35).

## 2026-11-21 — ручная публикация из репозитория (пользователь)
- Пользователь сам забирает файлы из GitHub для TikTok Stories и сторис со стикерами.
- Каждый день класть в `YYYY-MM-DD/manual/` готовые к ручной публикации файлы (1080×1920): баннеры итогов `*-result_story.jpg` и первый слайд карусели-итогов. Имена понятные: `01_<матч>_story.jpg` по порядку публикации.

## 2026-11-23 — по отчёту 22.11
- TikTok фото-карусель итогов: 27 просмотров против 114–122 у видео → карусели в TikTok НЕ публикуем, только IG/Threads.
- 22.11 выпал целиком: утренняя задача не публикует без согласования (старый промпт). До обновления промпта публикации делаются вручную из основной сессии.
- Понедельник = Weekend scorecard (карусель, cover со списком всех матчей через slides[0].rows). 23.11: 4/9.

## 2026-11-23 — автоматизация (решение пользователя)
- Контент публикуется БЕЗ согласования: ежедневная задача 09:37 сама собирает и ставит в Metricool.
- Баннеры итогов — отдельная задача «Баннеры итогов VARiM» (20:17 и 00:17), матчи берёт из разделов «## Итоги на …».
- Отчёт — раз в неделю (понедельник 10:41), не ежедневно. Ежедневно пользователь смотрит сам.

## 2026-11-23 — карусели в TikTok как ВИДЕО-слайдшоу (решение пользователя)
- Фото-карусель в TikTok не публикуем (27 просм.). Вместо неё: `./engine/slideshow.sh <папка со slide_N.jpg> <out.mp4>` → вертикальный ролик ~10 с с музыкой → TikTok как обычное видео (videoCoverMilliseconds 500), через 1–3 ч после карусели в IG.
- Тест 23.11 17:00 (weekend scorecard 4/9). Если просмотры на уровне обычных роликов (100+) — делать для каждой карусели.

## 23.11 — уточнение пользователя (отменяет «ФОКУС»)
- Форматы Score Quiz, 3 Stats, Verdict, «газета» и карусели ОСТАЮТСЯ. Слайдшоу карусели в TikTok — продолжаем тест.
- На стопе только тест трендовой музыки (audioConfiguration / ручной звук TikTok не используем).
- Ритм: ролик 1 (Score Quiz) в 13:00, ролик 2 (3 Stats; Verdict 1–2 раза в неделю; газета 1 раз в неделю) в 17:00; карусель по рубрике дня; баннеры итогов вечером.

## 2026-11-25 — утренняя задача
- 24.11 и 25.11 утренняя задача завершилась «успешно» за ~6 мин, но ничего не выпустила и не написала. День выпущен вручную из основной сессии (квиз Brugge–Liverpool 13:00, 3 Stats Sporting–United 17:00).

## 2026-11-25 — щиты v2 (решение пользователя: «стало круче, профессиональнее»)
- Все шаблоны рисуют щит v2 из `engine/crest.js`: металлическая окантовка, рисунок формы команды, медальон с кодом. Реальные гербы по-прежнему НЕ используем.
- Рисунок берётся из таблицы KITS по коду команды (hoops / stripes / band / halves / sash / plain + второй цвет). Для новой команды с полосатой формой — добавь её код в KITS или задай в data `kit: {home:{pat,c2}, away:{pat,c2}}` (в каруселях — `kit: [{pat,c2},{pat,c2}]` в слайде).
- Светлая основная форма (белый Реал) → тёмный медальон автоматически.

## 2026-11-26 утро — scorecard ЛЧ среды (обещан в карусели 25.11)
- Карусель «UCL Wednesday: X/9» (как carousel-weekend-scorecard): Slavia–Villarreal (Slavia 79%, 2-0), Sabah–Barcelona (Barça 77%, 0-2), Atlético–Viking (Viking 45%, 1-1), Brugge–Liverpool (Brugge 55%, 1-1), Inter–Stuttgart (Inter 61%, 2-1), Lille–Bayern (Bayern 60%, 0-1), PSG–Roma (PSG 68%, 2-0), Shakhtar–Fenerbahçe (Shakhtar 56%, 1-0), Sporting–Man United (Sporting 78%, 2-0). Счёт — 2 независимых источника. IG + Threads в 12:00.
- Sabah – Barcelona · Champions League · KO 2026-11-25 17:45 UTC · code SAB/BAR · colors #3a3f4b/#004d98 · модель 8/15/77, pick Barcelona 77%, точный 0-2 · pinLink https://varim.net/predictions/sabah-fa-vs-barcelona-2026-11-25-1391996802/

## 2026-11-26 — scorecard ЛЧ 25.11 опубликован: 2/9 (Barça ✓, Inter ✓). Утренняя задача снова ничего не сделала — выпущено вручную.

## Итоги на 2026-11-27 / 28
- Nottingham Forest – Chelsea · Premier League · KO 2026-11-27 20:00 UTC · code NFO/CHE · colors #dd0000/#0a4aa0 · venue City Ground · модель 27/24/49, pick Chelsea 49%, точный 1-1 · pinLink https://varim.net/predictions/nottingham-forest-vs-chelsea-2026-11-27-1325420519/
- Hamburger SV – Bayern Munich · Bundesliga · KO 2026-11-28 14:30 UTC · code HSV/BAY · colors #00387b/#dc052d · venue Volksparkstadion · модель 3/7/91, pick Bayern 91%, точный 0-3 · pinLink https://varim.net/predictions/hamburger-sv-vs-bayern-munich-2026-11-28-1340525769/

## 2026-11-30 (Пн) — scorecard Big 5 выходных (обещан в карусели 27.11)
- Hamburg–Bayern (Bayern 91%, 0-3), Real Madrid–Alavés (Real 75%, 2-0), Everton–Liverpool (Liverpool 39%, 1-1), Arsenal–Man City (Arsenal 41%, 1-1), Como–Juventus (Como 44%, 1-0).

## Итоги на 2026-11-28
- Manchester United – Brentford · Premier League · KO 2026-11-28 15:00 UTC · code MUN/BRE · colors #1d1d1d/#e30613 · kit home plain #da291c, away stripes #ffffff · venue Old Trafford · модель 17/19/64, pick Brentford 64%, точный 1-2 · pinLink https://varim.net/predictions/manchester-united-vs-brentford-2026-11-28-1325419668/
- Real Madrid – Alavés · La Liga · KO 2026-11-28 20:00 UTC · code RMA/ALA · colors #f2f2f2/#1f4fa3 · kit home plain #febe10, away stripes #ffffff · venue Bernabéu · модель 75/15/10, pick Real Madrid 75%, точный 2-0 · pinLink https://varim.net/predictions/real-madrid-vs-alaves-2026-11-28-1336470754/

## Напоминание для баннеров итогов (28.11)
- В баннере Forest–Chelsea 27.11 стояли хештеги команд (#NFFC #CFC) — НЕЛЬЗЯ. Только лига + #football #soccer #fulltime.

## Итоги на 2026-11-29
- Everton – Liverpool · Premier League · KO 2026-11-29 12:00 UTC · code EVE/LIV · colors #003399/#c8102e · venue Hill Dickinson Stadium · модель 34/27/39, pick Liverpool 39%, точный 1-1 · pinLink https://varim.net/predictions/everton-vs-liverpool-2026-11-29-1325416264/
- Arsenal – Manchester City · Premier League · KO 2026-11-29 16:30 UTC · code ARS/MCI · colors #ef0107/#5fa8d8 · venue Emirates · модель 41/26/33, pick Arsenal 41%, точный 1-1 · pinLink https://varim.net/predictions/arsenal-vs-manchester-city-2026-11-29-1325413711/

## Итоги на 2026-11-30
- Beşiktaş – Galatasaray · Süper Lig · KO 2026-11-30 18:00 UTC · code BJK/GAL · colors #111111/#a90432 · kit home stripes #ffffff, away halves #fdb912 · venue Tüpraş Stadium · модель 26/23/52, pick Galatasaray 52%, точный 1-1 · pinLink https://varim.net/predictions/besiktas-vs-galatasaray-2026-11-30-1348389860/
- Cagliari – AC Milan · Serie A · KO 2026-11-30 19:45 UTC · code CAG/MIL · colors #a6192e/#1a1a1a · kit home halves #002b5c, away stripes #d0102c · venue Unipol Domus · модель 12/21/68, pick Milan 68%, точный 0-1 · pinLink https://varim.net/predictions/cagliari-vs-ac-milan-2026-11-30-1319227792/

## Big 5 выходных 28–29.11: 1/5 (Como ✓) + точный счёт Everton–Liverpool 1–1. Scorecard опубликован 30.11.

## Итоги на 2026-12-01 / 02
- Inter – Genoa · Coppa Italia · KO 2026-12-01 20:00 UTC · code INT/GEN · colors #0a3d91/#a6192e · kit away halves #002b5c · venue San Siro · модель 68/18/14, pick Inter 68%, точный 2-0 · pinLink https://varim.net/predictions/inter-vs-genoa-2026-12-01-1395542068/
- Real Sociedad – Real Madrid · La Liga · KO 2026-12-02 18:00 UTC · code RSO/RMA · colors #0067b1/#f2f2f2 · kit home stripes #ffffff, away plain #febe10 · venue Anoeta · модель 12/15/74, pick Real Madrid 74%, точный 1-2 · pinLink https://varim.net/predictions/real-sociedad-vs-real-madrid-2026-12-02-1336548195/

## 2026-12-01 — баннеры 30.11 выпущены вручную (задача баннеров упала: usage limit). Beşiktaş 1–1 Galatasaray (точный счёт 🎯), Cagliari 0–1 Milan (✓ + точный счёт 🎯).
- С 01.12 баннер итога в ленту IG = Reel 8 с (result_reel.mp4: still story jpg, мягкий зум по центру, sound_verdict.wav) — по решению недельного отчёта. Фото — в Story, Threads, Pinterest.

## Итоги на 2026-12-02 (дополнение)
- Manchester City – Leeds · Premier League · KO 2026-12-02 19:30 UTC · code MCI/LEE · colors #5fa8d8/#f2f2f2 · kit away plain #1d428a · venue Etihad · модель 41/28/31, pick Man City 41%, точный 1-1 · pinLink https://varim.net/predictions/manchester-city-vs-leeds-2026-12-02-1325428178/
- Liverpool – Sunderland · Premier League · KO 2026-12-02 19:30 UTC · code LIV/SUN · colors #c8102e/#eb172b · kit away stripes #ffffff · venue Anfield · модель 74/19/7, pick Liverpool 74%, точный 1-0 · pinLink https://varim.net/predictions/liverpool-vs-sunderland-2026-12-02-1325427327/
- Баннеры итогов в ленту IG — Reel 8 с (result_reel.mp4), не фото. 1.12 задача баннеров поставила фото — исправить.

## Новый стиль v3 (2.12)
- Пользователь одобрил структурный стиль v3: сетка, сплит-обложка в цветах команд, шкалы формы, финал «Most likely score / YOUR SCORE?». Шаблон: engine/reel/reel.html, рендер: `python3 engine/reel/run.py data.json out` (4 сцены, 17.6 с, затем concat + sound.wav).
- A/B-тест 2.12: Man City–Leeds (13:00) вышел в v3, Liverpool–Sunderland (17:00) в старом стиле. 3.12 сравнить просмотры и досмотры; если v3 не хуже — все ролики переводить на v3.
- Обложка видео v3: videoCoverMilliseconds 3800 (конец сцены 1).

## Отбор матчей (с 3.12, решение пользователя)
- В работу берём ВСЕ премиальные матчи дня, а не 2–3.
- Премиальные: ЛЧ, ЛЕ, топ-5 лиг (АПЛ, Ла Лига, Бундеслига, Серия А, Лига 1) и кубки этих стран с участием топ-клубов; из других лиг — только топ-клубы (Benfica, Porto, Sporting, Ajax, PSV, Feyenoord, Celtic, Rangers, Galatasaray, Fenerbahçe, Beşiktaş).
- Каждый премиальный матч — свой рилс v3 (IG Reel + TikTok + Story + Threads + Pinterest).
- Интервал между рилсами 45–60 мин, не позже чем за 1 ч до начала матча.
- Если премиальных больше 8: 8 самых громких — отдельными рилсами, остальные — в одну карусель «All today's matches» (IG + TikTok-слайдшоу).
- Каждый вечер — итоговые рилсы по всем взятым матчам.

## Итоги на 2026-12-03
- Ночные баннеры 2.12: Sociedad 0–4 Real ✓, Man City 2–0 Leeds ✓, Liverpool 2–1 Sunderland ✓ (3/3 победитель). Задача баннеров снова поставила в ленту IG фото; 3.12 в 10:30–11:00 добавлены Reel-версии вручную.
- A/B v3 vs старый: IG 68 vs 21 просмотров, ср. время 2.4 vs 1.8 с, skip 82.5% vs 90.5%; TikTok 127 vs 66. v3 — основной стиль.
- 3.12 varim.net: /engine/ajax/predictions.php → 503 recorded_source_unavailable (с утра). Видны Tottenham–Fulham и Juventus–Sassuolo. Проверка каждый час; с 15:00 — запасной вариант без процентов модели.

## Итоги на 2026-12-03 (БЕЗ МОДЕЛИ — varim.net был недоступен)
- Tottenham – Fulham · Premier League · KO 2026-12-03 20:00 UTC · code TOT/FUL · colors #f2f2f2/#f2f2f2 · kit home plain #132257, away plain #111111 · venue Tottenham Hotspur Stadium · модель: НЕТ (прогноз не публиковали) · pinLink https://varim.net/predictions/tottenham-vs-fulham-2026-12-03-1325429880/
- Juventus – Sassuolo · Coppa Italia (1/8) · KO 2026-12-03 20:00 UTC · code JUV/SAS · colors #111111/#00a752 · kit away stripes #111111 · venue Allianz Stadium · модель: НЕТ · pinLink https://varim.net/predictions/juventus-vs-sassuolo-2026-12-03-1394052818/
- Для этих матчей итог без строки «The model said…»: «FULL TIME: …» + главный факт + «What was your score? Check the comments 👇». pickOk/score не указывать.
- Шаблон v3 умеет вариант без модели: noModel true, facts [[k,v]x3], cmp {cap,title,max,rows,chips}, kickoff (см. engine/reel/data/).

## Итоги на 2026-12-04 (БЕЗ МОДЕЛИ — varim.net недоступен, встроенный браузер отключён)
- Bayern – Paderborn · Bundesliga (12 тур) · KO 2026-12-04 19:30 UTC · code FCB/SCP · colors #dc052d/#0a4ea2 · venue Allianz Arena · модель: НЕТ · pinLink https://varim.net/predictions/
- Итог без строки «The model said…» (как 3.12).
- 4.12 вышла карусель v3 «7 games. Call them all» (engine/reel/carousel/): Bayern–Paderborn, Chelsea–Liverpool, Leverkusen–Gladbach, Brentford–Man City, Schalke–Dortmund, Tottenham–Arsenal, Athletic–Real Madrid. В подписи обещано «we check them Monday» → в понедельник scorecard по этим 7 матчам (итоговые счета из 2 источников).

## Итоги на 2026-12-05 (БЕЗ МОДЕЛИ — varim.net 503, встроенный браузер отключён)
- Chelsea – Liverpool · Premier League (14 тур) · KO 2026-12-05 12:30 UTC · code CHE/LIV · colors #034694/#c8102e · venue Stamford Bridge · модель: НЕТ · pinLink https://varim.net/predictions/
- Brentford–Man City, Napoli–Lecce, Frosinone–Inter НЕ взяли: время/дата расходятся по источникам (15:00 vs 20:00, 5 vs 6 дек.) — не публикуем то, что не сходится в 2 источниках. reel/run.py: поле "skip":[3] выкидывает сцену 3.

- 5.12 итог Chelsea 3–0 Liverpool (Caicedo 17', Emegha 82', Estêvão ~87'; Barcola красная 60') — Sky Sports + Okay News. Reel/Story/Threads/Pinterest поставлены на 20:24–20:32 Chisinau.

## Итоги на 2026-12-07 (БЕЗ МОДЕЛИ — varim.net недоступен: встроенного браузера нет, WebFetch заблокирован)
- Venezia – Sassuolo · Serie A (14 тур) · KO 2026-12-07 17:30 UTC · code VEN/SAS · colors #111111/#00a752 · kit home band #f47920, away stripes #111111 · venue Stadio Pier Luigi Penzo · модель: НЕТ · pinLink https://varim.net/predictions/
- Fiorentina – Cagliari · Serie A (14 тур) · KO 2026-12-07 19:45 UTC · code FIO/CAG · colors #5b2a86/#a6192e · kit away halves #002b5c · venue Artemio Franchi · модель: НЕТ · pinLink https://varim.net/predictions/
- Sevilla – Málaga · La Liga (15 тур) · KO 2026-12-07 20:00 UTC · code SEV/MAL · colors #f2f2f2/#5aa7de · kit home plain #d71920, away stripes #ffffff · venue Ramón Sánchez-Pizjuán · модель: НЕТ · pinLink https://varim.net/predictions/
- Hibernian – Rangers · Scottish Premiership (17 тур) · KO 2026-12-07 20:00 UTC · code HIB/RAN · colors #006a3d/#1b458f · kit home plain #ffffff · venue Easter Road · модель: НЕТ · pinLink https://varim.net/predictions/
- Итог без строки «The model said…» (как 3–5.12). Рилсы v3 noModel (engine/reel/data/*.json), Sevilla — skip [3].
- 7.12 scorecard выходных (carousel v3, engine/reel/carousel/scorecard-dec7.json; car.html умеет m.score и D.foot): Bayern 1–0 Paderborn, Chelsea 3–0 Liverpool, Leverkusen 3–1 Gladbach, Brentford 1–1 Man City, Schalke 0–1 Dortmund, Tottenham 1–1 Arsenal, Athletic 1–1 Real Madrid (каждый счёт — 2 источника). IG+Threads 16:25/16:40, TikTok-слайдшоу 18:30.
- 7.12 итоги (баннеры 8.12 ~00:30 Chisinau): Venezia 2–1 Sassuolo (Adorante 48', 73'; ESPN + Wisevoter), Fiorentina 3–1 Cagliari (Pellegrino x2, Oulai 90+2; Football Italia + wire.report/Library; SSBCrack ошибочно 2–1), Sevilla 6–1 Málaga (wire.report + The Library), Hibernian 1–2 Rangers (Rangers Review FT + VAVEL; авторов не указывали — 2-го источника не было).

## Итоги на 2026-12-08 (БЕЗ МОДЕЛИ — varim.net недоступен: нет встроенного/облачного браузера, WebFetch заблокирован, curl закрыт)
- Viking – Feyenoord · Champions League (MD6) · KO 2026-12-08 17:45 UTC · code VIK/FEY · colors #002f6c/#e30613 · venue Viking Stadion · модель: НЕТ · pinLink https://varim.net/predictions/
- AEK Athens – Galatasaray · Champions League (MD6) · KO 2026-12-08 20:00 UTC · code AEK/GAL · colors #ffd200/#a90432 · kit away halves #fdb912 · venue Athens (Allwyn Arena) · модель: НЕТ · pinLink https://varim.net/predictions/
- Napoli – Club Brugge · Champions League (MD6) · KO 2026-12-08 20:00 UTC · code NAP/BRU · colors #12a0d7/#0072bc · venue Stadio Maradona · модель: НЕТ · pinLink https://varim.net/predictions/
- Roma – Sporting CP · Champions League (MD6) · KO 2026-12-08 20:00 UTC · code ROM/SCP · colors #8e1f2f/#00804a · venue Stadio Olimpico · модель: НЕТ · pinLink https://varim.net/predictions/
- Bayern – Slavia Prague · Champions League (MD6) · KO 2026-12-08 20:00 UTC · code BAY/SLA · colors #dc052d/#f2f2f2 · kit away halves #d0021b · venue Allianz Arena · модель: НЕТ · pinLink https://varim.net/predictions/
- Man United – RB Leipzig · Champions League (MD6) · KO 2026-12-08 20:00 UTC · code MUN/RBL · colors #da291c/#f2f2f2 · kit away plain #dd0741 · venue Old Trafford · модель: НЕТ · pinLink https://varim.net/predictions/
- Aston Villa – PSG · Champions League (MD6) · KO 2026-12-08 20:00 UTC · code AVL/PSG · colors #670e36/#004170 · venue Villa Park · модель: НЕТ · pinLink https://varim.net/predictions/
- Barcelona – Man City · Champions League (MD6) · KO 2026-12-08 20:00 UTC · code BAR/MCI · colors #004d98/#6cabdd · venue Spotify Camp Nou · модель: НЕТ · pinLink https://varim.net/predictions/
- Villarreal – Sabah · Champions League (MD6) · KO 2026-12-08 17:45 UTC · code VIL/SAB · colors #ffe667/#3a3f4b · venue Estadio de la Cerámica · только в карусели «9 games. Call them all» (engine/reel/carousel/ucl-dec8.json, D.foot=CET) · модель: НЕТ
- Итог без строки «The model said…» (как 3–7.12). В карусели обещано «we check them tomorrow» → 9.12 scorecard по всем 9 матчам (счёт — 2 источника).
- Факты 8.12 (таблица после MD5, результаты MD1–5) — UEFA + NBC Sports, таблица SoccerGuidely + Kingstoptips. «Barcelona 25 goals in 5» (Soccermag) — ОШИБКА, у Барсы 18.
- 8.12 итоги (баннеры 9.12 00:33–01:51 Chisinau, Reel+Story+Threads+Pinterest): Bayern 3–5 Slavia (ESPN+VAVEL+Yahoo; Archysport 3–2 ошибочно), Barcelona 2–1 Man City (ESPN+VAVEL+Sports Mole), Aston Villa 1–1 PSG (101GG+wire.report, Pacho), Man United 1–1 Leipzig (ESPN+VAVEL+101GG; Mount, Baku), AEK 3–3 Galatasaray (ESPN+VAVEL+турецкие СМИ), Napoli 2–1 Brugge (ANSA+VAVEL; De Bruyne пен.), Viking 3–2 Feyenoord (VAVEL+SNA), Roma 0–0 Sporting (CdS+VAVEL). Villarreal–Sabah — только в scorecard. На баннерах имена сокращены до одной строки (AEK, Gala, Brugge, Sporting, Slavia, Man Utd, Villa, Leipzig).

## Итоги на 2026-12-09 (БЕЗ МОДЕЛИ — varim.net: «Could not load predictions. HTTP 503», на страницах матчей «model estimate is not available»)
- Доступ к varim.net 9.12: встроенного браузера нет, WebFetch заблокирован, НО работает OpenSEO `scrape_page` (projectId 39b23fae-746e-4ea4-9583-0b25f7a2cbd1): /matches/ = список дня, /predictions/<slug>/ = последние 5 матчей, форма, таблица. Блок «Team Comparison» (очки/места) НЕНАДЁЖЕН (Lille 1 очко, хотя обыграли Bayern 2–1) — брать только списки последних матчей.
- Liverpool – Porto · Champions League (MD6) · KO 2026-12-09 20:00 UTC · code LIV/POR · colors #c8102e/#003d8f · venue Anfield · модель: НЕТ · pinLink https://varim.net/predictions/liverpool-vs-fc-porto-2026-12-09-1391970421/
- Real Betis – Como · Champions League (MD6) · KO 2026-12-09 17:45 UTC · code BET/COM · colors #00954c/#1e5aa8 · kit home stripes #ffffff · venue Seville · модель: НЕТ · pinLink https://varim.net/predictions/real-betis-vs-como-2026-12-09-1391927871/
- VfB Stuttgart – Lille · Champions League (MD6) · KO 2026-12-09 20:00 UTC · code VFB/LIL · colors #f2f2f2/#e01e13 · kit home band #e32219 · venue MHPArena · модель: НЕТ · pinLink https://varim.net/predictions/vfb-stuttgart-vs-lille-2026-12-09-1392015524/
- PSV – Atlético Madrid · Champions League (MD6) · KO 2026-12-09 20:00 UTC · code PSV/ATM · colors #e2001a/#cb3524 · venue Philips Stadion · модель: НЕТ · pinLink https://varim.net/predictions/psv-eindhoven-vs-atletico-madrid-2026-12-09-1391986590/
- LASK – Fenerbahçe · Champions League (MD6) · KO 2026-12-09 20:00 UTC · code LAS/FEN · colors #111111/#002d72 · kit home stripes #ffffff, away stripes #fff200 · venue Linz · модель: НЕТ · pinLink https://varim.net/predictions/lask-linz-vs-fenerbahce-2026-12-09-1391961060/
- Lens – Bodø/Glimt · Champions League (MD6) · KO 2026-12-09 20:00 UTC · code RCL/BOD · colors #d81e05/#fde100 · kit home stripes #ffd400 · venue Stade Bollaert-Delelis · модель: НЕТ · pinLink https://varim.net/predictions/lens-bod-glimt-2026-12-09-1391964464/
- Borussia Dortmund – Inter · Champions League (MD6) · KO 2026-12-09 20:00 UTC · code BVB/INT · colors #fde100/#0a3d91 · venue Signal Iduna Park · модель: НЕТ · pinLink https://varim.net/predictions/borussia-dortmund-vs-inter-2026-12-09-1391938934/
- Arsenal – Real Madrid · Champions League (MD6) · KO 2026-12-09 20:00 UTC · code ARS/RMA · colors #ef0107/#f2f2f2 · venue Emirates · модель: НЕТ · pinLink https://varim.net/predictions/arsenal-vs-real-madrid-2026-12-09-1391904894/
- Slovan Bratislava – Shakhtar · Champions League (MD6) · KO 17:45 UTC · code SLO/SHA · colors #1d5ba4/#f47920 · только в карусели «9 more. Call them all» (engine/reel/carousel/ucl-dec9.json) · модель: НЕТ
- Итог без строки «The model said…». В карусели обещано «we check them tomorrow» → 10.12 scorecard по всем 9 матчам (счёт — 2 источника).
- 9.12 вышел scorecard 8.12 (carousel-scorecard, 10:45 IG / 11:00 Threads / 11:20 TikTok): Villarreal 4–2 Sabah (Tuttosport + Bulinews + GidStats; Ayoze Pérez 10', 12').
- 9.12 итоги (баннеры 10.12 ~00:30–01:50 Chisinau, Reel+Story+Threads+Pinterest): Betis 0–0 Como (beIN+Sofascore+VAVEL), Liverpool 1–2 Porto (ESPN+This is Anfield+VAVEL), Stuttgart 0–1 Lille (Bulinews+VAVEL+Footmercato; Ueda 3'), PSV 1–1 Atlético (ESPN+La Nación+VAVEL; Pepi), LASK 2–2 Fenerbahçe (VAVEL+NerdSports+Kantan), Lens 4–0 Bodø/Glimt (VAVEL+RPP+NerdSports; Thauvin x2), Dortmund 2–1 Inter (VAVEL+CdS+Virgilio; Beier 90+5), Arsenal 2–4 Real Madrid (ESPN+NBC+VAVEL). Имена на баннерах: Betis, Fener, Bodø, Real.

## Итоги на 2026-12-10 (БЕЗ МОДЕЛИ — varim.net predictions 503; данные: OpenSEO scrape_page /predictions/<slug>/ + таблица ЛЕ после MD5 из 3 источников: Sportsmole, cpfc.co.uk, VAVEL)
- Hapoel Beer-Sheva – Juventus · Europa League (MD6) · KO 2026-12-10 17:45 UTC · code HBS/JUV · colors #d71920/#111111 · kit away stripes #ffffff · venue нейтральное поле (Бухарест, по SNA — не публиковали) · модель: НЕТ · pinLink https://varim.net/predictions/hapoel-beer-sheva-vs-juventus-2026-12-10-1392460597/
- Jagiellonia – Crystal Palace · Europa League (MD6) · KO 2026-12-10 17:45 UTC · code JAG/CRY · colors #ffd200/#1b458f · kit home halves #d00000, away stripes #c4122e · venue Białystok · модель: НЕТ · pinLink https://varim.net/predictions/jagiellonia-vs-crystal-palace-2026-12-10-1392467405/
- Omonia – Celtic · Europa League (MD6) · KO 2026-12-10 17:45 UTC · code OMO/CEL · colors #00843d/#018749 · venue Nicosia · модель: НЕТ · pinLink https://varim.net/predictions/omonia-nicosia-vs-celtic-2026-12-10-1392503147/
- Marseille – Celta Vigo · Europa League (MD6) · KO 2026-12-10 17:45 UTC · code OM/CLT · colors #f2f2f2/#8ac3ee · venue Marseille · модель: НЕТ · pinLink https://varim.net/predictions/marseille-vs-celta-de-vigo-2026-12-10-1392489531/
- AC Milan – Sunderland · Europa League (MD6) · KO 2026-12-10 20:00 UTC · code MIL/SUN · colors #d0102c/#eb172b · kit home stripes #111111, away stripes #ffffff · venue San Siro · модель: НЕТ · pinLink https://varim.net/predictions/ac-milan-vs-sunderland-2026-12-10-1392414643/
- Bayer Leverkusen – Beşiktaş · Europa League (MD6) · KO 2026-12-10 20:00 UTC · code B04/BJK · colors #e32221/#111111 · kit away stripes #ffffff · venue BayArena · модель: НЕТ · pinLink https://varim.net/predictions/bayer-leverkusen-vs-besiktas-2026-12-10-1392429110/
- Bournemouth – Viktoria Plzeň · Europa League (MD6) · KO 2026-12-10 20:00 UTC · code BOU/PLZ · colors #da291c/#0055a4 · kit home stripes #111111, away halves #c8102e · venue Vitality Stadium · модель: НЕТ · pinLink https://varim.net/predictions/bournemouth-vs-plzen-2026-12-10-1392438471/
- Benfica – OFI Crete · Europa League (MD6) · KO 2026-12-10 20:00 UTC · code SLB/OFI · colors #e30613/#111111 · venue Lisbon · модель: НЕТ · pinLink https://varim.net/predictions/benfica-vs-ofi-crete-2026-12-10-1392432514/
- Только в карусели «10 more. Call them all» (engine/reel/carousel/uel-dec10.json): AZ–Sturm Graz, Ararat-Armenia–NEC, Anderlecht–Hoffenheim, Rennes–Dinamo Zagreb (17:45 UTC); Salzburg–Sparta, Lech–Ferencváros, Celje–Olympiacos, Lyon–Union SG, Levski–Lillestrøm, Real Sociedad–Torreense (20:00 UTC). Обещано «we check them tomorrow» → 11.12 scorecard по этим 10 (+ можно все 18), счёт — 2 источника.
- Итог без строки «The model said…». Конференц-лиги 10.12 с топ-клубами в источниках не найдено.
- 10.12 вышел scorecard ЛЧ 9.12 (carousel-scorecard, 10:45 IG / 11:00 Threads / 11:15 TikTok): Slovan 0–3 Shakhtar (gidstats + Sky Italia + Flashscore; Alisson 4', Marlon Gomes 55', Meirelles 59').
- Заметка: на varim /predictions/<slug>/ список «Previous matches» иногда пропускает матчи (Juventus — без ЛЕ, Milan — без Cagliari 30.11, Celtic — без Hearts/St Johnstone). «Last 5» по нему брать только если нет дыр; иначе форма ЛЕ из таблицы.
- 10.12 итоги (баннеры 11.12 ~00:40–01:55 Chisinau, Reel+Story+Threads+Pinterest): Hapoel 1–5 Juventus (Sky Italia+Wisevoter+oddsivio; ysscores 5–0 ошибочно), Jagiellonia 2–2 Palace (Sky+TNT+VAVEL), Omonia 2–3 Celtic (VAVEL+RTE+Celtic Star; Høgh пен. поздно), Marseille 1–1 Celta (Footmercato+Goal+VAVEL; Paixão пен.), Milan 3–0 Sunderland (TNT+VAVEL), Leverkusen 4–0 Beşiktaş (Star+karsmanset+ad-hoc-news), Bournemouth 2–3 Plzeň (Virgilio+VAVEL+ensondakika; World Today News 1–1 ошибочно), Benfica 6–1 OFI (VAVEL+RPP). Имена на баннерах: Jaga, Palace, Celta, S'land, BJK, B'mouth.

## Итоги на 2026-12-11 (БЕЗ МОДЕЛИ — varim.net predictions «HTTP 503»; матчей 11.12 на varim.net /matches/ нет вообще, список начинается с 12.12 → pinLink общий)
- Данные: факты из 2+ источников (toffeeweb, gidstats, statz, Sports Mole, buli-tipphilfe, laliga.com, LiveScore/Football Italia), список матчей — kickoffscore + livesoccertv + fifaworldcupnews.
- Elche – Sevilla · La Liga (MD16) · KO 2026-12-11 20:00 UTC · code ELC/SEV · colors #f2f2f2/#d71920 · kit home band #00843d · venue Martínez Valero · модель: НЕТ · pinLink https://varim.net/predictions/
- Hamburger SV – Schalke 04 · Bundesliga (MD13) · KO 2026-12-11 19:30 UTC · code HSV/S04 · colors #f2f2f2/#004d9d · kit home plain #00387b · venue Volksparkstadion · модель: НЕТ · pinLink https://varim.net/predictions/
- Udinese – Frosinone · Serie A (MD15) · KO 2026-12-11 19:45 UTC · code UDI/FRO · colors #111111/#ffd200 · kit home stripes #ffffff, away plain #0047ab · venue Bluenergy Stadium · модель: НЕТ · pinLink https://varim.net/predictions/
- Auxerre – Toulouse · Ligue 1 (MD14) · KO 2026-12-11 19:45 UTC · code AJA/TFC · colors #f2f2f2/#5b2a86 · kit home plain #1f4fa3 · venue Stade de l'Abbé-Deschamps · модель: НЕТ · pinLink https://varim.net/predictions/
- Итог без строки «The model said…». Факты в роликах: Elche 0 домашних побед в 7 (19-е, 11 очк.), Sevilla 5-е 25; Schalke 0 домашних голов в 6 (рекорд Бундеслиги), 16-е 7 очк., HSV 11-е 16; Udinese 19-е 9, Frosinone 6-е 24 (4–4 с Inter); Auxerre 6 без побед, 15-е 12, Toulouse 12-е 17, Archer 7 голов.
- 11.12 вышел scorecard ЛЕ 10.12 (carousel-scorecard, IG 10:30 / Threads 10:45 / TikTok 11:15; engine/reel/carousel/scorecard-dec10.json): AZ 1–0 Sturm, Ararat 2–3 NEC, Anderlecht 1–4 Hoffenheim, Rennes 2–1 Dinamo, Salzburg 1–0 Sparta, Lech 2–1 Ferencváros, Celje 1–1 Olympiacos, Lyon 2–2 Union SG, Levski 3–3 Lillestrøm, Real Sociedad 3–2 Torreense (apa.az + parisfans + winonbet). Авторов голов не указывали (1 источник).
- 11.12 карусель Big 5 выходных «8 games. Call them all» (engine/reel/carousel/wknd-dec12.json, CET; IG 16:00 / Threads 16:15 / TikTok 18:00): PSG–Paris FC (сб 16:15 UTC), Man City–Chelsea (сб 17:30), Málaga–Barcelona (сб 17:30), Lazio–Roma (вс 11:30), Hoffenheim–Bayern (вс 16:30), Lyon–Marseille (вс 19:45), Napoli–Milan (вс 19:45), Real Madrid–Osasuna (вс 20:00). Обещано «we check them Monday» → 14.12 scorecard по этим 8 (счёт — 2 источника).
- 11.12 итоги (баннеры 12.12 ночью, Reel+Story+Threads+Pinterest): Hamburg 1–3 Schalke (bundesliga.com+ESPN+ontourfootball; Karaman 10', Sylla 11', Hwang 45+4, Bornauw 83'), Udinese 2–3 Frosinone (ESPN+Mondo Udinese; Monterisi 90+3), Auxerre 1–1 Toulouse (gidstats+footeo; Diallo 49/50', Tapé о.г. 79'), Elche 0–0 Sevilla (Flashscore+El Gol Digital+duplos).

## Итоги на 2026-12-12 (БЕЗ МОДЕЛИ — varim.net predictions «HTTP 503»; /matches/ не показывает 12.12; встроенного браузера нет, данные — OpenSEO + веб, 2+ источника)
- Borussia Dortmund – FC Augsburg · Bundesliga (MD13) · KO 2026-12-12 14:30 UTC · code BVB/FCA · colors #fde100/#ba3733 · venue Signal Iduna Park · модель: НЕТ · pinLink https://varim.net/predictions/team/borussia-dortmund/
- Liverpool – Leeds United · Premier League (MD15) · KO 2026-12-12 15:00 UTC · code LIV/LEE · colors #c8102e/#f2f2f2 · kit away plain #1d428a · venue Anfield · модель: НЕТ · pinLink https://varim.net/predictions/team/liverpool/
- Eyüpspor – Galatasaray · Süper Lig (MD15) · KO 2026-12-12 16:00 UTC · code EYP/GAL · colors #5b2a86/#a90432 · kit home stripes #fdb912, away halves #fdb912 · venue Recep Tayyip Erdoğan Stadium (Kasımpaşa; перенесён с Esenyurt) · модель: НЕТ · pinLink https://varim.net/predictions/team/galatasaray/
- Paris Saint-Germain – Paris FC · Ligue 1 (MD14) · KO 2026-12-12 16:15 UTC · code PSG/PFC · colors #004170/#8fb8e8 · venue Parc des Princes · модель: НЕТ · pinLink https://varim.net/predictions/team/psg/
- Manchester City – Chelsea · Premier League (MD15) · KO 2026-12-12 17:30 UTC · code MCI/CHE · colors #6cabdd/#034694 · venue Etihad Stadium · модель: НЕТ · pinLink https://varim.net/predictions/team/manchester-city/
- Málaga – Barcelona · La Liga (MD16) · KO 2026-12-12 17:30 UTC · code MAL/BAR · colors #5aa7de/#004d98 · kit home stripes #ffffff, away stripes #a50044 · venue La Rosaleda · модель: НЕТ · pinLink https://varim.net/predictions/team/barcelona/
- Como – Bologna · Serie A (MD15) · KO 2026-12-12 19:45 UTC · code COM/BOL · colors #1e5aa8/#a6192e · kit away halves #1a2b57 · venue Stadio Sinigaglia · модель: НЕТ · pinLink https://varim.net/predictions/
- Gil Vicente – Sporting CP · Primeira Liga (MD14) · KO 2026-12-12 20:30 UTC · code GIL/SCP · colors #d71920/#00804a · venue Estádio Cidade de Barcelos · модель: НЕТ · pinLink https://varim.net/predictions/
- Итог без строки «The model said…». Факты в роликах: Augsburg 4 победы подряд, BVB 1-е 27 (9 пропущ. в 12), FCA 8-е 18; Liverpool 3-е 25 (2 пораж. подряд), Leeds 5-е 23 (4 из 5); Eyüpspor 18-е 4 очк., Gala 1-е 35, без поражений 10; PSG 10 побед подряд в Л1, 32; Paris FC 3-е 24, выиграл прошлое дерби 2–1 (май 2026); City 1 победа в 7 в АПЛ, 2-е 27, без поражений 10 матчей АПЛ с Chelsea (7-е 22); Málaga 0 побед в 15, 20-е 5, Barça 45, 5 побед подряд; Bologna 7 без поражений (8-е 22), Como 5-е 29, 3 без побед; Sporting 3-е 27, −10 от Porto, Gil 6-е 21.
- 12.12 карусель «15 more. Call them all» (engine/reel/carousel/all-dec12.json, CET; IG 11:15 / Threads 11:30 / TikTok-слайдшоу 11:45): Levante–Alavés 13:00 UTC, Cagliari–Venezia 14:00, Stuttgart–Union, Köln–Leipzig, Paderborn–Elversberg 14:30, Fulham–Brentford, Ipswich–Newcastle 15:00, Villarreal–Rayo 15:15, Lecce–Sassuolo 17:00, Gladbach–Frankfurt 17:30, Nice–Lens, Angers–Strasbourg, Brest–Troyes, Le Havre–Le Mans 19:45, Betis–Racing 20:00. Обещано «we check them Monday» → 14.12 scorecard по этим 15 + Big 5 выходных (счёт — 2 источника).
- engine/reel/run.py: env REELDIR (по умолчанию /tmp/reel) — можно рендерить ролики параллельно. Крючок hook1/hook2 ≤ 12 знаков, иначе 3–4 строки.
- 12.12 итоги, первая партия (баннеры 12.12 20:32–21:10 Chisinau, Reel+Story+Threads+Pinterest): Dortmund 4–2 Augsburg (ZDF+dpa/ad-hoc-news; Bah о.г. 17', Silva, Nmecha, Guirassy / Kade, Rieder; 3 гола с угловых), Liverpool 0–0 Leeds (VAVEL+TNT+dongqiudi; Trafford 6 сейвов), Eyüpspor 0–4 Galatasaray (Sporx+Ajansspor+Hürriyet; Batrakov, Elmalı, Sara, Nhaga; Gala 38), PSG 2–0 Paris FC (parisfans+Sportsdunia+VAVEL; Vitinha пен. 10', Ndjantou 42/43'). Имена на баннерах: FCA (Augsburg не влезал в story), Gala, «Paris FC» с неразрывным пробелом. Остались City–Chelsea, Málaga–Barça, Como–Bologna, Gil–Sporting → ночной запуск.
- 12.12 итоги, вторая партия (баннеры 13.12 00:27–00:55 Chisinau, Reel+Story+Threads+Pinterest): Man City 3–3 Chelsea (Guardian+NYT/Athletic+BBC+ESPN; Colwill о.г. за 6 мин до конца, два VAR-эпизода), Málaga 0–6 Barcelona (AFP/RFI+dpa+BBC; López 16' 33', Raphinha 45+4, Jesus 77' 80', Adeyemi 85'; Barça +11, 10 побед подряд), Como 2–1 Bologna (Football Italia+ANSA; Ferguson 31', Ramon 70', Valle 76'; Como 32). На баннере «Man City» с неразрывным пробелом (иначе 2 строки в story). Gil–Sporting: на 86' 0–4 (A Bola, Zalazar хет-трик), финал не подтверждён 2 источниками → следующий запуск.

## Итоги на 2026-12-13 (БЕЗ МОДЕЛИ — varim.net predictions «HTTP 503», на странице матча «model estimate is not available»; встроенного браузера нет; данные — OpenSEO /matches/ + веб, 2+ источника)
- Lazio – Roma · Serie A (MD15) · KO 2026-12-13 11:30 UTC · code LAZ/ROM · colors #87c4e8/#8e1f2f · venue Stadio Olimpico · модель: НЕТ · pinLink https://varim.net/predictions/lazio-vs-as-roma-2026-12-13-1319248216/
- Atlético Madrid – Valencia · La Liga (MD16) · KO 2026-12-13 13:00 UTC (Khel Now: 12:30 — проверить по итогам) · code ATM/VAL · colors #cb3524/#f2f2f2 · kit home stripes #ffffff, away plain #111111 · venue Riyadh Air Metropolitano · модель: НЕТ · pinLink https://varim.net/predictions/atletico-madrid-vs-valencia-2026-12-13-1336481817/
- Arsenal – Bournemouth · Premier League (MD15) · KO 2026-12-13 14:00 UTC · code ARS/BOU · colors #ef0107/#da291c · kit away stripes #111111 · venue Emirates Stadium · модель: НЕТ · pinLink https://varim.net/predictions/arsenal-vs-bournemouth-2026-12-13-1325439241/
- Hoffenheim – Bayern Munich · Bundesliga (MD13) · KO 2026-12-13 16:30 UTC · code TSG/BAY · colors #1c63b7/#dc052d · venue PreZero Arena (SNP Arena), Sinsheim · модель: НЕТ · pinLink https://varim.net/predictions/1899-hoffenheim-vs-bayern-munich-2026-12-13-1340536832/
- Crystal Palace – Manchester United · Premier League (MD15) · KO 2026-12-13 19:00 UTC · code CRY/MUN · colors #1b458f/#da291c · kit home stripes #c4122e · venue Selhurst Park · модель: НЕТ · pinLink https://varim.net/predictions/crystal-palace-vs-manchester-united-2026-12-13-1325441794/
- Lyon – Marseille · Ligue 1 (MD14) · KO 2026-12-13 19:45 UTC · code OL/OM · colors #14387f/#f2f2f2 · kit away band #2faee0 · venue Groupama Stadium · модель: НЕТ · pinLink https://varim.net/predictions/lyon-vs-marseille-2026-12-13-1321479538/
- Napoli – AC Milan · Serie A (MD15) · KO 2026-12-13 19:45 UTC · code NAP/MIL · colors #12a0d7/#d0102c · kit away stripes #111111 · venue Stadio Maradona · модель: НЕТ · pinLink https://varim.net/predictions/napoli-vs-ac-milan-2026-12-13-1319249918/
- Real Madrid – Osasuna · La Liga (MD16) · KO 2026-12-13 20:00 UTC · code RMA/OSA · colors #f2f2f2/#d91a21 · kit home plain #febe10, away plain #0a2240 · venue Santiago Bernabéu · модель: НЕТ · pinLink https://varim.net/predictions/team/real-madrid/
- Итог без строки «The model said…». Факты в роликах: Lazio 1-е 36, без поражений 14 (рекорд клуба), Roma 2-е 33, не проигрывает 5 дерби (4В 1Н), последнее дерби Roma 2–0 (май 2026); Atlético 3-е 34, 11 пропущ. в 4 (5–6 Betis), Valencia 15-е 16, без поражений 5; Arsenal 1-е 31, 0 побед в 6, Bournemouth 8-е 22, выиграл 2–1 на Emirates (апр. 2026); Bayern 2-е 26 (12 игр), 0 поражений в лиге, 3–5 Slavia, Hoffenheim 15-е 13, последняя встреча Bayern 5–1; Palace 20-е 8, United 19-е 11, 0 побед в гостях; Marseille 2-е 24 (0 ничьих в 13), Lyon 4-е 23, последняя встреча OM 3–2; Milan 4-е 33, 5 побед подряд, Napoli 9-е 19, 2 гола в 5 турах; Real 2-е 37 (16 игр), Osasuna 11-е 19, без поражений 5, выиграла последнюю встречу 2–1 (фев. 2026).
- 13.12 карусель «17 more. Call them all» (engine/reel/carousel/all-dec13.json, CET; IG 11:15 / Threads 11:30 / TikTok-слайдшоу 11:45): PSV–Telstar 11:15 UTC, Groningen–Feyenoord 13:30, Brighton–Everton, Sunderland–Forest, Inter–Torino, Lorient–Lille 14:00, Mainz–Freiburg 14:30, Hibernian–Rangers (финал Кубка лиги, Hampden) 15:00, Deportivo–Athletic 15:15, Fenerbahçe–Trabzonspor 16:00, Rennes–Monaco 16:15, Coventry–Aston Villa 16:30, Parma–Fiorentina 17:00, Real Sociedad–Getafe 17:30, Werder–Leverkusen 18:30, Ajax–Cambuur 19:00, Porto–Estrela 20:30. Обещано «we check them tomorrow» → 14.12 scorecard по этим 17 (вместе с Big 5 выходных и 15 из all-dec12), счёт — 2 источника.
- ВНИМАНИЕ: varim.net /matches/ показывал St Johnstone–Rangers и Celtic–Hibernian на 13.12 — их перенесли на 13.01.2027 (финал Кубка лиги Hibs–Rangers). Список varim сверять с 2-м источником.
- car.html: при >14 матчах обложка рисует щиты в 9 колонок (иначе 3-й ряд залезал на подвал).
- Gil Vicente 0–4 Sporting (12.12) — по FootballWebPages; для баннера нужен 2-й источник.
- 13.12 итоги (баннеры 14.12 ~20:30–22:00 Chisinau, Reel+Story+Threads+Pinterest; задачи 13.12 20:17 и 14.12 00:17 итогов не выпустили): Lazio 2–1 Roma (ESPN+Virgilio+QS; Noslin, Zaccagni пен.), Atlético 2–2 Valencia (ESPN+Infobae+VAVEL; Danjuma), Arsenal 4–1 Bournemouth (ESPN+Reuters/Star+Tribuna; конец серии 6 без побед), Hoffenheim 3–1 Bayern (ESPN+sportschau/weltfussball; 1-е поражение Bayern в лиге), Palace 2–1 Man United (ESPN+Sky+VAVEL; Mateta x2), Lyon 1–2 Marseille (Lyon Foot+Ouest-France; Gouiri x2), Napoli 1–1 Milan (acmilan.com+Italpress+VAVEL; Pulisic, McTominay), Real Madrid 5–0 Osasuna (Infobae/EFE+El Salvador+TV Azteca). Gil Vicente 0–4 Sporting (12.12; A Bola+Gazeta Esportiva, Zalazar хет-трик) — тоже выпущен. Имена: B'mouth, Man Utd, Real, Gil.

## Итоги на 2026-12-15 (БЕЗ МОДЕЛИ — у varim.net прогноза на матч нет; встроенного браузера нет, данные — OpenSEO + веб, 2+ источника). Первый день по правилу «1 ролик в день»
- Manchester City – Bradford City · Carabao Cup (QF) · KO 2026-12-15 20:00 UTC · code MCI/BRA · colors #6cabdd/#8a1538 · kit away stripes #fdb913 · venue Etihad Stadium · модель: НЕТ · pinLink https://varim.net/predictions/
- Единственный громкий матч дня (остальное — League One/Two, нон-лиг; топ-5 лиг и еврокубков 15.12 нет). Рилс v3 noModel (engine/reel/data/man-city-bradford.json), IG Reel + TikTok 13:00, Threads 13:15 Chisinau. Stories/Pinterest не ставили.
- Хук: «1st meeting since 2002» (mancity.com: последняя встреча март 2002, City 2–0 на Valley Parade; Khel Now: «впервые за 20+ лет», H2H 33 матча: City 19, Bradford 9, ничьих 5). Факты: City 1 победа в 5 (D L D W D: Chelsea 3–3, Barça 1–2, Brentford 1–1, Leeds 2–0, Arsenal 1–1), Bradford 5-е в L1, 31 очко (VAVEL), W W W D D, без поражений с 31.10 (0–3 Huddersfield) — 9 матчей по VAVEL+ESPN (Maresca говорил «8»). City — действующий обладатель (2–0 Arsenal в финале, mancity), Bradford в 1/4 впервые с 2013 (1 источник — в ролик не брали).
- Итог без строки «The model said…». Другие 1/4: Fleetwood – Everton/Newcastle, Liverpool – Bournemouth, Palace – Sunderland (даты не нашли; вероятно 16–17.12 — кандидаты на «один ролик дня»).
- 15.12 итог (баннер 16.12 00:23–00:31 Chisinau, Reel+Story+Threads+Pinterest): Man City 5–0 Bradford (счёт — заголовки ESPN + Sky Sports + VAVEL; авторов голов не брали: полные отчёты не загрузились). На баннере имя «City» — «Man City» переносилось в 2 строки.

## Итоги на 2026-12-16 (БЕЗ МОДЕЛИ — турнира нет на varim.net; встроенного браузера нет, данные — веб, 2+ источника)
- Paris Saint-Germain – Mamelodi Sundowns · FIFA Intercontinental Cup (финал) · KO 2026-12-16 16:00 UTC (Sky Sports + fifaworldcupnews + SportPesa) · code PSG/MSU · colors #004170/#ffd200 · kit home band #da291c, away plain #0a5c36 · venue Ahmad Bin Ali Stadium, Al-Rayyan · модель: НЕТ · pinLink https://varim.net/predictions/
- Выбран как самый громкий матч дня (финал с трофеем). Другие 16.12: Carabao Cup 1/4 Palace–Sunderland 19:30, Liverpool–Bournemouth 20:00; Coppa Italia Napoli–Fiorentina 20:00; Copa del Rey 1/16 (Atlético, Valencia, Real Sociedad) — не брали (1 ролик в день).
- Рилс v3 noModel, skip [3] (13.2 с; engine/reel/data/psg-sundowns.json), IG Reel + TikTok 13:00, Threads (обложка) 13:15 Chisinau. Stories/Pinterest не ставили.
- Хук «13 years / Africa waited»: Sundowns — первый африканский клуб в финале клубного турнира FIFA со времён Raja Casablanca 2013 (Opta Analyst + SportPesa). Факты: полуфинал Palmeiras 0–0, 5–4 пен., Ronwen Williams отбил 2 пенальти (Opta Analyst + Particle); PSG — действующий обладатель (2025, Flamengo по пен.; Opta + SportPesa); PSG 11 побед подряд в Лиге 1 (Opta + наши данные 12.12: 10 подряд до 2–0 Paris FC). Личных встреч не было.
- Итог без строки «The model said…». Имена на баннере: PSG, Sundowns.
- 16.12 итог (баннер 16.12 20:23–20:31 Chisinau, Reel+Story+Threads+Pinterest): PSG 2–0 Sundowns (ESPN + FIFA + TimesLIVE + iDiski; Ferran Torres 44', Ndjantou 87' — TimesLIVE+iDiski; PSG сохранили трофей).

## Итоги на 2026-12-17 (БЕЗ МОДЕЛИ — встроенного браузера нет; varim.net /matches/ через OpenSEO показывает матч, прогноза модели не брали; данные — веб, 2+ источника)
- Real Ávila – Real Madrid · Copa del Rey (1/16) · KO 2026-12-17 20:00 UTC (realmadrid.com «21:00 h» + Sports Mole 8pm UK + varim /matches/) · code AVI/RMA · colors #1a1a1a/#f2f2f2 · kit away plain #febe10 · venue Estadio Municipal Adolfo Suárez, Ávila (~6,000) · модель: НЕТ · pinLink https://varim.net/matches/real-avila-vs-real-madrid-2026-12-17-1407874760/
- Выбран как самый громкий матч дня (Real Madrid). Другие 17.12: ЛК MD6 (Ajax–Getafe, Panathinaikos–Brighton, Atalanta–Mjällby, Crvena zvezda–Trabzonspor, Monaco), Carabao 1/4 Fleetwood–Everton, Granada–Athletic — не брали (1 ролик в день).
- Рилс v3 noModel, skip [3] (13.2 с; engine/reel/data/real-avila-real-madrid.json), IG Reel + TikTok 13:00, Threads (обложка) 13:15 Chisinau. Stories/Pinterest не ставили.
- Хук «Tier 4 side / beat Getafe»: Ávila 17-е в Segunda Federación гр. 5 (4-й уровень), прошли Getafe 1–0 и Unionistas 1–0 — лучший кубковый путь в истории клуба (realmadrid.com + Sports Mole). Real Madrid: последние 4 — W W D W (Osasuna 5–0, Arsenal 4–2, Athletic 1–1, Sociedad 4–0; наши записи + Sports Mole), 2-е в Ла Лиге. Очки Ávila расходятся (10 vs 14) — не публиковали; «первая встреча в истории» — 1 источник (realmadrid.com), не брали.
- Итог без строки «The model said…». Имена на баннере: Ávila, Real.
- 17.12 итог (баннер 18.12 ~00:30–00:40 Chisinau, Reel+Story+Threads+Pinterest): Ávila 1–3 Real Madrid (VAVEL + YSscores + Sportsdunia/TheSportscast; Dumfries 5', Espí 62/63', Vinícius 74'; гол Ávila — пенальти Fustos 90+, VAVEL пишет автогол Lunin — в подпись не брали). Имена: Ávila, Real.

## Итоги на 2026-12-18 (БЕЗ МОДЕЛИ — varim.net /predictions/: «A substantiated model estimate is not available»; встроенного браузера нет; данные — OpenSEO + веб, 2+ источника)
- Bayern Munich – Werder Bremen · Bundesliga (MD14) · KO 2026-12-18 19:30 UTC (varim /matches/ 19:30 UTC + Khel Now 7:30pm GMT + Football Whispers 19:30) · code BAY/SVW · colors #dc052d/#1d9053 · venue Allianz Arena · модель: НЕТ · pinLink https://varim.net/matches/bayern-munich-vs-werder-bremen-2026-12-18-1340544491/
- Выбран как самый громкий матч дня (Bayern после двух поражений подряд). Другие 18.12: Lecce–Inter 19:45, Frosinone–Lazio 17:30, Kasımpaşa–Fenerbahçe 17:00, Coupe de France — не брали (1 ролик в день).
- Рилс v3 noModel, все 4 сцены (17.6 с; engine/reel/data/bayern-werder.json), IG Reel + TikTok 13:00, Threads (обложка) 13:15 Chisinau. Stories/Pinterest не ставили.
- Хук «8 conceded / in 2 games»: 3–5 Slavia + 1–3 Hoffenheim (bundesliga.com «eight goals in their last two games» + Khel Now + Football Whispers). Факты: Bayern 4-е 26 очк. (Football Whispers + Khel Now + varim; Livescore/Goal пишет 3-е), форма L L W W D (Khel + FW); Werder 19 очк. (FW + varim), место расходится (5-е vs 7-е) — не публиковали; форма Werder в лиге L L D W L (Khel + FW, последнее 0–3 Leverkusen); Kane травма, Kimmich дисквалификация (Khel + FW). Одноисточниковые (не брали): xG Hoffenheim 4.6 — рекорд против Bayern с 2020, «первые 2 поражения подряд при Компани» (bundesliga.com), «1 победа Werder в 29 последних встречах» (FW).
- Итог без строки «The model said…». Имена на баннере: Bayern, Werder.
- 18.12 итог (баннер 19.12 ~00:30–00:45 Chisinau, Reel+Story+Threads+Pinterest): Bayern 2–0 Werder (beIN + Goal + Yahoo; Díaz, Upamecano — beIN + Yahoo; конец серии из 2 поражений). Имена: Bayern, Werder.

## Итоги на 2026-12-19 (БЕЗ МОДЕЛИ — varim.net /matches/<slug>/: «A substantiated model estimate is not available»; встроенного браузера нет; данные — OpenSEO + веб, 2+ источника)
- Liverpool – Tottenham · Premier League (MD16) · KO 2026-12-19 17:30 UTC (varim 17:30 UTC + Sports Mole 5.30pm + Khel Now 17:30 GMT + 101GG; liverpoolfc.com пишет «Sunday 4.30pm» — ошибка) · code LIV/TOT · colors #c8102e/#f2f2f2 · kit away plain #132257 · venue Anfield · модель: НЕТ · pinLink https://varim.net/matches/liverpool-vs-tottenham-2026-12-19-1325452857/
- Выбран как самый громкий матч дня. Другие 19.12: Roma–Juventus 19:45, Leipzig–Dortmund 17:30, Barcelona–Real Sociedad 20:00, Milan–Como 17:00 — не брали (1 ролик в день).
- Рилс v3 noModel, все 4 сцены (17.6 с; engine/reel/data/liverpool-tottenham.json), IG Reel + TikTok 13:00, Threads (обложка) 13:15 Chisinau. Stories/Pinterest не ставили. В IG-подписи вместо «Model estimate» — «Stats only, not a guarantee. 18+».
- Хук «Anfield: / no Spurs win since 2011» (101GG «winless on last 15 visits» с мая 2011 + Sports Mole «not lost at home to them since May 2011» + LFC). Вариант «Spurs at Anfield:» в hook1 давал 3 строки и вылезал за плашку — hook1 одно слово, hook2 до ~22 знаков (2 строки) — ок. Факты: Liverpool 4-е 26 очк. (101GG + наши записи), Spurs 12-е (101GG + Sports Mole); форма LIV W D L L W, TOT L D D W W (101GG + Sports Mole + varim); Spurs проиграли 0–2 Hull; out: Gravenberch, Ekitike (Sports Mole + 101GG + tips.gg). Не брали (1 источник/противоречия): Salah 16 голов Spurs, 209 vs 211 голов в истории матча, «Spurs 19 из 29 очков в гостях» (LFC — противоречит таблице).
- ВНИМАНИЕ: varim /predictions/team/liverpool/ показывает Liverpool 1–0 Porto (9.12), а реально 1–2 (3 источника) — результаты на varim сверять.
- Итог без строки «The model said…». Имена на баннере: Liverpool, Spurs.
- 19.12 итог (баннер 20.12 ночью, Reel+Story+Threads+Pinterest): Liverpool 2–1 Tottenham (This is Anfield + TNT + ESPN + VAVEL; Gakpo дубль — This is Anfield + TNT; автор гола Spurs не брали). Имена: Liverpool, Spurs.

## Итоги на 2026-12-20 (БЕЗ МОДЕЛИ — varim.net /matches/<slug>/: «A substantiated model estimate is not available»; встроенного браузера нет; данные — OpenSEO + веб, 2+ источника)
- Arsenal – Manchester United · Premier League (MD16) · KO 2026-12-20 16:30 UTC (varim 16:30 UTC + Khel Now 4:30 PM GMT + Squawka 11:30 ET + Sports Mole/LBRD 4.30pm) · code ARS/MUN · colors #ef0107/#da291c · kit away plain #111111 (away2 #111111, чтобы два красных не сливались) · venue Emirates Stadium · модель: НЕТ · pinLink https://varim.net/matches/arsenal-vs-manchester-united-2026-12-20-1325447751/
- Выбран как самый громкий матч дня. Другие 20.12: Atalanta–Napoli 19:45, Deportivo–Real Madrid 20:00, Celta–Atlético 15:15, Aberdeen–Celtic 12:00, Coupe de France (Lyon, Marseille, Lille) — не брали (1 ролик в день).
- Рилс v3 noModel, все 4 сцены (17.6 с; engine/reel/data/arsenal-man-united.json), IG Reel + TikTok 13:00, Threads (обложка) 13:15 Chisinau. Stories/Pinterest не ставили. В IG-подписи — «Stats only, not a guarantee. 18+».
- Хук «1st v 19th / but United won here in Jan»: Arsenal 1-е 34 очк., United 19-е 11 очк. (Khel Now + Squawka + allfootball «19th»); 2 победы в 15 (Khel «two wins, five draws and eight losses» + Squawka «won only 2 of 15»); последняя встреча Arsenal 2–3 United, 25.01.2026 на Emirates (varim H2H + Khel; LBRD ошибочно пишет Old Trafford). Форма: ARS W L D D D, MUN L D W L L (varim + Khel). United — Pochettino. Saka out (Khel + LBRD + Sports Mole).
- Не брали (1 источник/противоречия): United пропускали во всех 15 турах (allfootball), Pochettino 0 побед в 8 на Emirates (allfootball), список травм United (источники расходятся).
- Итог без строки «The model said…». Имена на баннере: Arsenal, Man Utd.
- 20.12 итог (баннер 21.12 ~00:30–00:40 Chisinau, Reel+Story+Threads+Pinterest): Arsenal 3–2 Man United (ESPN + Yahoo + VAVEL/NBC/arsenal.com заголовки; Tzolis 7', Hincapié 32', Havertz 49' / Fernandes 45+4' пен., 52' — ESPN + Yahoo; United последние на Рождество — Yahoo + bet365 + TNT). Имя «Man Utd» с неразрывным пробелом (иначе 2 строки в story).

## Итоги на 2026-12-21 (БЕЗ МОДЕЛИ — varim.net /matches/<slug>/: «A substantiated model estimate is not available»; встроенного браузера нет; данные — OpenSEO + веб, 2+ источника)
- Chelsea – Aston Villa · Premier League (MD16) · KO 2026-12-21 20:00 UTC (varim 20:00 UTC + LiveScore 8pm GMT + Bytewire 8pm UK + Squawka 3pm ET) · code CHE/AVL · colors #034694/#670e36 · venue Stamford Bridge · модель: НЕТ · pinLink https://varim.net/matches/chelsea-vs-aston-villa-2026-12-21-1325451155/
- Выбран как единственный громкий матч дня (Monday Night Football). Другие 21.12: Athletic–Betis 20:00, Trabzonspor–Kocaelispor 17:00 — не брали. varim /matches/?date=YYYY-MM-DD показывает нужный день (без параметра список обрезается на вчерашнем).
- Рилс v3 noModel, все 4 сцены (17.6 с; engine/reel/data/chelsea-aston-villa.json), IG Reel + TikTok 13:00, Threads (обложка) 13:15 Chisinau. Stories/Pinterest не ставили. В IG-подписи — «Stats only, not a guarantee. 18+».
- Хук «57 goals / in 15 Chelsea games» (BBC/Yahoo «first 15 league matches produced an unrivalled 57 goals» + Squawka таблица GF 30 + GA 27). hook2 19 знаков дал 3 строки, но влез в плашку. Факты: Chelsea 8-е 23 очк., Villa 9-е 22 (Squawka + Bytewire; LiveScore пишет Chelsea 9-е — не брали место из него); форма CHE D W W L L (varim + Squawka), AVL в лиге W D W D D — без поражений 5 (Bytewire + Playmakerstats; varim-список пропускает Villa–PSG 8.12); Villa выиграли 3 из 4 последних в АПЛ на Stamford Bridge (LiveScore + varim H2H: 0–2 апр.23, 0–1 сен.23, 3–0 дек.24, 1–2 дек.25); последняя встреча Villa 1–4 Chelsea (март 2026; LiveScore + Playmakerstats + varim).
- Не брали (1 источник/противоречия): Villa «unbeaten in 11» (LiveScore; другие — 5), Chelsea 11 из 12 побед в понедельник (только chelseafc), «1 победа Villa в 19 визитах до этого» (LiveScore), голы игроков (Squawka/LiveScore/BBC расходятся в клубах игроков — Jackson, Rogers).
- Итог без строки «The model said…». Имена на баннере: Chelsea, Villa.

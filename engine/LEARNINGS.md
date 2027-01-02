# VARiM — что работает (живой файл)

Обновляет вечерний отчёт, читает утренняя задача. Держать коротким: не больше ~80 строк.
Каждый день вечерний отчёт переписывает разделы «Правила на завтра» и «Счёт форматов», а в «Журнал» добавляет одну строку сверху.

## Неделя до 2026-12-27 — правила (недельный отчёт 14–20.12, reports/week-2026-12-14.md)
1. **TikTok — ровно 1 видео в день, вторых не добавлять.** 7–13.12: 58 видео, 19 в среднем (при 9–10 в день — 2–25). 14–20.12: 6 видео, 116. Если неделя < 90 — искать причину, объём не повышать.
2. **A/B длины рилса v3: пн/ср/пт/вс — 13.2 с (skip [3]), вт/чт/сб — 17.6 с.** Сейчас TikTok 126 (2 шт.) vs 110.5 (4 шт.). Через неделю сравнить TikTok и IG-пропуск 3 с; победитель — по умолчанию.
3. **IG: вт/чт/сб — instagramData.type TRIAL_REEL** (показ не-подписчикам), остальные дни — REEL. IG-превью сейчас 13.3 в среднем (было 20.6 и ~67 в ноябре). Цель Trial ≥ 30 за 24 ч; < 13 — тест закрыть.
4. **Подписи итогов без модели — «Stats only, not a guarantee. 18+»** везде (IG Reel, Story, Threads, описание пина). «Model estimate» — только если в «Итоги на …» есть модель. 14–20.12 ошибка в 13 из 14 итогов.
5. **Превью каждый день, включая понедельник** (14.12 превью не было). Итоги в ленте IG — испытательная неделя: сейчас 4.1 просм., пропуск ~96%; если 21–27.12 среднее < 5 — с 28.12 итоги в IG только Story (Threads/Pinterest остаются).

## Неделя до 2026-12-06 — правила (недельный отчёт 23–29.11, reports/week-2026-11-23.md)
1. (отменено: с 15.12 один рилс v3 в день, Verdict не выходит) **Verdict — только TikTok (1–2 в неделю), в IG не публиковать.** IG 18 просм., пропуск 96%; TikTok 117. Второй слот IG — Score Quiz или 3 Stats.
2. (отменено: с 3.12 все превью — рилс v3, шаблон 3 Stats не используется) **3 Stats — первая секунда как у Quiz** (вопрос/слот счёта в 1-м кадре, статистика со 2-й с). Цель IG: пропуск ≤ 85% (сейчас 88.0%), ср. время ≥ 3 с (сейчас 2.0). Quiz цель уже держит: 79.6%, 3.3 с.
3. **Баннер итога в ленту IG — только Reel 8 с** (`engine/slideshow.sh` из result_feed.jpg). Фото — только IG Story, Threads, Pinterest. 17 фото-баннеров = 41 просмотр (2.4). Цель ≥ 15 на итог.
4. **Каждая карусель → видео-слайдшоу в TikTok в тот же день** (тест 23.11 — 112, порог 100+ пройден; сделано 1 из 4).
5. (отменено: с 15.12 1 превью в день во всех сетях; превью 10.7 ≈ итоги 9.5 за 14–20.12) **Threads: до 2 превью в день.** Превью 7.5 = итоги 7.1. Первая строка — факт-контраст («United are 19th…», «Chelsea lost 4–1 at home…» — 13–16), не «Exact score, called» (0–1).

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

## 2026-11-30 (Пн) — scorecard Big 5 выходных (обещан в карусели 27.11)
- Hamburg–Bayern (Bayern 91%, 0-3), Real Madrid–Alavés (Real 75%, 2-0), Everton–Liverpool (Liverpool 39%, 1-1), Arsenal–Man City (Arsenal 41%, 1-1), Como–Juventus (Como 44%, 1-0).

## Напоминание для баннеров итогов (28.11)
- В баннере Forest–Chelsea 27.11 стояли хештеги команд (#NFFC #CFC) — НЕЛЬЗЯ. Только лига + #football #soccer #fulltime.

## Big 5 выходных 28–29.11: 1/5 (Como ✓) + точный счёт Everton–Liverpool 1–1. Scorecard опубликован 30.11.

## 2026-12-01 — баннеры 30.11 выпущены вручную (задача баннеров упала: usage limit). Beşiktaş 1–1 Galatasaray (точный счёт 🎯), Cagliari 0–1 Milan (✓ + точный счёт 🎯).
- С 01.12 баннер итога в ленту IG = Reel 8 с (result_reel.mp4: still story jpg, мягкий зум по центру, sound_verdict.wav) — по решению недельного отчёта. Фото — в Story, Threads, Pinterest.

## Новый стиль v3 (2.12)
- Пользователь одобрил структурный стиль v3: сетка, сплит-обложка в цветах команд, шкалы формы, финал «Most likely score / YOUR SCORE?». Шаблон: engine/reel/reel.html, рендер: `python3 engine/reel/run.py data.json out` (4 сцены, 17.6 с, затем concat + sound.wav).
- A/B-тест 2.12: Man City–Leeds (13:00) вышел в v3, Liverpool–Sunderland (17:00) в старом стиле. 3.12 сравнить просмотры и досмотры; если v3 не хуже — все ролики переводить на v3.
- Обложка видео v3: videoCoverMilliseconds 3800 (конец сцены 1).

## Отбор матчей (с 3.12, решение пользователя) (отменено в части «все премиальные матчи»: с 15.12 — 1 рилс в день, самый громкий матч; TikTok 7–13.12 при 9–10 видео в день — 2–25 просм., 14–20.12 при 1 в день — 116)
- В работу берём ВСЕ премиальные матчи дня, а не 2–3.
- Премиальные: ЛЧ, ЛЕ, топ-5 лиг (АПЛ, Ла Лига, Бундеслига, Серия А, Лига 1) и кубки этих стран с участием топ-клубов; из других лиг — только топ-клубы (Benfica, Porto, Sporting, Ajax, PSV, Feyenoord, Celtic, Rangers, Galatasaray, Fenerbahçe, Beşiktaş).
- Каждый премиальный матч — свой рилс v3 (IG Reel + TikTok + Story + Threads + Pinterest).
- Интервал между рилсами 45–60 мин, не позже чем за 1 ч до начала матча.
- Если премиальных больше 8: 8 самых громких — отдельными рилсами, остальные — в одну карусель «All today's matches» (IG + TikTok-слайдшоу).
- Каждый вечер — итоговые рилсы по всем взятым матчам.

## 2026-12-25 — первый VARiM Stories (Рождество, матчей нет)
- История: Inter 1–2 Lazio (Supercoppa 22.12) — «10 игр без побед над Inter → финал в San Siro → Lazio, two». Факты из итогов 22.12 (2+ источника): 0 побед в 10 (varim H2H + Sports Mole + Laziali), 1–2, Isaksen дубль (FI + Calciomercato), Lazio без поражений в Serie A 13W 3D (CBS + Laziali + SM). engine/story/data/inter-lazio.json → 2026-12-25/inter-lazio_story.mp4 (22.6 с), slam 11.8 с, обложка/videoCover 12300 мс.
- Ротация Stories: 25.12 am_michael + tension → далее am_adam + epic, bm_george + phonk.
- TikTok в Metricool требует tiktokData.title (иначе ошибка «TikTok title is required»).
- Raw-URL github (raw.githubusercontent.com/affoleh-wq/varim.media/main/...) работает как media для Metricool.

## Итоги на 2026-12-26 (Boxing Day; VARiM Stories-превью; модели нет; данные — веб, 2+ источника)
- Newcastle – Man City · Premier League (MD17) · KO 2026-12-26 20:00 UTC (Sports Mole 8.00pm + 101GG 8pm GMT) · venue St James' Park · code NEW/MCI · colors #241f20/#6cabdd. Hull–Liverpool (17:30 UTC) уже был в превью 24.12.
- Story-превью «48 Boxing Day defeats → City 0 wins in 4 away → last year Newcastle 2–1 (Barnes x2)» — engine/story/data/newcastle-city.json → 2026-12-26/newcastle-city_story.mp4 (22.4 с), am_adam + epic, slam 12.23 с, обложка/videoCover 12700 мс. IG REEL + TikTok 13:00. Threads T5 10:00, T2 15:00, T3 20:00.
- Факты: Newcastle — больше всех поражений на Boxing Day, 48 в истории лиги / 17 в АПЛ (Opta Analyst + 101GG); City без побед в 4 последних выездах D2 L2 (Analyst + Sports Mole); прошлый сезон Newcastle 2–1 City на St James', дубль Barnes (Analyst + SoccerNews + Sports Mole «2-1»); Newcastle 4 победы в 5 последних в лиге (SM + 101GG + Analyst), дома 9 очк. из 8 (SM + 101GG); City 2-е, −6 от Arsenal (SM + 101GG); 100-й матч City 26.12 (Analyst + 101GG). Wissa дисквалифицирован (все).
- Не брали (1 источник/один автор): City забивали в 35 матчах АПЛ подряд против Newcastle (Analyst и SoccerNews — один автор Harry Carr), Newcastle лучшие в гостях 16 из 8 (101GG), место Newcastle (6-е/8-е расходится), Haaland 15 голов (SM).
- Ротация Stories дальше: 27.12 bm_george + phonk.
- Задаче 27.12: итог Newcastle–City (поворот к истории превью) — сильный кандидат для Story.
- 26.12 итог (баннер 27.12 ~00:35 Chisinau, Reel+Story+Threads+Pinterest): Newcastle 1–2 Man City (101GG + VAVEL + bet365 + La Tercera + NBC; Haaland 17', Doku 44' / Murphy 41' — ESPN + 101GG; конец серии City без побед в 4 выездах). Не брали (1 источник/противоречия): «City вторые» (101GG/beIN vs ESPN 3-е), ошибка Donnarumma. Имя «Man City» с неразрывным пробелом (иначе 2 строки).

## 2026-12-27 — VARiM Stories (матч 26.12, не сегодняшний)
- История: Hull 1–1 Liverpool — «8 побед подряд на Boxing Day → Gomez за полем на лечении → Egan 1–1». engine/story/data/hull-liverpool.json → 2026-12-27/hull-liverpool_story.mp4 (29.8 с — на пределе, 12 фраз; дальше ≤11), bm_george + phonk, slam 19.06 с, обложка/videoCover 19600 мс. IG REEL + TikTok 13:00. Threads T4 10:00, T5 15:00 (тред), T2 20:00.
- Факты (2+ источника): 8 побед подряд на Boxing Day в АПЛ, серия прервана (Mykhel пре-матч + Winonbet + Stupiddope «first failure in nine»); Mac Allister 45+1', Egan 60' (Winonbet + Stupiddope); Gomez за полем на лечении при голе (Winonbet + Stupiddope); Hull дома 9 игр без поражений 3W 6D (Winonbet + Stupiddope); Liverpool 4-е, 30 очк., −7 от Arsenal 37 (Winonbet + Stupiddope).
- Не брали (1 источник): первый гол Liverpool с углового в АПЛ в сезоне (только Stupiddope/Opta). Sunderland 2–0 Everton (600-й матч Moyes) — только IANS.
- Ротация Stories: 28.12 am_michael + tension. Threads 28.12: день 1 → T2,T3,T4.

## 2026-12-28 — VARiM Stories (матч 27.12, не сегодняшний)
- История: Man United 2–0 Nottingham Forest (27.12) — «756 дней без гола Rashford за United → последние на Рождество, 0 сухих в 16 → Forest без поражений 5 → Tielemans 47', Rashford, finally 2–0 → сухой матч, 17-е». engine/story/data/manutd-forest.json → 2026-12-28/manutd-forest_story.mp4 (28.8 с, 11 фраз), am_michael + tension, slam 19.76 с, обложка/videoCover 20300 мс. IG REEL + TikTok 13:00. Threads T2 10:00, T3 15:00, T4 20:00.
- Факты (2+ источника): 2–0 (ESPN + Squawka + beIN + Particle + VAVEL); Tielemans 47' (ESPN + beIN), Rashford через 4 мин (beIN + Squawka + Particle; ESPN 51', beIN-тикер 50' — минуту Rashford не публиковали); 756 дней (ESPN + Squawka + Particle + beIN + Dongqiudi/BBC); первый сухой матч в лиге с 17-й попытки (Squawka + Particle + beIN + ESPN); United 17-е, 14 очк., вне зоны вылета (ESPN + Squawka + Particle); Forest — конец серии из 5 без поражений (ESPN + Squawka + beIN); последние на Рождество (итоги 20.12: Yahoo + bet365 + TNT).
- Не брали (1 источник): «последние из 92 клубов без сухого» (ESPN), «впервые с 1936 последние на Рождество» (ESPN), вторая победа Pochettino (ESPN), удар Rashford от штанги (ESPN), гол Mount отменён (beIN + NBC-снимок — можно, но не нужен).
- 27.12 другие: Crystal Palace 1–1 Arsenal (Havertz 71' / Disasi 80' — NBC; счёт NBC + VAVEL), Coventry 1–3 Chelsea (VAVEL). Arsenal +4 от City (NBC).
- Ротация Stories: 29.12 am_adam + epic. Threads 29.12: день 2 → T5,T2,T3.

## Итоги на 2026-12-29 (VARiM Stories-превью; модели нет; данные — веб, 2+ источника)
- Tottenham – Brighton · Premier League (MD18) · KO 2026-12-29 19:30 GMT = 21:30 Chisinau (sportnewsafrica + Sportsadda «7:30pm UK») · code TOT/BHA · colors #132257/#0057b8. Также сегодня Hull–Leeds 19:30 GMT, Everton–Man City 20:15 GMT.
- Story-превью «17 игр, 11 пропущенных → Fulham 0–4, 3-е → в домашней зоне De Zerbi (slam) → прошлый раз 2–2 → победа = 2-е» — engine/story/data/spurs-brighton.json → 2026-12-29/spurs-brighton_story.mp4 (25.1 с, 11 фраз), am_adam + piano, slam 12.75 с, обложка/videoCover 13300 мс. IG REEL + TikTok 13:00. Threads T2 10:00, T5 15:00 (тред), T3 20:00.
- Факты: 11 пропущенных за 17, меньше всех (eplnews + Sportsadda + Newsminimalist); 11 сухих в 17 (eplnews; Archysport — 10 в 16 до Fulham); Fulham 0–4 Brighton 26.12 (eplnews + Hardtackle «consecutive 4-0»); 3-е, 33 очк. (eplnews + Sportsadda + Wikipedia); De Zerbi — тренер Spurs, до Hürzeler тренировал Brighton (Sportsadda 29.12 + tottenhamhotspur.com + F365-заголовок 28.12; назначен в 03.2026 — lavenir + ESPN); апрель 2026 Spurs 2–2 Brighton (tottenhamhotspur.com пресс-конф. + Hardtackle); победа выводит на 2-е — City 34 (Sportsadda + таблица Wikipedia).
- Не брали (1 источник/расхождения): Arsenal 37 или 38 очк.; Spurs 11-е, 23 очк. (Sportsadda); сухие у Vušković vs Verbruggen.
- IG-трендовый звук: Metricool — «Instagram audio catalog is not available (403)» → ig_trend_unavailable. В чт/сб можно пробовать снова, при той же ошибке — бросить.
- Задаче 30.12: итог Spurs–Brighton (поворот к превью) и Everton–City — кандидаты для STORY-SHORT (edm, bm_george).
- 29.12 итог (баннер 30.12 ~00:30 Chisinau, Reel+Story+Threads+Pinterest): Spurs 1–1 Brighton (beIN + ESPN; Marmoush 4' / Kostoulas 33' — beIN + ESPN + NBC). Не брали (1 источник): Brighton 2-е после матча (только ESPN), «штрафной до свистка» (NBC-сводка).

## 2026-12-30 — VARiM Stories (STORY-SHORT, матч 29.12, не сегодняшний)
- История: Hull 0–5 Leeds — «Hull не проигрывал дома → даже Liverpool 1–1 → Leeds came → Five (slam) → Stach x2 со скамейки → Leeds в топ-4 → contenders or one wild night?». engine/story/data/hull-leeds.json → 2026-12-30/hull-leeds_story.mp4 (16.4 с, 7 фраз, speed 1.12 — первый вариант 19.4 с был длинным для SHORT), bm_george + edm, slam 7.05 с, обложка/videoCover 7600 мс. IG REEL + TikTok 13:00. Threads T2 10:00, T5 15:00 (тред), T4 20:00.
- Факты (2+ источника): 0–5 (ESPN + 101GG + dave.sport + mysportstab); голы Calvert-Lewin 5' пен., Justin 37', Elvedi 40', Stach 80', 87' (ESPN + 101GG + mysportstab); перерыв 0–3 (dave.sport + mysportstab + минуты); Stach вышел на замену (101GG + dave.sport); конец беспроигрышной домашней серии сезона (101GG + dave.sport); Hull 1–1 Liverpool 26.12 (ESPN + VAVEL); Leeds 6-е до матча (ESPN + VAVEL), после — топ-4, 30 очк. (ESPN-таблица + 101GG + dave.sport). Everton 0–0 Man City 29.12 (ESPN + mancity.com + VAVEL + 112.ua).
- Не брали (1 источник/расхождение): «9 домашних без поражений» (dave.sport; наши итоги 27.12 давали 9 ещё до Liverpool → было бы 10), «первые 5 голов Leeds в АПЛ с дек. 2020» (только 101GG), выход Stach на 61' (mysportstab, пересказ).
- Ротация Stories: 31.12 STORY · tension · am_michael, IG-тренд — пробовать ещё раз. Threads 31.12: T2 / T5 / T3.

## 2026-12-31 — VARiM Stories (матч 30.12, не сегодняшний)
- История: Aston Villa 2–5 Liverpool (30.12) — «13 без поражений → 2–0 к 26' → Mings red 40' (VAR) → Nyoni 45+8' → Five (slam) → 5 подряд, первый такой камбэк в АПЛ → Liverpool топ-4». engine/story/data/villa-liverpool.json → 2026-12-31/villa-liverpool_story.mp4 (27.5 с, 11 фраз, speed 1.08), am_michael + tension, slam 13.18 с, обложка/videoCover 13700 мс. IG REEL + TikTok 13:00. Threads T2 10:00, T5 15:00 (тред), T3 20:00.
- Факты (2+ источника): 2–5 (Sky + 101GG + Analyst + 3News + ESPN/Yahoo-заголовки); Torres 21', McGinn 26' пен., Nyoni 45+8', Mac Allister 62', Chiesa 71', Koumas 87', Wirtz 89' (Sky + 101GG; Analyst частично); Mings прямая красная 40' после VAR (Sky + 101GG + Analyst без минуты); конец серии Villa 13 без поражений в лиге (Sky + 101GG + Analyst); «первая команда в АПЛ, выигравшая в гостях с разницей 3 после 0–2» (Analyst/Opta + 3News); Liverpool в топ-4 (Sky + 101GG + 3News: 4-е, 33). 30.12 другие: Fulham 1–2 Arsenal, Arsenal +6 (41 vs City 35 — 3News), Ipswich 0–4 Chelsea, Man Utd 2–0 Sunderland (Rashford 2' — 3News; «back-to-back» — BR), Newcastle 2–2 Forest, Coventry 1–3 Brentford, Palace 0–2 Bournemouth.
- Не брали (1 источник): Villa 58 игр без поражений при +2 (Analyst), Iraola впервые обыграл Emery (101GG/Analyst — можно в будущем), Nyoni самый молодой полузащитник-автор гола Liverpool в АПЛ (Analyst), Villa 8-е после матча (Sky). BR ошибочно писал «United 2–0 Fulham».
- IG-тренд 31.12: снова 403 (audio catalog) → ig_trend_unavailable. Второй отказ подряд — дальше НЕ пробовать (сб 02.01 пропустить).
- Ротация Stories: 01.01 STORY-SHORT · lofi · am_adam. Threads 01.01: T2 / T5 / T4. Матчи АПЛ: пт 01.01 Leeds–Everton 20:00 UK; сб 02.01 Coventry–Liverpool 15:00; вс 03.01 Man City–Spurs 16:30 (3News, проверить).

## Итоги на 2027-01-01 (VARiM Stories-превью, STORY-SHORT; модели нет; данные — веб, 2+ источника)
- Leeds – Everton · Premier League (MD19) · KO 2027-01-01 20:00 GMT = 22:00 Chisinau (readeverton + africasoccer + soccernews + Sports Mole) · Elland Road · code LEE/EVE · colors #ffcd00/#003399.
- Story-short «Everton 0 побед в 8 → Leeds 0–5 в Hull, 4-е → Elland Road: unbeaten all season (slam) → tonight → streak ends or statement?» — engine/story/data/leeds-everton.json → 2027-01-01/leeds-everton_story.mp4 (15.5 с, 7 фраз, speed 1.1), am_adam + lofi, slam 7.95 с, обложка/videoCover 8450 мс. IG REEL + TikTok 13:00. Threads T2 10:00, T5 15:00 (тред), T4 20:00.
- Факты: Everton 8 матчей лиги без побед, 3D 5L (africasoccer + readeverton + khelnow); Leeds 4-е, 30 очк. (Sports Mole + africasoccer + khelnow); Leeds без домашних поражений в сезоне, 5W 3D (Sports Mole + africasoccer); 4 домашние победы подряд (soccernews + заголовок africasoccer); Hull 0–5 Leeds (readeverton + Sports Mole + наши итоги 30.12).
- Не брали (1 источник/расхождения): Everton не побеждал на Elland Road с февр. 2021 (SM), ЛЧ впервые с 2000-01 (SM), Leeds впереди Liverpool по разнице (SM), место Everton 13-е/14-е, 1 победа Leeds в 7 последних очных (africasoccer).
- Задаче 02.01: итог Leeds–Everton (поворот к превью: серия продлилась или оборвалась) — кандидат для STORY · epic · bm_george. IG-тренд 02.01 НЕ пробовать (два отказа 403). Threads 02.01: T2 / T5 / T3.
- 01.01 итог (баннер 02.01 ~00:25 Chisinau, Reel+Story+Threads+Pinterest): Leeds 3–1 Everton (theScore + Sofascore + MySportsTab; перерыв 3–0). Голы Okafor 9', Longstaff 24', Calvert-Lewin 45+1' / Alcaraz 80' (theScore + Sofascore). Серия Leeds без домашних поражений продолжается (до матча — SM + africasoccer). Не брали: место Leeds после матча (нет 2 источников), «Everton 9 без побед» (формы расходятся), Archynewsy «2–0» — ошибка.

## Итоги на 2027-01-02 (VARiM Stories-превью; модели нет; данные — веб, 2+ источника)
- Liverpool – Coventry City · Premier League (MD19) · Anfield · KO 2027-01-02 15:00 UK = 17:00 Chisinau (footballwhispers «15:00» + наши итоги 31.12/3News; dailysports «09:00» без пояса — не брали) · code LIV/COV · colors #c8102e/#59cbe8.
- Story-превью «25 лет вне АПЛ → 17-е, 4 поражения в 5 → Anfield, Liverpool забил 5 Villa → Hull said no, 1–1 (slam) → +3 над зоной → upset or rout?» — engine/story/data/liverpool-coventry.json → 2027-01-02/liverpool-coventry_story.mp4 (25.8 с, 10 фраз, speed 1.05), bm_george + epic, slam 16.17 с, обложка/videoCover 16700 мс. IG REEL + TikTok 13:00. Threads T2 10:00, T5 15:00 (тред), T3 20:00 (Wirtz, нейтрально к результату).
- Факты: Coventry 17-е, 16 очк., 3 над зоной (hardtackle + footballwhispers + dailysports); 4 поражения в 5 (hardtackle + footballwhispers LLDLL + dailysports); 25 лет вне топ-дивизиона, последний сезон 2000-01 (Wikipedia 2026-27 PL + dailysports «almost 25 years» без встреч); Liverpool 4-е, 33 (footballwhispers + dailysports); Villa 2–5 Liverpool и Hull 1–1 Liverpool (наши итоги + hardtackle). Тренер Coventry — Lampard (Wikipedia + hardtackle + footballwhispers).
- Не брали (1 источник): Liverpool 4 победы подряд в очных (dailysports), Coventry пропускал ровно 3 в 4 из 5 выездных (footballwhispers), 16 пропущенных за 5 (footballwhispers), Isak 8 без гола (footballwhispers), van Dijk out (hardtackle).
- Задаче 03.01: итог Liverpool–Coventry (поворот к превью) — кандидат для STORY-SHORT · phonk · am_michael; также Man City–Spurs вс 16:30 UK (проверить). Threads 03.01: T2 / T5 / T4.

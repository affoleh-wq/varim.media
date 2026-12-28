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
- 21.12 итог (баннер 22.12 ночью, Reel+Story+Threads+Pinterest): Chelsea 0–2 Aston Villa (Pulse + Football Insider + VAVEL/TNT/Tribuna заголовки; Alysson дубль — Pulse + FI + VAVEL; красная João Gomes после перерыва, Villa в 10 — Pulse + FI). Не брали (1 источник): Villa 7-е / Chelsea 10-е (FI). Имена: Chelsea, Villa; story.short «Alysson double as 10-man Villa win» (с «at Stamford Bridge» — 2 строки).

## Итоги на 2026-12-22 (БЕЗ МОДЕЛИ — varim.net /matches/<slug>/: «A substantiated model estimate is not available»; встроенного браузера нет; данные — OpenSEO + веб, 2+ источника)
- Inter – Lazio · Supercoppa Italiana (финал, один матч) · KO 2026-12-22 20:00 UTC (varim 20:00 UTC + Football Italia 20.00 GMT/21.00 CET + Sports Mole 8.00pm + CBS 3pm ET; верхний блок varim «15:00» — это ET) · code INT/LAZ · colors #0068a8/#87d8f7 · venue San Siro (CBS + Football Italia + Sports Mole + Laziali) · модель: НЕТ · pinLink https://varim.net/matches/inter-vs-lazio-2026-12-22-1398631198/
- При ничьей — доп. время и пенальти (Football Italia + Laziali). Других громких матчей 22.12 нет.
- По программе experiments/EXPERIMENTS.md (вт, неделя 1): S2 QUIZ · tension, 10.5 с (engine/sys/data/inter-lazio-quiz.json → 2026-12-22/inter-lazio_quiz.mp4). IG TRIAL_REEL (вт) + TikTok 13:00, обложка 1000 мс (кадр с вопросом; 3.7 с у квиза — отсчёт). Threads вместо обложки — 3 текстовых: T2 10:00, T3 15:00, T4 20:00. IG-трендовый звук не ставили (videoVolume 0 убил бы тестируемый звук tension) — в log «ig_trend_skipped».
- Хук квиза: «Lazio — unbeaten Serie A leaders. How many of their last 10 games v Inter did Lazio win?» → 0 (varim H2H 10 встреч без побед Lazio + Sports Mole «last win 10 games ago, Aug 2022» + Laziali «failed to beat in last 10»). Разбивка В/Н расходится (varim 8–2, Laziali 7–3) — не публиковали. Lazio 13W 3D в 16 турах, +5 к Inter (CBS + Laziali + Sports Mole).
- Не брали (1 источник/противоречия): «только Lazio непобеждённые в Европе» (Chivu), Inter 9 пропущенных в 3 матчах (Sports Mole; varim даёт Dortmund 1–1, SM 2–1), последняя победа Lazio — август 2022 (только Sports Mole).
- Итог без строки «The model said…». Имена на баннере: Inter, Lazio. Финал может закончиться пенальти — в баннере указывать «(pens)», если так.
- 22.12 итог (баннер 23.12 ~00:30–00:45 Chisinau, Reel+Story+Threads+Pinterest): Inter 1–2 Lazio в основное время (Football Italia + Calciomercato + Goal; Isaksen 29', 56' / Spence 76' — FI + Calciomercato; Goal пишет 65'). Lazio — первая Supercoppa с 2019 (FI); «шестой титул» — только Goal, не брали. Имена: Inter, Lazio.

## Итоги на 2026-12-23 (БЕЗ МОДЕЛИ — varim.net /matches/<slug>/: «A substantiated model estimate is not available»; встроенного браузера нет; данные — OpenSEO scrape varim + веб, 2+ источника)
- Olympiacos – AEK Athens · Super League Greece · KO 2026-12-23 18:00 UTC (varim 18:00 UTC + Sky 6pm UK + SportsGambler/SportyTrader 13:00 ET; Forebet пишет 19:00 GMT — не брали) · code OLY/AEK · colors #e60023/#f2c300 · venue Karaiskakis Stadium · модель: НЕТ · pinLink https://varim.net/matches/olympiakos-piraeus-vs-aek-athens-2026-12-23-1355963760/
- Единственный заметный матч 23.12 (varim /matches/?date=2026-12-23 + Sky: остальное — Шотландия низшие лиги). Не из списка «премиальных», но взят по правилу EXPERIMENTS «система выходит всё равно».
- По программе (ср, неделя 1): S3 HOT · phonk, 10.2 с (engine/sys/data/olympiacos-aek-hot.json → 2026-12-23/olympiacos-aek_hot.mp4). Тезис «Lose tonight, lose the title», доказательства 42 / 35 / 33. IG REEL (ср) + TikTok 13:00, обложка 9500 мс (полный кадр с Agree/No way). Threads T5 (тред из 3) 10:15, T2 15:00, T3 19:30. IG-трендовый звук не ставили.
- Факты: Panathinaikos 42 (Forebet таблица + SportsGambler «7 behind» от 35 + SportyTrader «AEK 9 behind» от 33); Olympiacos 2-е 35 очк. в 14 играх, игра в запасе (SportsGambler + Forebet + SportyTrader); AEK 3-е 33 (SportsGambler + Forebet); AEK 0–0 у Aris, конец серии из 4 побед в лиге (SportyTrader + SportsGambler + varim). Не брали (1 источник/противоречия): Panathinaikos 14W из 15 (только Forebet), форма Olympiacos (varim WWDWW, но в списке поражение 2–4 Milan), H2H 6–2–2 (только varim), El Kaabi/Chiquinho травмы (только Roundtable/Yahoo — один автор).
- Итог без строки «The model said…». Имена на баннере: Olympiacos, AEK.
- 23.12 итог (баннер 24.12 ~00:22–00:30 Chisinau, Reel+Story+Threads+Pinterest): Olympiacos 1–1 AEK (Sofascore + To Vima + football.com; Roca 20' / Rota 90+7' — все три; красных нет). FotMob-снимок был на перерыве 1–0, ESPN gameId 752328 — матч 2025 г., не брать. Таблица после матча (PAO +6/+8) — только To Vima, не брали. Имена: Olympiacos, AEK.

## Итоги на 2026-12-24 (Сочельник: матчей в этот день НЕТ — varim /matches/?date=2026-12-24 сразу переходит к 26.12; модели нет — «A substantiated model estimate is not available»; встроенного браузера нет; данные — OpenSEO + веб, 2+ источника)
- По EXPERIMENTS «система выходит всё равно»: чт = S1 PREVIEW · epic → превью Boxing Day за 2 дня. Взят Hull City – Liverpool (Premier League, MD17) · KO 2026-12-26 17:30 UTC (varim 17:30 UTC + Goal «5:30pm» + KopSector «5.30pm GMT, Sky») · code HUL/LIV · colors #f5a300/#c8102e (homeInk #111111) · venue MKM Stadium · модель: НЕТ · pinLink https://varim.net/matches/hull-city-vs-liverpool-2026-12-26-1325460516/
- Newcastle – Man City (26.12 20:00 UTC) оставлен для задачи 26.12, чтобы не дублировать матч. Задаче 26.12: Hull–Liverpool уже был в превью — брать Newcastle–City.
- Рилс v3 noModel, 17.6 с (engine/reel/data/hull-liverpool.json → 2026-12-24/hull-liverpool_v3.mp4, звук engine/sounds/epic.wav, afade в конце), IG REEL + TikTok 13:00, обложка 3700 мс. IG-трендовый звук не ставили (тестируем epic). Threads: T4 10:30 (A-or-B Boxing Day), T5 15:00 (тред Hull 2017), T2 20:00 (United последние на Рождество: 4 из 34 спаслись — BBC + AFP/Straits Times).
- Хук «At Hull: / Liverpool lost last 3»: Analyst/Opta «beaten in each of their last three PL meetings on home soil» + Redmen 2017 «Hull won previous two home meetings» + BBC/Guardian/Sky 2–0 04.02.2017. Hull дома W3 D5 (Analyst + Metro «not lost at home since promoted»). Liverpool 29 очк., 8 от Arsenal 37 (Metro + AP). Форма HUL L W W D W (varim + Analyst «6-game unbeaten run ended at City»), LIV W W D L L (varim, но Porto исправлено на поражение — Standard «Champions League defeat by Porto»). Out: Gravenberch, Ekitike (Standard + Metro/ранее SM).
- Сцена 1: факты «8 pts off top» и «Sat 18:30 CET» переносились на 2 строки — заменены на «29 pts» / «18:30 CET». Факт-ячейка ≤ ~9 знаков.
- Не брали (1 источник/противоречия): Liverpool 8 побед подряд в АПЛ на Boxing Day (только Analyst), Hull 6-е (до поражения от City, после — не подтверждено), Araujo дисквалифицирован (только Metro), счёт 2015 1–0 (нет источника в этом прогоне).
- 26.12 итог (баннер 27.12 ~00:25 Chisinau, Reel+Story+Threads+Pinterest): Hull 1–1 Liverpool (Khel Now + Sky + TNT + VAVEL + La Tercera; Mac Allister 45+1' / Egan 60' — ESPN + Khel + TNT; спорный гол: Gomez за полем на лечении — Khel + Sky «controversial equaliser»). Имена: Hull, Liverpool.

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

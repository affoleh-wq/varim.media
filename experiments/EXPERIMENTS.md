# Эксперименты VARiM — 22.12.2026 → 04.01.2027 (2 недели)

Решение пользователя 14.12: контент шаблонный, музыка одна и та же → «много разных систем с разным звуком, экспериментировать, понять что нравится аудитории».
Данные: при 8–10 роликах/день TikTok падал до 0–25 просм.; при 1/день — ~110–128. Threads: лучшие посты — «точный счёт угадан 🎯» (464), засуха/серия + вопрос (Málaga 0 wins — 186, Rangers — 86).

## Правила
- Видео: РОВНО 1 в день (IG Reel + TikTok, одно время 13:00, не позже чем за 1 ч до матча). Объём не повышать.
- Threads: 3 текстовых поста в день БЕЗ картинки (10:00, 15:00, 20:00). Короткие, 1–3 строки, вопрос в конце.
- Каждый пост записывать в experiments/log.csv: date,platform,system,sound,match,hook,post_uuid.
- Факты — только varim.net или 2 независимых источника. Без ставок/кэфов. Без хештегов команд. Без «Model estimate», если модели нет.

## Видео-системы
- S1 PREVIEW — текущий v3-рилс матча (engine/reel/run.py). Контрольная группа.
- S2 QUIZ — «угадай за 3 секунды»: вопрос, 3 варианта, отсчёт 3-2-1, ответ (engine/sys, mode QUIZ, пример data/example_quiz.json). Вопрос — удивительный факт к матчу дня.
- S3 HOT TAKE — смелое мнение словами + 3 доказательства + «Agree / No way» (mode HOT). Тезис должен цеплять фанатов, но факты в доказательствах — проверенные.
- S4 NUMBERS — кинетика: 4–6 карточек, по одной цифре в такт (mode KIN). История команды/матча цифрами.
Рендер S2–S4: `python3 engine/sys/run.py <json> <out.mp4>`; перед рендером кадры: `STILL=1.5,3.4,7 python3 engine/sys/run.py <json> /tmp/chk`.

## Звуки (engine/sounds/*.wav, свои, без лицензий)
phonk · lofi · epic · tension · edm · piano. Поле "sound" в JSON (S2–S4). Для S1: заменить engine/sound.wav на engine/sounds/<sound>.wav при сведении.
IG-тест трендового звука: по вт/чт/сб в instagramData добавить audioConfiguration {"audioId":"<поиск: популярный трек из каталога>","audioVolume":70,"videoVolume":0}. Если Metricool отказывает (аккаунт не Business+FB) — записать в log «ig_trend_unavailable» и ставить без него.

## Расписание
| День | Неделя 1 (22–28.12) | Неделя 2 (29.12–04.01) |
|---|---|---|
| Пн | S4 NUMBERS · edm | S4 · phonk |
| Вт | S2 QUIZ · tension | S2 · lofi |
| Ср | S3 HOT · phonk | S3 · epic |
| Чт | S1 PREVIEW · epic | S1 · tension |
| Пт | S2 QUIZ · lofi | S2 · edm |
| Сб | S3 HOT · piano | S3 · edm |
| Вс | S1 PREVIEW · phonk | S4 · piano |
Если громкого матча нет — система всё равно выходит на тему недели (форма, рекорд, серия).

## Threads-системы (ротация по 3 в день)
- T1 RECEIPT — «Called it 🎯» только когда модель реально угадала (сейчас модели нет — пропускать).
- T2 STREAK — засуха/серия цифрой + вопрос («Málaga: 15 games, 0 wins. First win tonight?»).
- T3 HOT — однострочное мнение, провокационное, без фактических ошибок.
- T4 A-OR-B — «Haaland or Kane by May? Reply 1 or 2».
- T5 STORY — тред из 3 постов (descendants): крючок → поворот → вопрос.
Порядок: день 1 — T2,T3,T4; день 2 — T5,T2,T3; день 3 — T4,T5,T2; повтор.

## Как судим (недельный отчёт)
Средние просмотры/досмотр по system и sound отдельно (TikTok, IG), Threads — по T-системам. Через 2 недели: 2 лучшие системы и 2 лучших звука остаются, остальные выкидываем, пробуем 2 новые.

## ЗАМЕНА с 25.12 (решение: «вау/дофамин», пользователь отдал решение мне)
Видео-системы S2–S4 и Plinko отклонены пользователем как «не прикольно». Основной видео-формат теперь — **VARiM Stories** (engine/story):
- 20–30 с драматичная история: андердог, крах, рекорд, серия. Голос рассказчика (Kokoro, офлайн), субтитры по словам, «удар» в кульминации (slam: вспышка + тряска + бас), музыка приглушается под голос.
- Источник историй — реальные результаты последних дней (итоги в LEARNINGS / проверенные 2 источниками). Структура: крючок (цифра-шок) → ожидание → поворот (slam) → вывод → вопрос.
- Ротация: голоса am_michael / am_adam / bm_george; звуки tension / epic / phonk. Записывать в log.csv (system=STORY, sound=<звук>+<голос>).
- Установка в каждом запуске: `pip install -q --break-system-packages kokoro-onnx soundfile`; модели: `curl -sL -o /tmp/kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx` и `curl -sL -o /tmp/kv.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin`.
- Рендер: `python3 engine/story/run.py <json> <out.mp4>`, пример engine/story/example_slavia.json; кадры: `STILL=1.5,9.6,12.6 python3 engine/story/run.py <json> /tmp/chk`.
- 1 видео в день (IG Reel + TikTok 13:00). Threads — 3 текстовых поста в день, как выше.

## Итоги недели до 2026-12-27 (reports/week-2026-12-21.md)
Данные (Metricool, 22–27.12): TikTok S1 118 · S2 128 · S3 131 · STORY 116 (3 шт.) — коридор 109–131, шум. IG: STORY 40 в среднем (118/1/1, пропуск 77.1% на Lazio), S1/S3 по 1 (пропуск 100%), S2 Trial Reel — нет данных. Звуки TikTok: tension 121.5 · epic 121 · phonk 120; IG только tension 118 (1 ролик). IG-трендовый звук не тестировался (все `ig_trend_skipped`). Threads: T2 54.5 · T5 38.3 · T4 9.3 · T3 9.0, ответов на вопросы 0.
Решения:
1. STORY — основная система, S2–S4 не возвращать. Новая вторая система в тест: **STORY-SHORT** — 12–15 с, 6–7 фраз, slam ~7–9 с (тот же engine/story, короче текст). Записывать system=STORY-SHORT.
2. Звуки: на неделе 2 по ролику piano, edm, lofi + повтор tension/epic/phonk → 04.01 выбрать 2 лучших (критерий: IG пропуск 3 с и ср. время, затем TikTok).
3. IG-трендовый звук вт/чт/сб — делать реально (audioConfiguration, audioVolume 70, videoVolume 0, голос рассказчика будет заглушён → ставить 30/100 при голосе); отказ Metricool → `ig_trend_unavailable`.
4. Threads: T2 и T5 каждый день; третий слот T3/T4 через день. 04.01: T3/T4 вылетают, если среднее < 15.
5. Итоги матчей в ленту IG не ставить (1.8 в среднем) — только IG Story/Threads/Pinterest.

### Расписание неделя 2 (29.12–04.01) — ЗАМЕНЯЕТ колонку «Неделя 2» выше
| День | Видео (IG Reel + TikTok 13:00) | IG-тренд | Threads 10:00 / 15:00 / 20:00 |
|---|---|---|---|
| Вт 29.12 | STORY · piano · am_adam | да | T2 / T5 / T3 |
| Ср 30.12 | STORY-SHORT · edm · bm_george | — | T2 / T5 / T4 |
| Чт 31.12 | STORY · tension · am_michael | да | T2 / T5 / T3 |
| Пт 01.01 | STORY-SHORT · lofi · am_adam | — | T2 / T5 / T4 |
| Сб 02.01 | STORY · epic · bm_george | да | T2 / T5 / T3 |
| Вс 03.01 | STORY-SHORT · phonk · am_michael | — | T2 / T5 / T4 |
| Пн 04.01 | STORY · piano · am_adam | — | T2 / T5 / T3 |
Отчёт 04.01 (неделя 2): финальное решение — 2 системы, 2 звука, 2 новые системы в тест, расписание на 05–18.01.

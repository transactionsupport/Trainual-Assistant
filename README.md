# Team Minik Trainual Assistant

Search page for Team Minik's published Trainual content: https://transactionsupport.github.io/Trainual-Assistant/

It indexes **titles only** (subjects, topics, steps, quizzes) and links each result into Trainual,
where agents log in to read it. No Trainual body text is stored here, because this site is public.

## Updating
1. Edit `tools/data.txt` (S = subject, T = topic/quiz/video, s = step; format `TAG|id|title`).
2. Run `python3 tools/build.py tools/data.txt data.json`.
3. Change `UPDATED` in `index.html`, commit and push.

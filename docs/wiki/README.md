# Страницы вики

GitHub Wiki — отдельный репозиторий (`MedicineSimulator.wiki.git`), в который у сессии Claude нет права записи, поэтому страницы лежат здесь. Чтобы опубликовать их в вики:

```bash
git clone https://github.com/zhaneltemirzhan1-cyber/MedicineSimulator.wiki.git
cd MedicineSimulator.wiki
git rm Home.asciidoc          # заглушка GitHub; её заменит Home.md
cp ../MedicineSimulator/docs/wiki/*.md .
rm README.md
git add -A && git commit -m "Add project wiki pages" && git push origin master
```

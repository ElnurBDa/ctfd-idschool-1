# Title

Linus

# Category and Tag

forensics

## Description

Can evolution answer which really came first? So is it the Linus or the Linux?

It does not matter. Forget about it. Really. Just get the flag out of this thing.

`chicken.egg`

## To Prepare

- The Flag: `IDSCTF{Linus-appr0ved-}`
```bash
sqlite3 chicken.egg "DROP TABLE IF EXISTS chickens; DROP TABLE IF EXISTS eggs; CREATE TABLE chickens (id INTEGER PRIMARY KEY, name TEXT NOT NULL, breed TEXT, hatched_on TEXT); CREATE TABLE eggs (id INTEGER PRIMARY KEY, chicken_id INTEGER NOT NULL, laid_on TEXT NOT NULL, size TEXT, color TEXT, FOREIGN KEY(chicken_id) REFERENCES chickens(id)); INSERT INTO chickens (name, breed, hatched_on) VALUES ('SCTinupprd-}','Rhode Island Red','2024-03-12'),('Cluck Norris','Leghorn','2023-08-01'),('Feather Locklear','IDF{Ls-a0ve','2024-06-25'); INSERT INTO eggs (chicken_id, laid_on, size, color) VALUES (1,'2026-01-15','L','Brown'),(1,'2026-01-16','M','Brown'),(2,'2026-01-16','XL','White'),(3,'2026-01-17','S','Cream');"

```

## To Solve

```bash
sqlite chicken.egg

.table

select * from chicken;
```

and then combine in clever way

## Points

100

## Hint

### 1st Hint (-50 points)

sqlite

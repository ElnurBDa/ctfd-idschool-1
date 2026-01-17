# Title

Berners-Lee

# Category and Tag

forensics

## Description

Linus Torvalds is renowned for creating both the Linux kernel and the Git version control system. He began developing Linux in 1991 as a free alternative to the MINIX operating system, which has since grown to power most of the world's servers and Android devices. Torvalds later created Git in 2005 specifically to manage the large, distributed development of the Linux kernel itself, which required a high-speed, distributed version control system that was not commercially available at the time.

You maybe spent some time to read this. So, sometimes no need to read. Just download and start doing it.

## To Prepare

- The Flag: `IDSCTF{do-not-pushcatastrophy-expected}`

```bash
git init
echo not-really > that-would-be-intersting-to-find
git add .
git commit -m "done-i-hope"
echo "IDSCTF{do-not-push" > .env.dev
git add .
git commit -m "catastrophy-expected}"
zip -r gitdot.zip .git/
```

## To Solve

`tig`

## Points

150

## Hint

### 1st Hint (-30 points)

git remembers it all


# Title

Salt

# Category and Tag

steg

## Description

...And Now You Don't

See the image attached.

And by the way, I hope you liked these tasks. I spent too much time for those tasks. And btw, regarding the password for this challange. I do not want to say where it is located at. But it is very near. You may need to purchase a toyuq doner to find the password. YOu will never believewhat is the passowrd. As tthe paragprah is degrararading, you may have some sus about it. And, of course Steakology sometimesis not that sekur way.

## To Prepare

- The Flag: `IDSCTF{cyber-secure-steg-but-almost-not}`
```bash
echo 'IDSCTF{cyber-secure-steg-but-almost-not}' > secret.txt

steghide embed -cf X_X.jpg -ef secret.txt
# regarding
```

## To Solve

```bash
steghide extract -sf X_X.jpg
# regarding
```

## Points

150

## Hint

### 1st Hint (-30 points)

You should crack it!

### 2nd Hint (-20 points)

cewl tool can be overengineering for this kind of task. But may help anyways. I am not sure. But you got the idea.

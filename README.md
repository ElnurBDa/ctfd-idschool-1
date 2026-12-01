<div align="center">
  <img src="logo/logo.svg" alt="IDSchool CTF Logo" width="600">
</div>

# IDSchool CTF #1

> A Capture The Flag competition focused on cybersecurity fundamentals, practical hacking skills, and defensive thinking.

- **Event Duration:** 24-25.01.2026
- **Organized by:** Elnur Badalov

---

## 📋 Overview

IDSchool CTF #1 is a comprehensive CTF competition featuring 21 challenges across multiple categories. This repository contains all challenge files, solutions, and infrastructure setup for the event.

## 🎯 Challenge Categories

- **Misc** - General challenges and warm-ups
- **Crypto** - Cryptography and encoding challenges
- **Forensics** - Digital forensics, file analysis, and network traffic
- **Steganography** - Hidden data in images and files
- **OSINT** - Open Source Intelligence gathering

## 🚩 Flag Format

All flags follow the format: `IDSCTF{...}`

## 📊 Scoring System

- **Scoring Function:** Logarithmic
- **Decay:** 10
- **Minimum Value:** 60% of initial value
- **Initial Values:** As specified in each challenge's MD file

## 📁 Repository Structure

```
ctfd-idschool/
├── challenges/          # All CTF challenges (ch0-ch20)
│   ├── ch0/            # Welcome challenge
│   ├── ch1-ch20/       # Main challenges
│   └── README.MD       # Challenge configuration
├── pages/              # CTFd pages (about, rules, FAQ)
├── styles/             # Custom theme styling
├── logo/               # CTF branding assets
└── stats/              # Post-CTF statistics
```

## 🎮 Challenges

### Misc
- **ch0 - Welcome** (20 pts) - [Challenge Description](challenges/ch0/WELCOME.MD)

### Crypto
- **ch1 - Earth** (50 pts) - [Challenge Description](challenges/ch1/EARTH.MD)
- **ch2 - Aurora** (100 pts) - [Challenge Description](challenges/ch2/AURORA.MD)
- **ch3 - Solaria** (100 pts) - [Challenge Description](challenges/ch3/SOLARIA.MD)
- **ch4 - Florina** (100 pts) - [Challenge Description](challenges/ch4/FLORINA.MD)
- **ch5 - Trantor** (125 pts) - [Challenge Description](challenges/ch5/TRANTOR.MD)
- **ch6 - Anacreon** (125 pts) - [Challenge Description](challenges/ch6/ANACREON.MD)
- **ch7 - Terminus** (200 pts) - [Challenge Description](challenges/ch7/TERMINUS.MD)
- **ch8 - Comporellon** (150 pts) - [Challenge Description](challenges/ch8/COMPORELLON.MD)

### Steganography
- **ch9 - Mint** (125 pts) - [Challenge Description](challenges/ch9/MINT.MD)
- **ch10 - Cinnamon** (75 pts) - [Challenge Description](challenges/ch10/CINNAMON.MD)
- **ch11 - Pepper** (75 pts) - [Challenge Description](challenges/ch11/PEPPER.MD)
- **ch12 - Sugar** (125 pts) - [Challenge Description](challenges/ch12/SUGAR.MD)
- **ch13 - Salt** (150 pts) - [Challenge Description](challenges/ch13/SALT.MD)

### Forensics
- **ch14 - Linus** (100 pts) - [Challenge Description](challenges/ch14/LINUS.MD)
- **ch15 - Richard** (100 pts) - [Challenge Description](challenges/ch15/RICHARD.MD)
- **ch16 - Berners-Lee** (150 pts) - [Challenge Description](challenges/ch16/BERNERSLEE.MD)
- **ch17 - The Humble Author** (100 pts) - [Challenge Description](challenges/ch17/THE-HUMBLE-AUTHOR.MD)

### OSINT
- **ch18 - Krokodil** (100 pts) - [Challenge Description](challenges/ch18/KROKODIL.MD)
- **ch19 - Ratification** (100 pts) - [Challenge Description](challenges/ch19/RATIFICATION.MD)
- **ch20 - Imposter** (100 pts) - [Challenge Description](challenges/ch20/IMPOSTER.MD)

## 🛠️ Setup Instructions

### For CTFd Deployment

1. **Import Challenges:**
   - Each challenge folder contains a `.MD` file with challenge metadata
   - Import these into CTFd using the challenge import feature

2. **Configure Scoring:**
   - Set scoring function to Logarithmic
   - Set decay to 10
   - Set minimum to 60% of initial value

3. **Add Pages:**
   - Import pages from the `pages/` directory:
     - `about.md` - About page
     - `rules.md` - Competition rules
     - `faq.md` - Frequently asked questions
     - `index.html` - Landing page

4. **Customize Theme:**
   - Apply custom styles from `styles/theme-header.css`
   - Add logo assets from `logo/` directory

### For Challenge Preparation

Each challenge folder contains:
- **Challenge Description** (`.MD` file) - Challenge metadata, description, hints, and points
- **Challenge Files** - Any files needed for the challenge (images, scripts, data files, etc.)
- **Solution Notes** - Preparation instructions in the "To Prepare" section

## 📈 Post-CTF Statistics

<div align="center">

### Category Breakdown
![Category Breakdown](stats/Category%20Breakdown.png)

### Point Breakdown
![Point Breakdown](stats/Point%20Breakdown.png)

### Score Distribution
![Score Distribution](stats/Score%20Distribution.png)

### Solve Counts
![Solve Counts](stats/Solve%20Counts.png)

### Solve Percentages per Challenge
![Solve Percentages per Challenge](stats/Solve%20Percentages%20per%20Challenge.png)

### Submission Percentages
![Submission Percentages](stats/Submission%20Percentages.png)

</div>

## 🎓 Learning Objectives

This CTF covers:
- **Encoding/Decoding** - Base32, Base64, Base36
- **Cryptography** - Substitution ciphers, frequency analysis
- **Digital Forensics** - File analysis, SQLite databases, Git forensics
- **Network Analysis** - PCAP file analysis, FTP traffic
- **Steganography** - Image manipulation, hidden data extraction
- **OSINT** - GitHub investigation, user profiling
- **Programming** - Code completion, reverse engineering

## 📄 License

Released under the [MIT License](LICENSE) — free to use and modify, including for your own CTF events; please keep the copyright and license notice.

---

**Happy Hacking! 🚩**


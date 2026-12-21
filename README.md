# Learn Linux in 5 Minutes Crash Course

**Live site:** https://learnlinuxin5minutes.learnlinuxforwork.com

The public companion guide for the *Learn Linux in 5 Minutes Crash Course* video from [Learn Linux For Work](https://learnlinuxforwork.com), part of the **Linux Desktop for Work** series. It includes a free one-page cheat sheet you can download.

- 📄 [Download the cheat sheet (PDF)](cheatsheet/learn-linux-in-5-minutes-cheatsheet.pdf)
- 📚 Nine lessons that follow the video chapters, with copyable commands
- 🧪 A cheat sheet table and a five-minute practice challenge

## Courses

| Course | Level |
|---|---|
| [Linux Fundamentals](https://learnlinuxforwork.com/courses/linux-fundamentals) | Beginner · 41 lessons |
| [Linux Desktop for Work](https://learnlinuxforwork.com/courses/linux-desktop-for-work) | Beginner · 24 lessons |
| [LFCS: Linux Foundation Certified SysAdmin](https://learnlinuxforwork.com/courses/lfcs) | Intermediate · 38 lessons |
| [RHCSA: Red Hat Certified System Administrator](https://learnlinuxforwork.com/courses/rhcsa) | Intermediate · 40 lessons |

All courses: https://learnlinuxforwork.com/courses

## Repo layout

```
index.html                 companion guide (GitHub Pages site)
logo.png                   Learn Linux For Work logo
cheatsheet/cheatsheet.html cheat sheet source
cheatsheet/*.pdf           printable cheat sheet (US Letter, 1 page)
cheatsheet/*-preview.png   preview image used on the page
CNAME                      custom domain for GitHub Pages
```

## Rebuilding the cheat sheet

Edit `cheatsheet/cheatsheet.html`, then render it with headless Chrome:

```bash
google-chrome --headless=new --no-pdf-header-footer \
  --print-to-pdf=cheatsheet/learn-linux-in-5-minutes-cheatsheet.pdf \
  "file://$PWD/cheatsheet/cheatsheet.html"
pdftoppm -png -r 110 -singlefile cheatsheet/learn-linux-in-5-minutes-cheatsheet.pdf cheatsheet/cheatsheet-preview
```

© 2026 Learn Linux For Work

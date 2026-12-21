# Learn Linux in 5 Minutes Crash Course

**Live site:** https://learnlinuxin5minutes.learnlinuxforwork.com

**Watch the video:** [Learn Linux in 5 Minutes (What You Will Actually Use at Work)](https://youtu.be/-sffgRV-njQ)

## ⬇️ Download the free cheat sheet

[![Learn Linux in 5 Minutes cheat sheet](cheatsheet/cheatsheet-preview.png)](https://github.com/learnlinuxforwork/learnlinuxin5minutes.learnlinuxforwork.com/raw/main/cheatsheet/learn-linux-in-5-minutes-cheatsheet.pdf)

**[Download for print (US Letter, 1 page)](https://github.com/learnlinuxforwork/learnlinuxin5minutes.learnlinuxforwork.com/raw/main/cheatsheet/learn-linux-in-5-minutes-cheatsheet.pdf)** · **[Download for phones (one column, 4 pages)](https://github.com/learnlinuxforwork/learnlinuxin5minutes.learnlinuxforwork.com/raw/main/cheatsheet/learn-linux-in-5-minutes-cheatsheet-mobile.pdf)** · [Latest release](https://github.com/learnlinuxforwork/learnlinuxin5minutes.learnlinuxforwork.com/releases/latest) · [View in GitHub](cheatsheet/learn-linux-in-5-minutes-cheatsheet.pdf)

One printable page (US Letter) with every command from the video. Practise them in the [Linux Playgrounds](https://learnlinuxforwork.com/portal/playgrounds).

The public companion guide for the *Learn Linux in 5 Minutes Crash Course* video from [Learn Linux For Work](https://learnlinuxforwork.com), part of the **Linux Desktop for Work** series. It includes a free one-page cheat sheet you can download.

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
cheatsheet/cheatsheet-mobile.html  phone version source (one column)
cheatsheet/*-cheatsheet.pdf        printable cheat sheet (US Letter, 1 page)
cheatsheet/*-mobile.pdf            phone cheat sheet (one column, 4 pages)
cheatsheet/*-preview.png   preview image used on the page and README
cheatsheet/logo-mark.png   cropped logo used in the PDF header
CNAME                      custom domain for GitHub Pages
tools/check.py             checks index.html before each push
.githooks/pre-push         runs the check on git push
```

## Checking the page before you push

After cloning, turn on the push check once:

```bash
git config core.hooksPath .githooks
```

Every `git push` then runs `python3 tools/check.py`, which refuses the push if the HTML tags don't open and close in order, if the video box holds anything but the player, or if the lessons and chapter list fail to render in headless Chrome (a script error). Run it by hand any time.

## Rebuilding the cheat sheet

Edit `cheatsheet/cheatsheet.html`, then render it with headless Chrome:

```bash
google-chrome --headless=new --no-pdf-header-footer \
  --print-to-pdf=cheatsheet/learn-linux-in-5-minutes-cheatsheet.pdf \
  "file://$PWD/cheatsheet/cheatsheet.html"
pdftoppm -png -r 110 -singlefile cheatsheet/learn-linux-in-5-minutes-cheatsheet.pdf cheatsheet/cheatsheet-preview
```

The phone version is built the same way from `cheatsheet/cheatsheet-mobile.html` into `cheatsheet/learn-linux-in-5-minutes-cheatsheet-mobile.pdf`.

## 📜 License and terms

> [!NOTE]
> **This repository is public.** Download it, or [fork it](https://github.com/learnlinuxforwork/learnlinuxin5minutes.learnlinuxforwork.com/fork) to make your own copy on GitHub.
>
> - **License:** [GNU AGPL v3.0 or later](LICENSE). See also [learnlinuxforwork.com/license](https://learnlinuxforwork.com/license).
> - **Terms and conditions:** by using this project you agree to the [Learn Linux for Work terms](https://learnlinuxforwork.com/terms).
> - **Where our content may not be used:** Learn Linux For Work content, including this guide, the cheat sheets, the Learn Linux For Work name and logo, our GitHub repositories and our YouTube videos, may not be used, linked to or embedded by any site, company, non-profit or organization that promotes, sells or distributes NSFW (not safe for work) content, pornography, religious intolerance, racism or alcohol.
> - **Support:** [Support Learn Linux for Work](https://pay.sheastech.io/b/aEU039dindBv6UU14l). An open source project of Shea's Tech, LLC.

© 2026 Learn Linux For Work

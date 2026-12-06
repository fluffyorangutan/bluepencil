# bluepencil · fix a pdf, save it as pdf or word

Two tools. Pick one.

**get it.**
```
git clone https://github.com/fluffyorangutan/bluepencil.git
```

| you want to | use |
|---|---|
| fix a few lines in a PDF, then save it as PDF or Word | `bluepencil.html` |
| turn a whole PDF into a Word file to edit in Pages | `convert/pdf-to-word.command` |

## bluepencil · the app

**what you need.** A Mac or PC with Chrome. Internet: the page loads PDF.js from `cdnjs.cloudflare.com` and its fonts from `fonts.googleapis.com` and `fonts.gstatic.com`. These hosts see your IP address. Your PDF is not sent to them.

1. Double-click `bluepencil.html`. It opens in your browser.
2. Drop a PDF on the window. Or press **Choose a PDF…**.
3. Click any line of text. Type the fix. Press **enter**.
4. Press **esc** while typing to put the line back as it was.
5. Press **Save as…** at the top right.
6. Pick **PDF** or **Word**. Press **Save**.

**PDF.** The print window opens. Pick **Save as PDF** there. The file looks the same as the original, with your fixes.

**Word.** A `.docx` file lands in your Downloads folder. Your fixes are in it. Open it in Word or Pages. The layout may shift a little.

**the page numbers on the left.** Click one to go to that page. A small dot means that page has fixes.

**your file stays on your computer.** Nothing is uploaded.

## convert · pdf to word, the whole file

**what you need.** A Mac with python3 and Pages. Internet on the first run only.

1. Double-click `convert/pdf-to-word.command`.
2. Pick one or more PDFs.
3. Wait. The first run installs the converter. That takes a few minutes, once.
4. A `.docx` appears next to each PDF and opens in Pages.

**if it will not open.** Right-click the file · Open · Open. macOS asks once.

**if it says python3 is missing.** Open Terminal, paste this, press enter, then try again:
```
xcode-select --install
```

**limits.**
- The typesetter's fonts are not in the `.docx`. Pages swaps them. Line and page breaks can shift.
- Scanned PDFs have no text. They are skipped. They need OCR first.
- The `.venv` folder next to the script is the installed converter. Leave it there.

## which one

The app keeps your fixes. The script keeps more of the layout. Use the app when you fixed lines. Use the script when you did not.

## files

| file | what |
|---|---|
| [bluepencil.html](bluepencil.html) | the app · one file |
| [convert/](convert/) | the pdf to word script · [convert/README.md](convert/README.md) |
| [VERSION](VERSION) | the release stamp, one line · the one source |
| [version.js](version.js) | made from VERSION by [tools/stamp.py](tools/stamp.py) · the page opens from disk and cannot read VERSION itself |
| [CREDITS.md](CREDITS.md) | who and what made this · fonts · libraries · ai |
| [LICENSE](LICENSE) | MIT |

**the stamp.** The last line of the app's footer shows the stamp. The convert script prints it when it starts and as the last line of its usage. To change it, edit VERSION, then run `python3 -B tools/stamp.py`.

## licence

MIT covers everything in this repo · [LICENSE](LICENSE) · [LICENSES/MIT.txt](LICENSES/MIT.txt). The fonts and PDF.js load from the web under their own licences · see [CREDITS.md](CREDITS.md).

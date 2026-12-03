# Grade 8 Drama lessons

Classroom site: one page per lesson (goal, success criteria, challenge, build) plus a Teacher notes toggle and a Randomizer split-screen toggle.

Pages are generated static HTML in the repo root. Serve with GitHub Pages (Settings > Pages > Deploy from branch > main / root).

## Regenerating the pages
`tools/parse.py` reads the slide deck files (project/slides/*.html and project/deck.json, downloaded from the Slides artifact into /home/claude/src) and `tools/build.py` writes the HTML pages, using `assets/style.css` and `assets/app.js`. Set the randomizer link at the top of `build.py`.

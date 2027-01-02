#!/bin/bash
R=/home/claude/wt2; D=/home/claude/bd/sq/_site
rm -rf $D && cp -a $R/site $D && cp -r $R/icerik $D/ && cp $R/google*.html $D/ && python3 $R/.github/duzen.py $D >/dev/null 2>&1 && echo built

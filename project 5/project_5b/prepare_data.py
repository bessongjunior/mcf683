"""Builds data/sentences.txt.gz from the Leipzig Corpora Collection, French web text from Cameroon (2015, CC BY)."""
import gzip, tarfile, urllib.request

NAME = "fra-cm_web_2015_100K"
urllib.request.urlretrieve(f"https://downloads.wortschatz-leipzig.de/corpora/{NAME}.tar.gz", "data/corpus.tar.gz")
with tarfile.open("data/corpus.tar.gz") as tar:
    lines = tar.extractfile(f"{NAME}/{NAME}-sentences.txt").read().decode().splitlines()
    sources = tar.extractfile(f"{NAME}/{NAME}-sources.txt").read().decode()
with gzip.open("data/sentences.txt.gz", "wt") as out:
    out.write("\n".join(line.split("\t", 1)[1] for line in lines))
open("data/sources.txt", "w").write(sources)
import os
os.remove("data/corpus.tar.gz")

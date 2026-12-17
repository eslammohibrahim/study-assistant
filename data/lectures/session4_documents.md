# Session 4: Secure document ingestion and chunking

## Every upload is a stranger's claim
The upload makes six claims; each is checked.

## Four problems, four solutions
1. A stranger controls the name, type and size: file_checks.py with an allowlist, magic bytes and a size limit.
   Rule: allowlist, never a blocklist.
2. The path could escape our folder: repositories/files.py, we choose the name and the folder.
3. PDF text comes out broken (Arabic letter forms, hidden characters): cleaning.py with NFKC, remove hidden characters, fix spaces.
   Rule: look at what comes out first.
4. The model can't read the whole file every time: chunking.py with overlap.
   Rule: send only the part that answers.

## Numbers
- 6 claims in the upload, 6 rules.
- 4 clinic documents ingested.
- 0 files trusted by their name.

Suggested chunk: about 800 characters with 120 overlap.

# Audit log of our own scripts

One line for each reviewed script, newest last:

`YYYY-MM-DD | <path> | <result> | <note> | <version>`

Results: `passed`, `changed`, `skipped`, `kept`, `archived`, `dropped`. The version is the first 10
characters of the git blob, and `-` for `kept`, `archived` and `dropped`.
2027-01-01 | other/github-assets-uploader(sample).sh | archived | The old sample of the release uploader is deleted; `scripts/upload.sh` has done this work since April 2026. | -

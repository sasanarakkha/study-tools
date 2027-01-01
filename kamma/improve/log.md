# Audit log of our own scripts

One line for each reviewed script, newest last:

`YYYY-MM-DD | <path> | <result> | <note> | <version>`

Results: `passed`, `changed`, `skipped`, `kept`, `archived`, `dropped`. The version is the first 10
characters of the git blob, and `-` for `kept`, `archived` and `dropped`.

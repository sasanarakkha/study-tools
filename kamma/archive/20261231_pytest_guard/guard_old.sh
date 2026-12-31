#!/bin/bash
# Blocks bare pytest Bash calls (no specific test file) to prevent memory explosions.
CMD=$(jq -r '.tool_input.command // ""')

# Pass through if no pytest in command
echo "$CMD" | grep -qE '\bpytest\b' || exit 0

# Pass through if a specific tests/*.py file is given
echo "$CMD" | grep -qE 'pytest\s+tests/[^ ]+\.py' && exit 0

# Block: bare pytest without a specific file
echo '{"decision":"block","reason":"Bare pytest blocked to prevent memory explosion. Use: uv run pytest tests/<specific_file>.py -v"}'
exit 2

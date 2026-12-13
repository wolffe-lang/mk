#!/bin/bash
# Exercise the corpus harness with known build results and no digest tool on PATH.
set -euo pipefail
cd "$(dirname "$0")/.."

git_dir=$(git rev-parse --absolute-git-dir)
sandbox=$(mktemp -d)
trap 'rm -rf "$sandbox"' EXIT
mkdir -p "$sandbox/bin" "$sandbox/tree/tests"
cp test.sh "$sandbox/tree/"
cp -R tests/corpus "$sandbox/tree/tests/"
for tool in basename cat cp diff dirname find git grep head ls mktemp rm sed sort tr; do
    ln -s "$(command -v "$tool")" "$sandbox/bin/$tool"
done

# Both builders leave the same files. Only the oracle in the mismatched
# linear case writes a different byte to the output.
cat > "$sandbox/tree/mk" <<'EOF'
#!/bin/sh
case "${1:-}" in
    --version) printf '%s\n' 'GNU Make 4.4.1' ;;
    -C)
        byte=a
        if [ "${0##*/}" = gmake ] && [ "$B1_DIFFER" = yes ] &&
           grep -q '^all: c$' "$2/Makefile"; then
            byte=b
        fi
        printf '%s' "$byte" > "$2/b1-test.out"
        ;;
    *) exit 2 ;;
esac
EOF
chmod +x "$sandbox/tree/mk"
ln -s "$sandbox/tree/mk" "$sandbox/bin/gmake"

run_harness() (
    cd "$sandbox/tree"
    env -i HOME="$HOME" SHELL=/bin/sh PATH="$sandbox/bin" TMPDIR="${TMPDIR:-$sandbox}" \
        GIT_DIR="$git_dir" GIT_WORK_TREE="$sandbox/tree" MAKE=gmake B1_DIFFER="$1" \
        /bin/bash ./test.sh --b1-only
)

check() {
    local control_rc=0 mismatch_rc=0 control mismatch
    control=$(run_harness no 2>&1) || control_rc=$?
    mismatch=$(run_harness yes 2>&1) || mismatch_rc=$?
    if [ "$control_rc" -eq 0 ] &&
       grep -qx 'Results: 8 passed, 0 failed (expected: 8)' <<< "$control" &&
       [ "$mismatch_rc" -eq 1 ] &&
       grep -qx 'FAIL: B1 linear' <<< "$mismatch" &&
       grep -qx 'Results: 7 passed, 1 failed (expected: 8)' <<< "$mismatch"; then
        echo 'ok b1-compares-bytes-without-md5'
    else
        printf 'Equal trees (exit %s):\n%s\nDifferent bytes (exit %s):\n%s\n' \
            "$control_rc" "$control" "$mismatch_rc" "$mismatch"
        echo 'FAIL b1-compares-bytes-without-md5'
        return 1
    fi
}
check

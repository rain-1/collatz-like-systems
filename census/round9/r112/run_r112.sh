#!/usr/bin/env bash
# run_r112.sh: resumable driver for the r <= 112 cycle enumeration (see README.md).
#
#   ./run_r112.sh start [-j N]    start in the background (detached; log in driver.log), N <= 4
#   ./run_r112.sh run   [-j N]    the same in the foreground (Ctrl-C stops; finished chunks are kept)
#   ./run_r112.sh only ID...      run the listed chunk IDs one at a time in the foreground
#   ./run_r112.sh stop            graceful stop: no new chunks; running chunks finish (<= ~10 min)
#   ./run_r112.sh kill            immediate stop: kills the driver and its enumerators; unfinished
#                                 chunks are discarded and re-run on the next start
#   ./run_r112.sh status          progress, measured time per chunk, projected remaining time
#
# Files: chunks.txt (the partition, from make_chunks.py), out/out_ID.txt (finished chunk outputs),
# out/out_ID.txt.part (a chunk in progress, never counted), progress.txt (one DONE line per finished
# chunk: ID LO HI SHA256 counts seconds date). A chunk counts as finished only if its DONE line is
# present AND out/out_ID.txt exists with that SHA256 and a RANGE line equal to "RANGE LO HI".
# Every enumerator is started as: ulimit -v 2000000; nice -n 19 <this dir>/enum112 LO HI
set -u
DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$DIR" || exit 1
CHUNKS=chunks.txt
PROG=progress.txt
OUT=out
BIN=$DIR/enum112
MAXJ=4

die() { echo "run_r112.sh: $*" >&2; exit 1; }

chunk_line() { awk -v id="$1" '$1 == id { print $2, $3; f = 1 } END { exit !f }' "$CHUNKS"; }

is_done() {   # is_done ID LO HI
    local id=$1 lo=$2 hi=$3 f=$OUT/out_$1.txt rec sha
    [ -f "$f" ] || return 1
    rec=$(awk -v id="$id" -v lo="$lo" -v hi="$hi" '$1 == "DONE" && $2 == id && $3 == lo && $4 == hi { s = $5 } END { print s }' "$PROG" 2>/dev/null)
    [ -n "$rec" ] || return 1
    sha=$(sha256sum "$f" | cut -d' ' -f1)
    [ "$sha" = "$rec" ] || return 1
    grep -q "^RANGE $lo $hi " "$f"
}

worker() {    # worker ID : run one chunk and record it
    local id=$1 lo hi part fin t0 t1 rc sha counts dt
    [ -e STOP ] && exit 0
    read -r lo hi < <(chunk_line "$id") || die "unknown chunk $id"
    is_done "$id" "$lo" "$hi" && { echo "skip $id (done)"; exit 0; }
    part=$OUT/out_$id.txt.part
    fin=$OUT/out_$id.txt
    t0=$(date +%s.%N)
    ( ulimit -v 2000000; exec nice -n 19 "$BIN" "$lo" "$hi" ) > "$part" 2> "$OUT/err_$id.txt"
    rc=$?
    t1=$(date +%s.%N)
    if [ $rc -ne 0 ] || ! grep -q "^RANGE $lo $hi " "$part" || ! grep -q '^HIST' "$part"; then
        echo "chunk $id FAILED (exit $rc); output kept in $part" >&2
        exit 0          # do not stop the other workers; the chunk stays pending
    fi
    [ -s "$OUT/err_$id.txt" ] || rm -f "$OUT/err_$id.txt"
    mv -f "$part" "$fin"
    sha=$(sha256sum "$fin" | cut -d' ' -f1)
    counts=$(grep '^RANGE' "$fin" | cut -d' ' -f4-)
    dt=$(printf "%.1f" "$(echo "$t1 - $t0" | bc)")
    (
        flock 9
        echo "DONE $id $lo $hi $sha $counts secs=$dt date=$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$PROG"
    ) 9> progress.lock
    echo "done $id [$lo, $hi) ${dt}s $counts"
}

pending() {
    while read -r id lo hi; do
        is_done "$id" "$lo" "$hi" || echo "$id"
    done < "$CHUNKS"
}

parse_j() {
    J=$MAXJ
    if [ "${1:-}" = "-j" ]; then J=${2:-}; fi
    [[ "$J" =~ ^[1-9][0-9]*$ ]] || die "bad -j"
    [ "$J" -le $MAXJ ] || die "at most $MAXJ processes"
}

prepare() {
    [ -x "$BIN" ] || die "$BIN missing: build it with the command in README.md"
    [ -f "$CHUNKS" ] || die "$CHUNKS missing"
    mkdir -p "$OUT"
    touch "$PROG"
}

run_all() {
    prepare
    exec 8> driver.lock
    flock -n 8 || die "another driver is running (driver.lock)"
    rm -f STOP
    echo $$ > driver.pid
    local todo
    todo=$(pending)
    echo "$(date -u +%FT%TZ) driver $$: $(echo "$todo" | grep -c .) chunks pending, $J processes"
    [ -n "$todo" ] && echo "$todo" | xargs -P "$J" -n 1 "$DIR/run_r112.sh" __worker 8>&-
    rm -f driver.pid
    echo "$(date -u +%FT%TZ) driver $$ finished; $(pending | grep -c .) chunks still pending"
}

cmd=${1:-help}
shift || true
case "$cmd" in
    __worker) worker "$1" ;;
    run) parse_j "$@"; run_all ;;
    start)
        parse_j "$@"
        prepare
        if [ -f driver.pid ] && kill -0 "$(cat driver.pid)" 2>/dev/null; then die "already running (pid $(cat driver.pid))"; fi
        rm -f STOP
        setsid nohup "$DIR/run_r112.sh" run -j "$J" >> driver.log 2>&1 < /dev/null &
        sleep 1
        echo "started (pid $(cat driver.pid 2>/dev/null)); log: $DIR/driver.log" ;;
    only)
        prepare
        exec 8> driver.lock
        flock -n 8 || die "another driver is running (driver.lock)"
        rm -f STOP
        for id in "$@"; do ( exec 8>&-; worker "$id" ); done ;;
    stop)
        touch STOP
        echo "STOP written: running chunks will finish, no new ones start." ;;
    kill)
        touch STOP
        if [ -f driver.pid ]; then
            p=$(cat driver.pid)
            kill -TERM -- "-$p" 2>/dev/null || kill -TERM "$p" 2>/dev/null
            echo "sent TERM to process group $p"
        fi
        sleep 1
        pkill -TERM -f "^$BIN [0-9]" 2>/dev/null
        for f in "$OUT"/out_*.txt.part; do
            [ -e "$f" ] || continue
            id=${f##*/out_}; id=${id%.txt.part}
            rm -f "$f" "$OUT/err_$id.txt"
        done
        rm -f driver.pid
        echo "killed; unfinished chunks will be re-run on the next start" ;;
    status)
        prepare
        total=$(grep -c . "$CHUNKS")
        npend=$(pending | grep -c .)
        echo "chunks: $((total - npend)) / $total finished"
        if [ -f driver.pid ] && kill -0 "$(cat driver.pid)" 2>/dev/null; then
            echo "driver running (pid $(cat driver.pid)); in progress: $(ls "$OUT"/*.part 2>/dev/null | sed 's/.*out_//; s/\.txt\.part//' | tr '\n' ' ')"
        else echo "driver not running"; fi
        [ -e STOP ] && echo "STOP file present"
        # projected remaining CPU time: mean seconds per candidate n over finished chunks, by size class
        pending | awk -v P="$PROG" -v C="$CHUNKS" '
            BEGIN { while ((getline l < P) > 0) { split(l, a, " "); if (a[1] != "DONE") continue;
                       s = a[length(a) - 1]; sub("secs=", "", s); w = a[4] - a[3];
                       k = (a[3] < 100000000002) ? "small" : "large"; T[k] += s; W[k] += w }
                    while ((getline l < C) > 0) { split(l, a, " "); LO[a[1]] = a[2]; HI[a[1]] = a[3] } }
            { k = (LO[$1] < 100000000002) ? "small" : "large"; R[k] += HI[$1] - LO[$1] }
            END { tot = 0; ok = 1
                  for (k in R) { if (W[k] == 0) { ok = 0; continue } tot += R[k] * T[k] / W[k] }
                  if (!ok) print "projection: no finished chunk yet in some size class"
                  printf "projected remaining CPU time: %.1f h (wall about %.1f h with 4 processes)\n", tot / 3600, tot / 3600 / 4 }' ;;
    *) sed -n '2,16p' "$0" ;;
esac

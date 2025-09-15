SCRIPT_DIR=$(dirname "$0")
cd "$SCRIPT_DIR"

$COMPILER_DIR/clang -c -O1 small.c -fPIE -o small.o; gcc small.o -o a.out; ./a.out
RETURN1=$?

$COMPILER_DIR/clang -c -O0 small.c -fPIE -o small.o; gcc small.o -o a.out; ./a.out
RETURN2=$?

if [ "$RETURN1" != "$RETURN2" ]; then
  exit 1
fi


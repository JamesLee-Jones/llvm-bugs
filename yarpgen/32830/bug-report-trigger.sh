SCRIPT_DIR=$(dirname "$0")
cd $SCRIPT_DIR
OUTPUT1=$($COMPILER_DIR/clang -c -O0 main.c repr.c -fPIE; gcc main.o repr.o -o a.out; ./a.out)
RETURN1=$?
OUTPUT2=$($COMPILER_DIR/clang -c -O2 main.c repr.c -fPIE; gcc main.o repr.o -o a.out; ./a.out)
RETURN2=$?
if [ "$OUTPUT1" != "$OUTPUT2" ] || [ "$RETURN1" != "$RETURN2" ]; then
  exit 1
fi


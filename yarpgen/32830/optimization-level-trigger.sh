SCRIPT_DIR=$(dirname "$0")
cd $SCRIPT_DIR
OUTPUT1=$($CC -c $1 main.c repr.c -fPIE; gcc main.o repr.o -o a.out; ./a.out)
RETURN1=$?
OUTPUT2=$($CC -c $2 main.c repr.c -fPIE; gcc main.o repr.o -o a.out; ./a.out)
RETURN2=$?
if [ "$OUTPUT1" != "$OUTPUT2" ] || [ "$RETURN1" != "$RETURN2" ]; then
  exit 1
fi


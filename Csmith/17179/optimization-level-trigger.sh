SCRIPT_DIR=$(dirname "$0")
cd $SCRIPT_DIR
echo $1
echo $2
OUTPUT1=$($COMPILER_DIR/clang -c $1 small.c -fPIE -o small.o; gcc small.o -o a.out; ./a.out)
RETURN1=$?
OUTPUT2=$($COMPILER_DIR/clang -c $2 small.c -fPIE -o small.o; gcc small.o -o a.out; ./a.out)
RETURN2=$?
if [ "$OUTPUT1" != "$OUTPUT2" ] || [ "$RETURN1" != "$RETURN2" ]; then
  exit 1
fi


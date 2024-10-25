int printf(const char *, ...);
short a;
volatile unsigned b;
int main() {
  short *c = &a;
lbl:
  b--;
  (*c)--;
  if (a)
    goto lbl;
  printf("%d\n", b);
  return 0;
}

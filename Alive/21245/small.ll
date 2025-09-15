define i4 @test(i4 %X) {
  %s = shl nsw i4 %X, 3
  %r = sdiv i4 %s, 8
  ret i4 %r
}

define i4 @test(i4 %X, i4 %Y) {
  %Op1 = sub i4 0, %Y
  %r = srem i4 %X, %Op1
  ret i4 %r
}

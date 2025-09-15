define i2 @test(i2 %X) {
  %Op0 = sdiv i2 %X, 2
  %r = sdiv i2 %Op0, 3
  ret i2 %r
}


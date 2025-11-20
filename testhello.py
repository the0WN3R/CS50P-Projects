from hello import hello

def testargument():
    assert hello("David") == "Hello, David"
    assert hello("World") == "Hello, World"
    assert hello() == "Hello, World"








# *args იღებს ბევრ პოზიციურ არგუმენტს და ინახავს tuple-ში.

def numbers(*args):
    print(args)

numbers(1, 2, 3)


# **kwargs იღებს ბევრ სახელოვან არგუმენტს
# და ინახავს dictionary-ში.

def person(**kwargs):
    print(kwargs)

person(name="Alex", age=15)
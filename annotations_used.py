from typing import TypedDict
class Movie(TypedDict):
    name: str
    year : int

movie  = Movie(name="Avengers", year=2019)

#--------------------------------------------------------------------------------------
from typing import Union
def square(x : Union[int, float]) -> float:
    return x*x
x = 5 #this is fine bcuz this is an integer
x = 1.234 #this is fine bcuz this is a float
x = "this is a string" #this is not good cuz this is string

#Union lets you say that a value can be more than one type
#type safety as it can provide hint to catch incorrect usage
#---------------------------------------------------------------------------------------

from typing import Optional
def nice_msg(name: Optional[str]) -> None:
    if name is None:
        print("Hey random person!")
    else:
        print(f"Hi there, {name}!")

#in this case name can be either string or none
#it cant be anything else

#--------------------------------------------------------------------------------------

from typing import Any
def print_val(x: Any):
    print(x)

print_val("I pretend to be Patrick Bateman in the shower sometimes")

#---------------------------------------------------------------------------------------

square = lambda x: x*x
square(10)

nums = [1,2,3,4]
squares = list(map(lambda x: x*x, nums))

#shortcut to writing small function one liners

#---------------------------------------------------------------------------------------


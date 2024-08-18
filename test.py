



class MyClass:
    CONSTANT = 1
    
    
def factory(name, units):
    return type(f'{name}', (MyClass,), {
        'name': name,
        'CONSTANT': units,
        })


MySubClass = factory('Pressure', ['bar', 'mbar'])

print(MyClass.CONSTANT)
print(MySubClass.CONSTANT)


# SelectAllTextInput = type(
#     'SelectAllTextInput',          # Name of the new class
#     (TextInput,),                  # Base classes (TextInput in this case)
#     {'on_touch_down': on_touch_down}  # Methods/attributes for the new class
# )

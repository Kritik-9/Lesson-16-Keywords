def wellwishes(name, time):
    if time<12:
        message=f"Nice to meet you, {name}. Good Morning."
    else:
        message=f"Nice to meet you, {name}. Good Day."
    return message

output=wellwishes("Kritik", 13)
print(output)
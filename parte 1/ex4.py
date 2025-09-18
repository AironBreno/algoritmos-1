val_depo=float(input("coloque o seu deposiito:"))
saque1=float(input(f"coloque o valor do saque,: "))
saque2=float(input(f"coloqueo valor do saque:"))

taxa1=saque1 * 0.0038
taxa2=saque2 * 0.0038

val_total=val_depo - saque1 - saque2 - taxa1 - taxa2 

print(val_total)
#Student name:Jordan Cabrera
#Course number:cmp131
#Week number:09
#Lab number:1
#Assignment title:celsius
def celsiusTempature(fahrenheit):
    celsius=5/9*(fahrenheit-32)
    return celsius
def main():
    print("Fahrenhit to Celsius Converter")
    for fahrenhit in range (0,21):
        tempature=celsiusTempature(fahrenhit)
        print(f"{fahrenhit}\t\t{tempature:.2f}")
main()
principlevalue = int(input('enter the principle value:'))
ratevalue = int(input('enter the rate value:'))
timevalue = int(input('enter the rate value:'))

compound_intrest = principlevalue * (1 + ratevalue / 100 ) ** timevalue - principlevalue

print("compound_intrest = ",compound_intrest)
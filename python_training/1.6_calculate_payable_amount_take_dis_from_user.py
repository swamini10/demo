# calculate payable amount after give discount on cloth
#take the value from user 

dis = float(input ("enter dis :"));
mrp = float(input ("enter mrp :"));
discount =mrp*dis/100;
payable_amount=mrp-discount;
print("your payable amount:",payable_amount);


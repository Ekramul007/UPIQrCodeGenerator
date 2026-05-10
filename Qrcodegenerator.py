import qrcode
upi_id = input("Enter the UPI ID: ")

#upi://pay?pa=UPI_ID&pn=NAME&am=Amount&cu=CURRENCY&tn=MESSAGE
#pa qrUPIid
#pn sender
#am amount
#cu currency
#tn transaction
#mc merchant code

phonepe_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
paytm_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
amazon_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'


phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
amazon_qr = qrcode.make(amazon_url)

phonepe_qr.save('PhonePayQR.png')


import smtplib
sender  = "meghanadarsi16@gmail.com"
receiver  = "meghanadarsi16@gmail.com"
password = "gzbn jhxx vimr nuak"
msg = """Hi dear
Hope you are doing well.i am very excited to share this news with you.
I have just learnt to how to send an Email using python built-in modules and fu
and i am very intersted to learn new things ahead.

Thanks & Regard,
Meghana darsi"""
server = smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(sender, password)
server.sendmail(sender,receiver,msg)
server.quit()
print("Mail sent successfully!")
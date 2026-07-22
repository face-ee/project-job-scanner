import pyrogram
from datetime import date, timedelta
from pyrogram import Client
from pyrogram import filters
from pyrogram import idle

def max_searching_date():
    today=date.today()
    cut= timedelta(days=15)
    cutoff= today-cut
    return cutoff
    
max_searching_date()

key_words=["human resources","administration","hr","administration and finance","finance"]
my_id=6896518499
api_id= 26342968
api_hash= "3dd2e164bd1f22e685e9904a2d33f1b3" 
app= Client("my_session", api_id=26342968, api_hash= "3dd2e164bd1f22e685e9904a2d33f1b3")
id_list=[]
def scan_old_messages():
    found=False
    me=app.get_me()
    dialog= app.get_dialogs(limit=100)
    for line in dialog:
       if line.chat.title =="Ethio Jobs Vacancy™" or line.chat.title =="Vacancy For all" or line.chat.title =="Ethiopia Vacancy" or line.chat.title =="Embassy & NGO jobs®️🇪🇹" :
           chat_id= line.chat.id
           id_list.append(chat_id)
           chat_history= app.get_chat_history(chat_id,limit=200) 
           for chat in chat_history:
               date=chat.date
               text=chat.text
               if date.date()>= max_searching_date():
                  if text!= None and isinstance(text, str):
                     text=text.lower()
                     for choice in key_words:
                         if choice in text:
                            message_id=chat.id
                            app.forward_messages(my_id,chat_id,message_id)
                            found=True
                            break
                     if found == False:
                         print("no key word found!")


@app.on_message(filters.chat(id_list))
def check_message(_, message):
    chat_id=message.chat.id
    date=message.date
    text=message.text
    if date>= max_searching_date():
        if text!= None and isinstance(text, str):
            text=text.lower()
            for choice in key_words:
                if choice in text:
                    message_id=message.id
                    app.forward_messages(my_id,chat_id,message_id)
                    found=True
                    break
            if not found:
                print("no key word found!")

if __name__=="__main__":
    app.start()
    scan_old_messages()
    idle() 
                 


   

    

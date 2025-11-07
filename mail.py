import smtplib
from dotenv import load_dotenv
import os

load_dotenv()

login=os.getenv('LOGIN')
password=os.getenv('TOKEN')

my_name='Александр Бабынин'
friend_name='Ольга Бабынина'
web_site='https://dvmn.org/profession-ref-program/babynin.home/PRPRq/'
sender_mail='babynin.home@yandex.ru'
recipient_mail='babynin.home@gmail.com'

mail_draft='Привет, {fn}! {mn} приглашает тебя на сайт {ws}! \n\n\
{ws} — это новая версия онлайн-курса по программированию. \n\
Изучаем Python и не только. Решаем задачи. Получаем ревью от преподавателя. \n\n\
Как будет проходить ваше обучение на {ws}? \n\n\
→ Попрактикуешься на реальных кейсах. \n\
Задачи от тимлидов со стажем от 10 лет в программировании. \n\
→ Будешь учиться без стресса и бессонных ночей. \n\
Задачи не «сгорят» и не уйдут к другому. Занимайся в удобное время и ровно столько, сколько можешь. \n\
→ Подготовишь крепкое резюме. \n\
Все проекты — они же решение наших задачек — можно разместить на твоём GitHub. Работодатели такое оценят. \n\n\
Регистрируйся → {ws} \n\
На курсы, которые еще не вышли, можно подписаться и получить уведомление о релизе сразу на имейл.'.format(fn=friend_name,mn=my_name,ws=web_site)

letter='From: {sm}\n\
To: {rm}\n\
Subject: Приглашение!\n\
Content-Type: text/plain; charset="UTF-8";\n\n\
{md}'.format(md=mail_draft,sm=sender_mail,rm=recipient_mail)

letter = letter.encode("UTF-8")

server = smtplib.SMTP_SSL('smtp.yandex.ru', 465)
server.login(login, password)
server.sendmail(sender_mail, recipient_mail, letter)
server.quit()

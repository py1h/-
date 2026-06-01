correct_password='601056'
max_attempts=3
for attempt in range(1,max_attempts+1):
    password=input(f'请输入密码({attempt}/3):')
    if password==correct_password:
        print('密码正确，解锁成功！')
        break
    else:
        remaining=max_attempts-attempt
    if remaining>0:
        print(f'密码错误，剩余{remaining}次机会')
    else:
        print('次数耗尽，已锁定！')
    
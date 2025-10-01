import secrets
import math
import colorama
import string
import argparse
import sys

banner=r'''
$$$$$$$$\            $$\                                             $$\   $$\ 
$$  _____|           $$ |                                            $$ |  $$ |
$$ |      $$$$$$$\ $$$$$$\    $$$$$$\   $$$$$$\   $$$$$$\  $$\   $$\ \$$\ $$  |
$$$$$\    $$  __$$\\_$$  _|  $$  __$$\ $$  __$$\ $$  __$$\ $$ |  $$ | \$$$$  / 
$$  __|   $$ |  $$ | $$ |    $$ |  \__|$$ /  $$ |$$ /  $$ |$$ |  $$ | $$  $$<  
$$ |      $$ |  $$ | $$ |$$\ $$ |      $$ |  $$ |$$ |  $$ |$$ |  $$ |$$  /\$$\ 
$$$$$$$$\ $$ |  $$ | \$$$$  |$$ |      \$$$$$$  |$$$$$$$  |\$$$$$$$ |$$ /  $$ |
\________|\__|  \__|  \____/ \__|       \______/ $$  ____/  \____$$ |\__|  \__|
                                                 $$ |      $$\   $$ |          
                                                 $$ |      \$$$$$$  |          
                                                 \__|       \______/           
'''
print(banner)
parser=argparse.ArgumentParser(prog='EntropyX',formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument('-p','--password',type=str,help='Password to check entropy for')
parser.add_argument('--exit',action='store_true',dest='exit_now',help='Exit the program immediately')
args=parser.parse_args()
print('Welcome to EntropyX - A tool to check the strength of your password!\n')
password=args.password
if args.exit_now:
    print('Exiting now...')
    sys.exit(0)
if not password:
    print('No password provided. Please enter a password to check its strength:')
    sys.exit(0)

# implementing shannon entropy
def shannon_entropy(password):
    if not password:
        return 0
    length=len(password)
    freq={}
    for char in password:
        if char in freq:
            freq[char]+=1
        else:
            freq[char]=1
    for char in freq:
        freq[char]/=length
        p=freq[char]
    entropy=-sum(p*math.log2(p) for p in freq.values())
    total_entropy=entropy*length
    return total_entropy

def calculate_strength(total_entropy):
    if total_entropy<28:
        return f'{password} is very weak',colorama.Fore.RED
    elif 28<=total_entropy<36:
        return f'{password} is weak',colorama.Fore.YELLOW
    elif 36<=total_entropy<60:
        return f'{password} is reasonable',colorama.Fore.BLUE
    elif 60<=total_entropy<128:
        return f'{password} is strong',colorama.Fore.GREEN
    else:
        return f'{password} is very strong',colorama.Fore.MAGENTA
    
def ascii_chart(total_entropy,max_entropy=128):
    filled=int (total_entropy/max_entropy*20)
    bar = "█" * filled + "-" * (20 - filled)
    return f'[{bar}] {total_entropy:.2f} bits'


total_entropy=shannon_entropy(password)
strength,color=calculate_strength(total_entropy)
chart=ascii_chart(total_entropy)

print(color+strength+colorama.Style.RESET_ALL)
print(chart)
 


    
    
    
    
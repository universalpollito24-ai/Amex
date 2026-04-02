import random
from config import OWNER_LINK
from card_generator import generate_extras

def format_amex_message(card_number, bin_info):
    if not card_number or len(card_number.strip()) != 15:
        return None
    
    cc = card_number.strip()
    exp_month = str(random.randint(1, 12)).zfill(2)
    exp_year = str(random.randint(26, 32))
    cvv = ''.join([str(random.randint(0, 9)) for _ in range(4)])

    main_card = f"{cc}|{exp_month}|{exp_year}|{cvv}"
    extra_cards = generate_extras(cc)[:4]
    
    message = f"""
<a href="{OWNER_LINK}">[</a><a href="{OWNER_LINK}">⌥</a><a href="{OWNER_LINK}">]</a> 𝐘𝐮𝐬𝐞𝐩𝐞 | 𝐀𝐦𝐞𝐱 𝐒𝐜𝐫𝐚𝐩𝐩𝐞𝐫
- - - - - - - - - - - - - - - - - - - - - - - -
<a href="{OWNER_LINK}">[</a><a href="{OWNER_LINK}">⌬</a><a href="{OWNER_LINK}">]</a> 𝐂𝐂: <code>{main_card}</code>
- - - - - - - - - - - - - - - - - - - - - - - -
<a href="{OWNER_LINK}">[</a><a href="{OWNER_LINK}">⌬</a><a href="{OWNER_LINK}">]</a> 𝐄𝐱𝐭𝐫𝐚𝐩𝐨𝐥𝐚𝐭𝐞𝐝 𝐄𝐱𝐭𝐫𝐚𝐬:
"""
    
    for extra in extra_cards:
        message += f'<a href="{OWNER_LINK}">[</a><a href="{OWNER_LINK}">⌬</a><a href="{OWNER_LINK}">]</a> • <code>{extra}</code>\n'
    
    message += f"""- - - - - - - - - - - - - - - - - - - - - - - -
<a href="{OWNER_LINK}">[</a><a href="{OWNER_LINK}">⌬</a><a href="{OWNER_LINK}">]</a> 𝐈𝐧𝐟𝐨: <code>{bin_info['scheme']}</code>
<a href="{OWNER_LINK}">[</a><a href="{OWNER_LINK}">⌬</a><a href="{OWNER_LINK}">]</a> 𝐁𝐚𝐧𝐤: <code>{bin_info['bank']}</code>
<a href="{OWNER_LINK}">[</a><a href="{OWNER_LINK}">⌬</a><a href="{OWNER_LINK}">]</a> 𝐂𝐨𝐮𝐧𝐭𝐫𝐲: <code>{bin_info['country']}</code>
- - - - - - - - - - - - - - - - - - - - - - - -
<a href="{OWNER_LINK}">[</a><a href="{OWNER_LINK}">⌤</a><a href="{OWNER_LINK}">]</a> 𝐎𝐰𝐧𝐞𝐫: <b>@PollixUnivers</b>
"""
    
    return message
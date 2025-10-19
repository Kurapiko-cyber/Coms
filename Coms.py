import random
import threading
import time
import uuid
import os
import requests
import random
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor
import sys


c = '\033[1;34m'
RED = '\033[1;31m'
ORANGE = '\033[1;35m'
BLACK ="\033[1;30m"
EXTRA ='\x1b[38;5;208m'
CYAN ='\033[1;96m'
red = '\x1b[1;31m'
yellow = '\x1b[1;33m'
ye = '\x1b[1;33m'
GREEN = '\x1b[38;5;46m'
blue = '\x1b[1;34m'
cyan = '\x1b[1;36m'
white = '\x1b[1;37m'
black = '\x1b[1;30m'
wh = '\033[1;97m'
r = '\033[0m'

def linex():
    print(f'{c}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{wh}')

def clear():
    os.system('clear')

folder_name = "/sdcard/BOOSTING"
file_names = ["toka.txt", "tokaid.txt", "cok.txt", "cokid.txt", "tokp.txt", "tokpid.txt"]

if not os.path.exists(folder_name):
    try:
        os.makedirs(folder_name)
        print(f"Folder '{folder_name}' created.")
    except Exception as e:
        print(f"Failed to create folder '{folder_name}': {e}")
else:
    print(f"Folder '{folder_name}' already exists.")

for file_name in file_names:
    file_path = os.path.join(folder_name, file_name)
    if not os.path.exists(file_path):
        try:
            with open(file_path, 'w') as file:
                pass
            print(f"File '{file_path}' created.")
        except Exception as e:
            print(f"Failed to create file '{file_path}': {e}")
    else:
        print(f"File '{file_path}' already exists.")

def count_lines(file_path):
    try:
        with open(file_path, 'r') as file:
            return sum(1 for line in file)
    except FileNotFoundError:
        return 0

def overview():
    total_accounts = count_lines("/sdcard/BOOSTING/toka.txt")
    total_pages = count_lines("/sdcard/BOOSTING/tokp.txt")
    print(f'{c}┏━━━━━━━━━━━━━━━━━━━━━━━≻ 𝙾𝚅𝙴𝚁 𝚅𝙸𝙴𝚆 ≺━━━━━━━━━━━━━━━━━━━━━━━━━━┓')
    print(f"{c}          {cyan}TOTAL ACCOUNTS{yellow}: {GREEN}{total_accounts}{r}  ┃  {cyan}TOTAL PAGES{yellow}: {GREEN}{total_pages}             {c} {r}")
    print(f'{c}┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛{wh}')

MAX_THREADS = 15
REQUEST_TIMEOUT = 25
RETRY_ATTEMPTS = 2
BOOSTING_DIR = '/sdcard/BOOSTING'

class ShadowConfig:
    def __init__(self):
        self.access_tokens = [
            '350685531728|62f8ce9f74b12f84c123cc23437a4a32',
            '6628568379|30c13a7bd2f7e0a6a1157bc9d7d6b5a3',
            '124024574287414|6e8b2b7b4c7a3a1b2c3d4e5f6a7b8c9d'
        ]
        self.user_agents = self._load_user_agents()
        self.endpoints = [
            "https://graph.facebook.com/auth/login",
            "https://b-api.facebook.com/method/auth.login", 
            "https://graph.facebook.com/v17.0/auth/login",
            "https://graph.facebook.com/v12.0/auth/login"
        ]
    
    def _load_user_agents(self):
        try:
            with open("ua.txt", "r") as f:
                agents = [line.strip() for line in f if line.strip()]
                return agents if agents else self._get_fallback_agents()
        except:
            return self._get_fallback_agents()
    
    def _get_fallback_agents(self):
        return [
            'Mozilla/5.0 (Linux; Android 13; SM-S918B) AppleWebKit/537.36',
            'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        ]

class ShadowAuthCore:
    def __init__(self):
        self.config = ShadowConfig()
        self.session = requests.Session()
        self.thread_pool = ThreadPoolExecutor(max_workers=MAX_THREADS)
        self._ensure_directories()
    
    def _ensure_directories(self):
        """Create necessary directories"""
        os.makedirs(BOOSTING_DIR, exist_ok=True)
    
    def generate_device_fingerprint(self):
        """Create advanced device fingerprint"""
        return {
            'device_id': str(uuid.uuid4()),
            'family_device_id': str(uuid.uuid4()),
            'advertiser_id': str(uuid.uuid4()),
            'jazoest': ''.join(str(random.randint(0, 9)) for _ in range(20)),
            'session_id': str(uuid.uuid4()),
            'request_id': f'AQ{random.randint(10**15, 10**16-1)}'
        }
    
    def build_headers(self, endpoint):
        host = endpoint.split('/')[2]
        return {
            'User-Agent': random.choice(self.config.user_agents),
            'Content-Type': 'application/x-www-form-urlencoded',
            'Host': host,
            'X-FB-Net-HNI': str(random.randint(20000, 50000)),
            'X-FB-SIM-HNI': str(random.randint(20000, 50000)),
            'X-FB-Connection-Type': random.choice(['WIFI', 'MOBILE.LTE', 'MOBILE.3G']),
            'X-Tigon-Is-Retry': 'False',
            'x-fb-session-id': f'nid={str(uuid.uuid4())[:12]};pid=Main;tid={random.randint(100, 999)}',
            'X-FB-Connection-Bandwidth': str(random.randint(15000000, 45000000)),
            'X-FB-Request-Analytics-Tags': 'graphservice',
            'X-FB-HTTP-Engine': 'Liger',
            'X-FB-Client-IP': 'True',
            'X-FB-Server-Cluster': 'True',
            'x-fb-connection-token': str(uuid.uuid4()),
            'Accept-Encoding': 'gzip, deflate',
            'X-FB-Request-Id': f'AQ{random.randint(10**15, 10**16-1)}',
            'X-FB-Trace-ID': str(uuid.uuid4()),
            'X-FB-Connection-Quality': random.choice(['EXCELLENT', 'GOOD', 'FAIR'])
        }
    
    def build_auth_payload(self, user, passw, fingerprint, method='standard'):
        base_payload = {
            'email': user,
            'password': passw,
            'format': 'json',
            'device_id': fingerprint['device_id'],
            'family_device_id': fingerprint['family_device_id'],
            'generate_session_cookies': '1',
            'generate_machine_id': '1',
            'credentials_type': 'device_based_login_password',
            'error_detail_type': 'button_with_disabled',
            'source': 'device_based_login',
            'locale': 'en_US',
            'client_country_code': 'US',
            'method': 'auth.login',
            'fb_api_req_friendly_name': 'authenticate',
            'fb_api_caller_class': 'com.facebook.account.login.protocol.Fb4aAuthHandler',
            'fb_api_platform': 'ANDROID',
            'fb_api_env': 'prod',
            'attempts': '1',
            'jazoest': fingerprint['jazoest'],
            'fb_api_session_id': fingerprint['session_id'],
            'fb_api_client_req_id': fingerprint['request_id'],
            'fb_api_device_id': fingerprint['device_id'],
            'fb_api_family_device_id': fingerprint['family_device_id'],
        }
        
        if method == 'standard':
            base_payload.update({
                'access_token': random.choice(self.config.access_tokens),
                'api_key': '62f8ce9f74b12f84c123cc23437a4a32',
                'fb_api_app_id': '256861974474',
            })
        elif method == 'alternative':
            base_payload.update({
                'api_key': '882a8490361da98702bf97a021ddc14d',
                'return_ssl_resources': '0',
                'v': '1.0',
                'sig': '3e7f642e3b7e72a7a7a9b2d3c3d3e3f',
            })
        
        return base_payload

    def execute_auth_attempt(self, user, passw, user_choice, attempt=1):
        """Execute authentication with advanced retry logic"""
        fingerprint = self.generate_device_fingerprint()
        
        for endpoint in self.config.endpoints:
            for method in ['standard', 'alternative']:
                try:
                    headers = self.build_headers(endpoint)
                    payload = self.build_auth_payload(user, passw, fingerprint, method)
                    
                    response = self.session.post(
                        endpoint,
                        headers=headers,
                        data=payload,
                        timeout=REQUEST_TIMEOUT,
                        allow_redirects=False
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        if "session_key" in result:
                            self.handle_success(user, result, user_choice)
                            return True
                        elif "error" in result:
                            error_msg = result["error"].get("message", "").lower()
                            if "checkpoint" in error_msg and attempt <= RETRY_ATTEMPTS:
                                return self.execute_auth_attempt(user, passw, user_choice, attempt + 1)
                    
                except requests.exceptions.Timeout:
                    continue
                except Exception as e:
                    continue
        
        self.handle_failure(user, "All authentication attempts failed")
        return False

    def handle_success(self, user, auth_data, user_choice):
        print(f"{GREEN}「SUCCESS」--> {user} extracted with precision")
        linex()
        
        cookies = ';'.join(f"{c['name']}={c['value']}" for c in auth_data.get('session_cookies', []))
        c_user = next((c['value'] for c in auth_data.get('session_cookies', []) if c['name'] == 'c_user'), 'N/A')
        access_token = auth_data.get('access_token', 'N/A')
        
        is_page = user_choice.lower() in ['n', 'no']
        
        file_map = {
            'token_file': 'tokp.txt' if is_page else 'toka.txt',
            'id_file': 'tokpid.txt' if is_page else 'tokaid.txt',
            'cookie_file': 'cok.txt',
            'cookie_id_file': 'cokid.txt'
        }
        
        for key, filename in file_map.items():
            filepath = os.path.join(BOOSTING_DIR, filename)
            with open(filepath, 'a') as f:
                if 'token' in key:
                    f.write(f"{access_token}\n")
                elif 'id' in key and 'cookie' not in key:
                    f.write(f"{c_user}\n")
                elif 'cookie' in key and 'id' not in key:
                    f.write(f"{cookies}\n")
                else:
                    f.write(f"{c_user}\n")

    def handle_failure(self, user, reason):
        print(f"{RED}「FAILURE」--> {user} | Reason: {reason}")
        linex()
        

class ShadowInterface:
    def display_banner(self):
        linex()

    def __init__(self):
        self.auth_core = ShadowAuthCore()
    
    def get_user_choice(self):
        while True:
            choice = input(f"{ye}Account Type [y=Account/n=Page/d=Default]: {r}").strip().lower()
            if choice in ['', 'y', 'yes', 'n', 'no', 'd', 'default']:
                return choice
            print(f"{RED}Invalid input. Please try again.{r}")
    
    def manual_input(self):
        self.display_banner()
        user_choice = self.get_user_choice()
        linex()
        
        user = input(f"USER ID/EMAIL: ").strip()
        linex()
        passw = input(f"PASSWORD: ").strip()
        linex()
        
        if user and passw:
            self.auth_core.thread_pool.submit(
                self.auth_core.execute_auth_attempt, user, passw, user_choice
            )
        else:
            print(f"{RED}「ERROR」--> Credentials cannot be empty")
    
    def auto_file_processing(self):
        self.clear_screen()
        directory = '/sdcard'
        if not os.path.exists(directory):
            directory = os.path.expanduser('~')
        
        txt_files = [f for f in os.listdir(directory) if f.endswith('.txt') and os.path.isfile(os.path.join(directory, f))]
        
        if not txt_files:
            print(f'{RED}「!」No valid .txt files found in {directory}')
            return
        
        linex()
        for i, filename in enumerate(txt_files, 1):
            file_size = os.path.getsize(os.path.join(directory, filename))
            print(f"「{r}{i}」{filename} ({file_size} bytes)")
        
        try:
            linex()
            choice = int(input(f'「{r}Select File」{r}» '))
            if 1 <= choice <= len(txt_files):
                selected_file = os.path.join(directory, txt_files[choice - 1])
                self.process_credentials_file(selected_file)
            else:
                print(f'{RED}「!」Selection out of range')
        except ValueError:
            print(f'{RED}「!」Invalid numeric input')
    
    def process_credentials_file(self, filepath):
        user_choice = self.get_user_choice()
        linex()
        
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line or line.startswith('#'):
                        continue
                    
                    if '|' in line:
                        user, passw = line.split('|', 1)
                    elif ':' in line:
                        user, passw = line.split(':', 1)
                    else:
                        print(f"{RED}「Format Error」Line {line_num}: Invalid delimiter")
                        continue
                    
                    user, passw = user.strip(), passw.strip()
                    if user and passw:
                        time.sleep(1.5)
                        self.auth_core.thread_pool.submit(
                            self.auth_core.execute_auth_attempt, user, passw, user_choice
                        )
                    else:
                        print(f"{RED}「Skip」Line {line_num}: Empty credentials")
                        
        except Exception as e:
            print(f'{RED}「File Error」--> {str(e)}')
    
    def manual_file_input(self):
        filepath = input('「?」Enter file path: ').strip()
        
        if os.path.isfile(filepath):
            self.process_credentials_file(filepath)
        else:
            print(f'{RED}「!」File not found or inaccessible')

def Menu():
        interface = ShadowInterface()
        linex()
        print("「1」MANUAL INPUT (PRECISION)")
        print("「2」MANUAL FILE (TARGETED)")
        print("「3」AUTOMATIC SCAN (BULK)")
        print("「0」SHUTDOWN")
        linex()
        
        choice = input(' CHOICE : ').strip()
        
        if choice == '1':
            interface.manual_input()
        elif choice == '2':
            interface.manual_file_input()
        elif choice == '3':
            interface.auto_file_processing()
        elif choice in ['0', '00']:
            print(f"{GREEN}「SHUTINGDOWN」")
        else:
            print(f'{RED}「!」Invalid command. Reinitializing...')
            time.sleep(1)

def auto_commentsv2():
    user_ids = get_ids_tokens('/sdcard/BOOSTING/tokaid.txt')
    access_tokens = get_ids_tokens('/sdcard/BOOSTING/toka.txt')
    user_name = get_user_name()

    if not user_ids or not access_tokens:
        print(f"{RED}「ERROR」--> No accounts loaded. Check token files.")
        linex()
        return

    post_link = input('ENTER THE FACEBOOK POST LINK: ').strip()
    if not post_link:
        print(f"{RED}「ERROR」--> Post link cannot be empty.")
        return
        
    post_id = linktradio(post_link)
    if not post_id:
        print(f"{RED}「ERROR」--> Invalid Facebook post link.")
        return

    try:
        num_comment_texts = int(input('ENTER THE NUMBER OF DIFFERENT COMMENT TEXTS (No Limit): '))
        num_comment_texts = max(1, min(100000000000000, num_comment_texts))
    except ValueError:
        print(f"{RED}「ERROR」--> Invalid number. Using default: 1")
        num_comment_texts = 1

    comment_texts = []
    for i in range(num_comment_texts):
        comment_text = input(f'ENTER COMMENT TEXT {i+1}: ').strip()
        if not comment_text:
            current_time = datetime.now().strftime("%I:%M %p")
            current_date = datetime.now().strftime("%Y-%m-%d")
            comment_text = f'🕒 TIME: {current_time} | 📅 DATE: {current_date}\n⚡ AUTO COMMENT BY {user_name}'
        comment_texts.append(comment_text)

    try:
        num_comments = int(input('ENTER THE NUMBER OF COMMENTS TO MAKE: '))
        num_comments = max(1, num_comments)
    except ValueError:
        print(f"{RED}「ERROR」--> Invalid number. Using default: 1")
        num_comments = 1

    def has_commented(post_id, access_token, user_id):
        url = f'https://graph.facebook.com/v19.0/{post_id}/comments'
        params = {
            'access_token': access_token,
            'filter': 'stream',
            'limit': 100
        }
        try:
            response = requests.get(url, params=params, timeout=15)
            if response.status_code == 200:
                comments = response.json().get('data', [])
                return any(comment.get('from', {}).get('id') == user_id for comment in comments)
        except Exception as e:
            pass
        return False

    def post_comment(user_id, access_token, comment_index):
        if has_commented(post_id, access_token, user_id):
            return False, "Already commented"

        comment_text = random.choice(comment_texts)
        url = f'https://graph.facebook.com/v19.0/{post_id}/comments'
        
        params = {
            'access_token': access_token,
            'message': comment_text,
            'format': 'json'
        }
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36',
            'Referer': f'https://facebook.com/{post_id}',
            'Origin': 'https://facebook.com'
        }

        try:
            response = requests.post(url, params=params, headers=headers, timeout=20)
            
            if response.status_code == 200:
                response_data = response.json()
                if 'id' in response_data:
                    return True, f"Comment #{comment_index} posted successfully"
                else:
                    return False, "API returned no comment ID"
            else:
                error_msg = response.json().get('error', {}).get('message', 'Unknown error')
                return False, f"API Error: {error_msg}"
                
        except requests.exceptions.Timeout:
            return False, "Request timeout"
        except requests.exceptions.RequestException as e:
            return False, f"Network error: {str(e)}"
        except Exception as e:
            return False, f"Unexpected error: {str(e)}"

    print(f"\n{yellow}「COMMENT ACTIVATED」")
    print(f"🎯 TARGET: {post_link}")
    print(f"📝 ACCOUNTS LOADED: {len(user_ids)}")
    print(f"💬 COMMENTS TO POST: {num_comments}")
    print(f"🔄 COMMENT TEXTS: {len(comment_texts)}")
    linex()

    successful_comments = 0
    failed_comments = 0
    current_comment_index = 1
    
    def execute_comment_batch():
        nonlocal successful_comments, failed_comments, current_comment_index
        
        with ThreadPoolExecutor(max_workers=min(10, len(user_ids))) as executor:
            future_to_index = {}
            
            for i in range(num_comments):
                if current_comment_index > num_comments:
                    break
                    
                random_user_index = random.randint(0, len(user_ids) - 1)
                user_id = user_ids[random_user_index]
                access_token = access_tokens[random_user_index]
                
                future = executor.submit(post_comment, user_id, access_token, current_comment_index)
                future_to_index[future] = current_comment_index
                current_comment_index += 1
            
            for future in as_completed(future_to_index):
                comment_num = future_to_index[future]
                success, message = future.result()
                
                if success:
                    successful_comments += 1
                    print(f"{GREEN}✅ SUCCESS #{successful_comments}: Comment {comment_num} posted via account {comment_num % len(user_ids) + 1}")
                    print(f"   📊 Progress: {successful_comments}/{num_comments} comments")
                    print(f"   🎯 Target: {post_id}")
                    linex()
                else:
                    failed_comments += 1
                    print(f"{RED}❌ FAILED: Comment {comment_num} | Reason: {message}")
                    linex()
                
                if successful_comments >= num_comments:
                    print(f"{GREEN}🎉 MISSION ACCOMPLISHED: {successful_comments}/{num_comments} comments posted successfully!")
                    return True
        
        return False

    start_time = time.time()
    
    try:
        mission_complete = execute_comment_batch()
        
        if not mission_complete:
            retry_attempts = 0
            max_retries = 2
            
            while successful_comments < num_comments and retry_attempts < max_retries:
                retry_attempts += 1
                print(f"{yellow}🔄 RETRY ATTEMPT {retry_attempts} for remaining {num_comments - successful_comments} comments...")
                linex()
                
                execute_comment_batch()
        
    except KeyboardInterrupt:
        print(f"{yellow}⚠️ COMMENT MISSION INTERRUPTED BY USER")
    except Exception as e:
        print(f"{RED}💥 CRITICAL ERROR: {str(e)}")
    finally:
        end_time = time.time()
        execution_time = end_time - start_time
        
        linex()
        print(f"{CYAN} COMMENT MISSION REPORT")
        print(f"⏱️  EXECUTION TIME: {execution_time:.2f} seconds")
        print(f"✅ SUCCESSFUL COMMENTS: {successful_comments}")
        print(f"❌ FAILED COMMENTS: {failed_comments}")
        print(f"🎯 SUCCESS RATE: {(successful_comments/num_comments)*100:.1f}%")
        print(f"🔗 TARGET POST: {post_link[:50]}...")
        
        if successful_comments > 0:
            print(f"{GREEN}🎉 MISSION: {successful_comments} COMMENTS DEPLOYED SUCCESSFULLY!")
        else:
            print(f"{RED}💥 MISSION: NO COMMENTS WERE POSTED")
        linex()


def get_ids_tokens(file_path):
    try:
        with open(file_path, 'r') as f:
            lines = [line.strip() for line in f if line.strip()]
            return lines
    except FileNotFoundError:
        print(f"{RED}「ERROR」--> File not found: {file_path}")
        return []
    except Exception as e:
        print(f"{RED}「ERROR」--> Could not read {file_path}: {str(e)}")
        return []

def get_user_name():
    try:
        return os.getlogin() or "Owner-User"
    except:
        return "User"

def linktradio(link):
    try:
        if '/posts/' in link:
            return link.split('/posts/')[-1].split('?')[0]
        elif '/story.php?' in link:
            return link.split('story_fbid=')[1].split('&')[0]
        else:
            return link.split('/')[-1].split('?')[0]
    except:
        return None



def main():
    clear()
    overview()
    linex()
    print(' 「01」 AUTO EXTRACTION\n 「02」 AUTO COMMENT')
    linex()
    choices = input(' Choice : ')
    if choices == '1' or choices == '01':
      Menu()
    elif choices == '2' or choices == '02':
      auto_commentsv2()

if __name__ == "__main__":
    main()
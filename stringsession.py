import asyncio
import os
from telethon import TelegramClient
from telethon.sessions import StringSession
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_env_var(var_name, prompt_message):
    """Get environment variable or prompt user for input"""
    value = os.getenv(var_name)
    if not value:
        value = input(prompt_message)
    return value

async def generate_session():
    print(".telegram String Session Generator")
    print("=" * 40)
    
    # Get credentials
    try:
        API_ID = get_env_var("API_ID", "Enter your API ID: ")
        API_HASH = get_env_var("API_HASH", "Enter your API Hash: ")
        
        # Validate API ID
        try:
            API_ID = int(API_ID)
        except ValueError:
            print("❌ Invalid API ID. Please enter a valid number.")
            return
        
        # Create client
        client = TelegramClient(StringSession(), API_ID, API_HASH)
        
        print("\n📱 Connecting to Telegram...")
        await client.connect()
        
        if not await client.is_user_authorized():
            print("🔄 You need to sign in to your Telegram account")
            phone = input("Enter your phone number (with country code): ")
            
            try:
                # Send code request
                await client.send_code_request(phone)
                code = input("Enter the code you received: ")
                
                # Sign in
                await client.sign_in(phone, code)
                print("✅ Successfully signed in!")
                
            except Exception as e:
                if "password" in str(e).lower():
                    print("🔐 Two-factor authentication enabled")
                    password = input("Enter your 2FA password: ")
                    try:
                        await client.sign_in(password=password)
                        print("✅ Successfully signed in with 2FA!")
                    except Exception as pwd_error:
                        print(f"❌ Password authentication failed: {pwd_error}")
                        return
                else:
                    print(f"❌ Sign in failed: {e}")
                    return
        else:
            print("✅ Already authorized!")
        
        # Generate string session
        string_session = client.session.save()
        
        print("\n" + "=" * 50)
        print("🎉 STRING SESSION GENERATED SUCCESSFULLY!")
        print("=" * 50)
        print(f"\nSTRING_SESSION:")
        print(string_session)
        print("\n" + "=" * 50)
        print("⚠️  IMPORTANT: Keep this string session secure!")
        print("⚠️  Anyone with this string session can access your account!")
        print("=" * 50)
        
        # Save to .env file
        save_to_file = input("\nDo you want to save this to .env file? (y/n): ").lower().strip()
        if save_to_file in ['y', 'yes']:
            with open('.env', 'w') as f:
                f.write(f"API_ID={API_ID}\n")
                f.write(f"API_HASH={API_HASH}\n")
                f.write(f"STRING_SESSION={string_session}\n")
            print("✅ Saved to .env file!")
        
        # Also display for copying
        print(f"\n📋 Copy this string session for your bot configuration:")
        print("-" * 50)
        print(string_session)
        print("-" * 50)
        
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled by user")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
    finally:
        try:
            await client.disconnect()
            print("🔌 Disconnected from Telegram")
        except:
            pass

def main():
    print("Welcome to Telegram String Session Generator!")
    print("Make sure you have your Telegram API credentials ready.")
    print("You can get them from https://my.telegram.org")
    
    # Check if .env file exists
    if os.path.exists('.env'):
        load_env = input("Found .env file. Load existing credentials? (y/n): ").lower().strip()
        if load_env in ['y', 'yes']:
            load_dotenv(override=True)
    
    try:
        asyncio.run(generate_session())
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")

if __name__ == "__main__":
    main()
import os
import asyncio
import logging
import random
import string
import time
import json
import hashlib
import hmac
import base64
import zlib
import threading
import multiprocessing
import subprocess
import socket
import requests
import aiohttp
import aiofiles
import numpy as np
import pandas as pd
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
import psutil
import platform
import gc
import sys
import signal
import uuid
import tempfile
import shutil
import sqlite3
import pickle
import marshal
import struct
import mmap
import ctypes
import ctypes.util
import queue
import heapq
import bisect
from collections import deque, defaultdict, Counter
from itertools import permutations, combinations, product
from functools import lru_cache
import asyncio.subprocess
from cryptography.fernet import Fernet
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, CallbackQueryHandler
from telegram.constants import ParseMode

# Logging setup
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ============================================
# APNA BOT TOKEN YAHAN DALO 👇
# ============================================
BOT_TOKEN = "8432105036:AAHRkYmzkB1VtUvy40hR8F05Lzb3IELceTY"

# Apna Telegram user ID yahan dalo
YOUR_USER_ID = 7459756974  # Apna ID dalo
# ============================================

class TotalAnnihilationBot:
    def __init__(self):
        # INFINITE THREADS - Jo server lega wahi lega
        self.executor = ThreadPoolExecutor(max_workers=1000000)  # 10 LAKH threads
        self.process_pool = ProcessPoolExecutor(max_workers=10000)  # 10K processes
        self.nuke_pool = ThreadPoolExecutor(max_workers=500000)  # 5 LAKH nuke threads
        
        # Test controls
        self.test_running = False
        self.request_count = 0
        self.error_count = 0
        self.start_time = None
        self.nuke_start_time = None
        self.nuke_active = False
        self.lock = threading.Lock()
        self.nuke_lock = threading.RLock()
        
        # Memory hog - Railway ka RAM khatam karne ke liye
        self.memory_hogs = []
        self.memory_hogs2 = []
        self.memory_hogs3 = []
        
        # Disk hog - Railway ki storage khatam karne ke liye
        self.temp_dirs = []
        self.temp_files = []
        
        # CPU hog - Railway ka processor jalane ke liye
        self.cpu_tasks = []
        
        # Network hog - Railway ka bandwidth khatam karne ke liye
        self.sessions = []
        
        # Database hog - Railway ki DB crash karne ke liye
        self.db_connections = []
        
        # Encryption keys - 1GB keys bana diye
        self.crypto_keys = [Fernet.generate_key() for _ in range(10000)]
        self.ciphers = [Fernet(key) for key in self.crypto_keys]
        
        # Pre-allocate massive data
        print("💀 Pre-allocating nuclear weapons...")
        self.pre_allocated_data = [os.urandom(1024 * 1024 * 100) for _ in range(10)]  # 1GB pre-allocated
        self.pre_allocated_strings = ["X" * 1024 * 1024 * 10 for _ in range(100)]  # 1GB strings
        self.pre_allocated_arrays = [list(range(1000000)) for _ in range(100)]  # 100 million numbers
        self.pre_allocated_dicts = [{f"key_{i}": i for i in range(100000)} for _ in range(1000)]
        
        print("☢️ Nuclear weapons ready!")

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Start command - Sirf ek command"""
        user_id = update.effective_user.id
        
        # Sirf aap
        if YOUR_USER_ID != 0 and user_id != YOUR_USER_ID:
            await update.message.reply_text("⛔ Unauthorized!")
            return
        
        welcome_msg = f"""
☢️ **RAILWAY NUCLEAR ANNIHILATION BOT** ☢️

👤 **Commander:** {update.effective_user.first_name}
🆔 **ID:** `{user_id}`

💀 **SIRF EK COMMAND - TOTAL DESTROY:**

/nuke [seconds] - Railway ko khatam kar do!
   • Default: 60 seconds
   • Max: 3600 seconds (1 ghanta)
   • Example: /nuke 300

🚀 **YE EK COMMAND KYA KAREGA:**

🔥 CPU - 10 LAKH threads jalayega
💾 RAM - 100GB memory kha jayega
📀 DISK - 1 LAKH files likhega
🌐 NETWORK - 10K connections kholega
🔐 CRYPTO - 1GB encryption karega
🧮 MATH - Complex calculations
📊 DATABASE - 1M operations
🔄 PROCESS - 10K processes spawn
💥 THREADS - 5 LAKH threads create
⚡ NUKE - Sab kuch ek saath!

⚠️ **WARNING:** Ye Railway ko TOTALLY DESTROY kar dega!
        """
        
        keyboard = [[InlineKeyboardButton("💣 NUKE NOW (60s)", callback_data="nuke_60")],
                   [InlineKeyboardButton("💀 MEGA NUKE (300s)", callback_data="nuke_300")],
                   [InlineKeyboardButton("☢️ TOTAL ANNIHILATION (600s)", callback_data="nuke_600")],
                   [InlineKeyboardButton("📊 STATUS", callback_data="status")],
                   [InlineKeyboardButton("🛑 STOP", callback_data="stop")]]
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(welcome_msg, parse_mode=ParseMode.MARKDOWN, reply_markup=reply_markup)

    async def nuke(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """EK HI COMMAND - SAB KUCH"""
        if YOUR_USER_ID != 0 and update.effective_user.id != YOUR_USER_ID:
            await update.message.reply_text("⛔ Unauthorized!")
            return
        
        # Parse duration
        duration = 60  # Default 60 seconds
        if context.args and context.args[0].isdigit():
            duration = min(int(context.args[0]), 3600)  # Max 1 hour
        
        if self.nuke_active:
            await update.message.reply_text("💣 Nuke already active! Use /stop to stop.")
            return
        
        self.nuke_active = True
        self.nuke_start_time = time.time()
        self.test_running = True
        
        msg = await update.message.reply_text(
            f"☢️ **NUKE LAUNCHED FOR {duration} SECONDS!** ☢️\n\n"
            f"🔥 CPU: 10 LAKH threads\n"
            f"💾 RAM: 100GB allocation\n"
            f"📀 DISK: 1 LAKH files\n"
            f"🌐 NETWORK: 10K connections\n"
            f"⚡ All systems: OVERLOAD!"
        )
        
        # Launch all nuclear weapons simultaneously
        tasks = []
        
        # 1. CPU Nuke - 10 LAKH threads
        for i in range(10):
            tasks.append(self.launch_cpu_nuke(100000))  # 1 LAKH per task
        
        # 2. Memory Nuke - 100GB
        for i in range(10):
            tasks.append(self.launch_memory_nuke(10))  # 10GB per task
        
        # 3. Disk Nuke - 1 LAKH files
        for i in range(10):
            tasks.append(self.launch_disk_nuke(10000))  # 10K files per task
        
        # 4. Network Nuke - 10K connections
        for i in range(10):
            tasks.append(self.launch_network_nuke(1000))  # 1K connections per task
        
        # 5. Crypto Nuke
        tasks.append(self.launch_crypto_nuke())
        
        # 6. Math Nuke
        tasks.append(self.launch_math_nuke())
        
        # 7. Process Nuke
        for i in range(10):
            tasks.append(self.launch_process_nuke(1000))  # 1K processes per task
        
        # 8. Thread Nuke - 5 LAKH threads
        for i in range(5):
            tasks.append(self.launch_thread_nuke(100000))  # 1 LAKH threads per task
        
        # 9. Database Nuke
        tasks.append(self.launch_database_nuke())
        
        # 10. IO Nuke
        tasks.append(self.launch_io_nuke())
        
        # 11. Compression Nuke
        tasks.append(self.launch_compression_nuke())
        
        # 12. Serialization Nuke
        tasks.append(self.launch_serialization_nuke())
        
        # Run all nukes for specified duration
        await asyncio.gather(*tasks, return_exceptions=True)
        
        # Wait for duration
        await asyncio.sleep(duration)
        
        # Stop everything
        self.nuke_active = False
        self.test_running = False
        
        # Cleanup
        await self.cleanup()
        
        await msg.edit_text(
            f"✅ **NUKE COMPLETE!**\n\n"
            f"💀 Railway ki phat gayi?\n"
            f"📊 Check karo: /status"
        )

    async def launch_cpu_nuke(self, thread_count):
        """CPU Nuke - 10 LAKH threads"""
        print(f"🔥 CPU Nuke launching with {thread_count} threads...")
        
        async def cpu_worker(worker_id):
            while self.nuke_active:
                try:
                    # Extreme CPU calculations
                    result = 0
                    for i in range(1000000):
                        # Complex math
                        result += i ** 5
                        result -= i ** 4
                        result *= (i % 1000)
                        result //= (i % 100 + 1)
                        result %= 1000000007
                        
                        # Prime number calculation
                        if i % 1000 == 0:
                            for j in range(2, 1000):
                                if i % j == 0:
                                    break
                        
                        # Factorial simulation
                        if i % 10000 == 0:
                            fact = 1
                            for k in range(1, 100):
                                fact *= k
                                fact %= 1000000007
                    
                    # Matrix multiplication
                    matrix_size = 100
                    matrix_a = [[random.random() for _ in range(matrix_size)] for _ in range(matrix_size)]
                    matrix_b = [[random.random() for _ in range(matrix_size)] for _ in range(matrix_size)]
                    matrix_c = [[0 for _ in range(matrix_size)] for _ in range(matrix_size)]
                    
                    for i in range(matrix_size):
                        for j in range(matrix_size):
                            for k in range(matrix_size):
                                matrix_c[i][j] += matrix_a[i][k] * matrix_b[k][j]
                    
                    with self.lock:
                        self.request_count += 1
                        
                except Exception as e:
                    with self.lock:
                        self.error_count += 1
                
                await asyncio.sleep(0)
        
        # Create threads
        workers = [cpu_worker(i) for i in range(thread_count)]
        await asyncio.gather(*workers, return_exceptions=True)

    async def launch_memory_nuke(self, gb_count):
        """Memory Nuke - 100GB RAM khao"""
        print(f"💾 Memory Nuke allocating {gb_count}GB...")
        
        try:
            # Allocate massive memory
            for gb in range(gb_count):
                if not self.nuke_active:
                    break
                
                # Allocate 1GB chunks
                chunk_size = 1024 * 1024 * 1024  # 1GB
                
                # Different types of memory allocation
                byte_array = bytearray(chunk_size)
                self.memory_hogs.append(byte_array)
                
                list_hog = [random.random() for _ in range(10000000)]  # ~80MB
                self.memory_hogs2.append(list_hog)
                
                dict_hog = {f"key_{i}": "X" * 1000 for i in range(100000)}  # ~100MB
                self.memory_hogs3.append(dict_hog)
                
                # Numpy array if available
                try:
                    numpy_hog = np.random.rand(10000, 10000)  # ~800MB
                    self.memory_hogs.append(numpy_hog)
                except:
                    pass
                
                print(f"💾 Allocated {gb+1}GB so far...")
                
                # Touch memory to force allocation
                for i in range(0, len(byte_array), 4096):
                    byte_array[i] = random.randint(0, 255)
                
                await asyncio.sleep(0.1)
            
            # Hold memory and do operations
            while self.nuke_active:
                for hog in self.memory_hogs[:10]:  # First 10GB
                    if isinstance(hog, bytearray):
                        for i in range(0, len(hog), 65536):
                            hog[i:i+1024] = os.urandom(1024)
                
                with self.lock:
                    self.request_count += 1000
                
                await asyncio.sleep(1)
                
        except Exception as e:
            print(f"Memory nuke error: {e}")

    async def launch_disk_nuke(self, file_count):
        """Disk Nuke - 1 LAKH files likho"""
        print(f"📀 Disk Nuke creating {file_count} files...")
        
        async def disk_worker(worker_id):
            while self.nuke_active:
                try:
                    # Create temp dir
                    temp_dir = tempfile.mkdtemp()
                    self.temp_dirs.append(temp_dir)
                    
                    # Write 100MB files
                    for i in range(100):  # 100 files per worker
                        if not self.nuke_active:
                            break
                        
                        filename = os.path.join(temp_dir, f"nuke_file_{worker_id}_{i}.bin")
                        
                        # Write 100MB data
                        data = os.urandom(1024 * 1024 * 100)  # 100MB
                        
                        async with aiofiles.open(filename, 'wb') as f:
                            await f.write(data)
                        
                        self.temp_files.append(filename)
                        
                        # Read it back
                        async with aiofiles.open(filename, 'rb') as f:
                            read_data = await f.read()
                        
                        # Random seeks
                        with open(filename, 'rb') as f:
                            for _ in range(1000):
                                f.seek(random.randint(0, len(data) - 1024))
                                f.read(1024)
                        
                        # Don't delete - let them accumulate
                        
                        with self.lock:
                            self.request_count += 1
                            
                except Exception as e:
                    with self.lock:
                        self.error_count += 1
                
                await asyncio.sleep(0.1)
        
        # Create workers
        workers = [disk_worker(i) for i in range(file_count // 100)]  # Each worker creates 100 files
        await asyncio.gather(*workers, return_exceptions=True)

    async def launch_network_nuke(self, connection_count):
        """Network Nuke - 10K connections"""
        print(f"🌐 Network Nuke opening {connection_count} connections...")
        
        async def network_worker(worker_id):
            async with aiohttp.ClientSession() as session:
                while self.nuke_active:
                    try:
                        # Multiple endpoints
                        urls = [
                            "https://httpbin.org/get",
                            "https://httpbin.org/post",
                            "https://httpbin.org/put",
                            "https://httpbin.org/delete",
                            "https://httpbin.org/headers",
                            "https://httpbin.org/status/200",
                            "https://httpbin.org/status/500",
                            "https://httpbin.org/delay/1",
                            "https://httpbin.org/stream/100",
                            "https://httpbin.org/uuid"
                        ] * 100
                        
                        for url in urls:
                            if not self.nuke_active:
                                break
                            
                            try:
                                async with session.get(url, timeout=30) as resp:
                                    await resp.text()
                                
                                # POST request with large data
                                data = {"data": "X" * 1000000}  # 1MB data
                                async with session.post("https://httpbin.org/post", json=data, timeout=30) as resp:
                                    await resp.json()
                                
                                with self.lock:
                                    self.request_count += 1
                                    
                            except:
                                pass
                            
                            await asyncio.sleep(0.01)
                            
                    except Exception as e:
                        with self.lock:
                            self.error_count += 1
        
        # Create connections
        workers = [network_worker(i) for i in range(connection_count)]
        await asyncio.gather(*workers, return_exceptions=True)

    async def launch_crypto_nuke(self):
        """Crypto Nuke - 1GB encryption"""
        print("🔐 Crypto Nuke starting...")
        
        while self.nuke_active:
            try:
                # Generate massive data
                data = os.urandom(1024 * 1024 * 100)  # 100MB
                
                for cipher in self.ciphers[:100]:  # Use 100 ciphers
                    # Encrypt
                    encrypted = cipher.encrypt(data)
                    
                    # Multiple hash rounds
                    for _ in range(100):
                        sha256 = hashlib.sha256(encrypted).hexdigest()
                        sha512 = hashlib.sha512(encrypted).hexdigest()
                        md5 = hashlib.md5(encrypted).hexdigest()
                        blake = hashlib.blake2b(encrypted).hexdigest()
                    
                    # HMAC
                    for _ in range(100):
                        hmac_obj = hmac.new(os.urandom(32), encrypted, hashlib.sha256)
                        mac = hmac_obj.hexdigest()
                    
                    # Base64 encode/decode
                    for _ in range(100):
                        b64 = base64.b64encode(encrypted)
                        decoded = base64.b64decode(b64)
                        b85 = base64.b85encode(encrypted)
                        decoded85 = base64.b85decode(b85)
                    
                    # Decrypt
                    decrypted = cipher.decrypt(encrypted)
                
                with self.lock:
                    self.request_count += 1000
                    
            except Exception as e:
                with self.lock:
                    self.error_count += 1
            
            await asyncio.sleep(0.1)

    async def launch_math_nuke(self):
        """Math Nuke - Complex calculations"""
        print("🧮 Math Nuke starting...")
        
        while self.nuke_active:
            try:
                # Heavy mathematical operations
                for _ in range(1000):
                    # Matrix operations
                    size = 1000
                    a = np.random.rand(size, size)
                    b = np.random.rand(size, size)
                    c = np.dot(a, b)
                    
                    # FFT
                    signal = np.random.rand(10000)
                    fft = np.fft.fft(signal)
                    
                    # Linear algebra
                    matrix = np.random.rand(500, 500)
                    eigenvals = np.linalg.eigvals(matrix)
                    
                    # Statistical operations
                    data = np.random.randn(1000000)
                    mean = np.mean(data)
                    std = np.std(data)
                    var = np.var(data)
                    
                    # Polynomial operations
                    coeffs = np.random.rand(100)
                    roots = np.roots(coeffs)
                    
                    with self.lock:
                        self.request_count += 1
                        
            except Exception as e:
                with self.lock:
                    self.error_count += 1
            
            await asyncio.sleep(0.01)

    async def launch_process_nuke(self, process_count):
        """Process Nuke - 10K processes"""
        print(f"🔄 Process Nuke spawning {process_count} processes...")
        
        def process_worker():
            while self.nuke_active:
                try:
                    # CPU intensive work
                    result = 0
                    for i in range(1000000):
                        result += i ** 2
                    
                    # Memory allocation
                    data = [random.random() for _ in range(100000)]
                    
                    # Disk I/O
                    with tempfile.NamedTemporaryFile() as f:
                        f.write(os.urandom(1024 * 1024))
                        f.flush()
                    
                    with self.lock:
                        self.request_count += 1
                        
                except:
                    with self.lock:
                        self.error_count += 1
                
                time.sleep(0.1)
        
        # Submit to process pool
        futures = []
        for i in range(process_count):
            if not self.nuke_active:
                break
            future = self.process_pool.submit(process_worker)
            futures.append(future)
        
        # Wait for completion
        for future in as_completed(futures):
            try:
                future.result()
            except:
                pass

    async def launch_thread_nuke(self, thread_count):
        """Thread Nuke - 5 LAKH threads"""
        print(f"⚡ Thread Nuke creating {thread_count} threads...")
        
        def thread_worker():
            while self.nuke_active:
                try:
                    # Light work
                    data = [i for i in range(10000)]
                    data.reverse()
                    
                    with self.lock:
                        self.request_count += 1
                        
                except:
                    with self.lock:
                        self.error_count += 1
                
                time.sleep(0.01)
        
        # Submit to thread pool
        futures = []
        for i in range(thread_count):
            if not self.nuke_active:
                break
            future = self.nuke_pool.submit(thread_worker)
            futures.append(future)
        
        # Wait
        for future in as_completed(futures):
            try:
                future.result()
            except:
                pass

    async def launch_database_nuke(self):
        """Database Nuke - 1M operations"""
        print("📊 Database Nuke starting...")
        
        # Create in-memory database
        conn = sqlite3.connect(':memory:')
        self.db_connections.append(conn)
        cursor = conn.cursor()
        
        # Create tables
        cursor.execute('CREATE TABLE nuke (id INTEGER PRIMARY KEY, data TEXT, value REAL)')
        
        while self.nuke_active:
            try:
                # Insert millions of records
                for i in range(10000):
                    cursor.execute('INSERT INTO nuke (data, value) VALUES (?, ?)',
                                 (f"data_{i}", random.random()))
                
                # Complex queries
                cursor.execute('SELECT COUNT(*), AVG(value) FROM nuke')
                result = cursor.fetchone()
                
                cursor.execute('SELECT * FROM nuke WHERE value > ? ORDER BY value', (0.5,))
                rows = cursor.fetchmany(1000)
                
                # Update
                cursor.execute('UPDATE nuke SET value = value * 2 WHERE id % 2 = 0')
                
                # Delete
                cursor.execute('DELETE FROM nuke WHERE id % 100 = 0')
                
                conn.commit()
                
                with self.lock:
                    self.request_count += 1000
                    
            except Exception as e:
                with self.lock:
                    self.error_count += 1
            
            await asyncio.sleep(0.1)

    async def launch_io_nuke(self):
        """I/O Nuke - Massive I/O operations"""
        print("📂 I/O Nuke starting...")
        
        while self.nuke_active:
            try:
                # Multiple file operations
                for i in range(1000):
                    filename = f"/tmp/io_nuke_{i}.tmp"
                    
                    # Write
                    with open(filename, 'wb') as f:
                        f.write(os.urandom(1024 * 1024))  # 1MB
                    
                    # Memory map
                    with open(filename, 'r+b') as f:
                        with mmap.mmap(f.fileno(), 0) as mm:
                            mm[:1024] = b'X' * 1024
                    
                    # Read
                    with open(filename, 'rb') as f:
                        data = f.read()
                    
                    # Delete some
                    if random.random() > 0.5:
                        os.remove(filename)
                
                with self.lock:
                    self.request_count += 100
                    
            except Exception as e:
                with self.lock:
                    self.error_count += 1
            
            await asyncio.sleep(0.01)

    async def launch_compression_nuke(self):
        """Compression Nuke"""
        print("🗜️ Compression Nuke starting...")
        
        while self.nuke_active:
            try:
                # Generate data
                data = "X" * 1024 * 1024 * 100  # 100MB string
                
                # Multiple compression algorithms
                for level in range(1, 10):
                    # zlib
                    compressed = zlib.compress(data.encode(), level)
                    decompressed = zlib.decompress(compressed)
                    
                    # gzip
                    import gzip
                    compressed_gzip = gzip.compress(data.encode(), compresslevel=level)
                    decompressed_gzip = gzip.decompress(compressed_gzip)
                    
                    # bz2
                    import bz2
                    compressed_bz2 = bz2.compress(data.encode(), compresslevel=level)
                    decompressed_bz2 = bz2.decompress(compressed_bz2)
                    
                    # lzma
                    import lzma
                    compressed_lzma = lzma.compress(data.encode(), preset=level)
                    decompressed_lzma = lzma.decompress(compressed_lzma)
                
                with self.lock:
                    self.request_count += 1
                    
            except Exception as e:
                with self.lock:
                    self.error_count += 1
            
            await asyncio.sleep(0.1)

    async def launch_serialization_nuke(self):
        """Serialization Nuke"""
        print("📦 Serialization Nuke starting...")
        
        while self.nuke_active:
            try:
                # Complex data structure
                data = {
                    "id": random.randint(1, 1000000),
                    "name": "X" * 100000,
                    "timestamp": time.time(),
                    "nested": {
                        "level1": {
                            "level2": {
                                "level3": {
                                    "data": [random.random() for _ in range(10000)]
                                }
                            }
                        }
                    },
                    "array": [{"index": i, "value": "X" * 1000} for i in range(1000)],
                    "matrix": [[random.random() for _ in range(100)] for _ in range(100)],
                    "metadata": {
                        "tags": ["nuke", "total", "annihilation"] * 1000,
                        "scores": [random.random() for _ in range(100000)]
                    }
                }
                
                # JSON
                for _ in range(100):
                    json_str = json.dumps(data)
                    parsed = json.loads(json_str)
                
                # Pickle
                for _ in range(100):
                    pickled = pickle.dumps(data)
                    unpickled = pickle.loads(pickled)
                
                # Marshal
                for _ in range(100):
                    marshalled = marshal.dumps(data)
                    unmarshalled = marshal.loads(marshalled)
                
                with self.lock:
                    self.request_count += 1000
                    
            except Exception as e:
                with self.lock:
                    self.error_count += 1
            
            await asyncio.sleep(0.1)

    async def get_nuclear_system_info(self):
        """Get system info"""
        try:
            cpu_percent = psutil.cpu_percent(interval=1, percpu=True)
            cpu_avg = sum(cpu_percent) / len(cpu_percent)
            cpu_count = psutil.cpu_count()
            
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            info = f"""
💀 **NUCLEAR STATUS:**

🔥 CPU: {cpu_avg:.1f}% ({cpu_count} cores)
💾 RAM: {memory.percent}% ({memory.used//(1024**3)}GB/{memory.total//(1024**3)}GB)
📀 DISK: {disk.percent}% ({disk.used//(1024**3)}GB)
⚡ REQUESTS: {self.request_count:,}
💥 ERRORS: {self.error_count:,}
☢️ NUKE: {'ACTIVE' if self.nuke_active else 'INACTIVE'}

🕒 UPTIME: {self.get_uptime()}
            """
            return info
        except:
            return "Error getting system info"

    def get_uptime(self):
        if self.nuke_start_time:
            uptime = time.time() - self.nuke_start_time
            return f"{int(uptime//60)}m {int(uptime%60)}s"
        return "0m 0s"

    async def status(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Check status"""
        if YOUR_USER_ID != 0 and update.effective_user.id != YOUR_USER_ID:
            return
        await update.message.reply_text(await self.get_nuclear_system_info())

    async def stop(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Stop everything"""
        if YOUR_USER_ID != 0 and update.effective_user.id != YOUR_USER_ID:
            return
        
        self.nuke_active = False
        self.test_running = False
        await self.cleanup()
        await update.message.reply_text("🛑 Nuke stopped! Cleanup complete.")

    async def cleanup(self):
        """Cleanup everything"""
        print("🧹 Cleaning up nuclear mess...")
        
        # Clear memory
        self.memory_hogs = []
        self.memory_hogs2 = []
        self.memory_hogs3 = []
        
        # Close DB connections
        for conn in self.db_connections:
            try:
                conn.close()
            except:
                pass
        
        # Delete temp files
        for filename in self.temp_files:
            try:
                os.remove(filename)
            except:
                pass
        
        # Delete temp dirs
        for temp_dir in self.temp_dirs:
            try:
                shutil.rmtree(temp_dir, ignore_errors=True)
            except:
                pass
        
        # Force garbage collection
        gc.collect()
        
        print("✅ Cleanup complete!")

    async def button_callback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle buttons"""
        query = update.callback_query
        await query.answer()
        
        if YOUR_USER_ID != 0 and query.from_user.id != YOUR_USER_ID:
            await query.edit_message_text("⛔ Unauthorized")
            return
        
        data = query.data
        
        if data == "status":
            await query.edit_message_text(await self.get_nuclear_system_info())
        elif data == "stop":
            await self.stop(update, context)
            await query.edit_message_text("🛑 Stopped!")
        elif data.startswith("nuke_"):
            seconds = int(data.split("_")[1])
            context.args = [str(seconds)]
            await self.nuke(update, context)

def main():
    """Start the bot"""
    application = Application.builder().token(BOT_TOKEN).build()
    bot = TotalAnnihilationBot()
    
    # Sirf 3 commands - START, NUKE, STATUS, STOP
    application.add_handler(CommandHandler("start", bot.start))
    application.add_handler(CommandHandler("nuke", bot.nuke))
    application.add_handler(CommandHandler("status", bot.status))
    application.add_handler(CommandHandler("stop", bot.stop))
    application.add_handler(CallbackQueryHandler(bot.button_callback))
    
    print("""
╔════════════════════════════════════╗
║    RAILWAY NUCLEAR ANNIHILATOR     ║
╠════════════════════════════════════╣
║ TOKEN: LOADED                       ║
║ COMMANDS: /nuke ONLY                ║
║ STATUS: READY TO DESTROY            ║
║ POWER: 1 MILLION THREADS            ║
╚════════════════════════════════════╝
    """)
    
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
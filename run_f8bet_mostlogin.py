#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tool đăng ký hàng loạt F8BET (f8betcce.com) qua MostLogin antidetect browser.

Usage:
    python run_f8bet_mostlogin.py          # chạy GUI
    python run_f8bet_mostlogin.py --nogui  # chạy console mặc định

Cấu hình môi trường (tùy chọn):
    MOSTLOGIN_BASE_URL=http://127.0.0.1:30898
    MOSTLOGIN_AUTH_KEY=20eaa3c687784dc696afc139cf21c320
"""
from __future__ import annotations

import sys


def _show_error(title: str, message: str) -> None:
    try:
        import ctypes
        ctypes.windll.user32.MessageBoxW(0, message, title, 0x10)
    except Exception:
        pass


def main() -> int:
    try:
        if sys.stdout:
            sys.stdout.reconfigure(encoding='utf-8')

        import argparse
        import asyncio
        import os

        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

        from f8bet_mostlogin.gui import main as gui_main
        from f8bet_mostlogin.logger import setup_logging
        from f8bet_mostlogin.runner import RegistrationRunner
    except Exception as e:
        _show_error('Lỗi khởi động tool', f'Không thể tải các module cần thiết:\n{e}')
        return 1

    def parse_args():
        p = argparse.ArgumentParser(description='F8BET MostLogin bulk registration')
        p.add_argument('--nogui', action='store_true', help='Chạy console không GUI')
        p.add_argument('--count', type=int, default=1, help='Số lượng (0=unlimited)')
        p.add_argument('--workers', type=int, default=2, help='Số luồng')
        p.add_argument('--proxy', action='store_true', help='Dùng proxy từ proxy.txt')
        p.add_argument('--no-cookie', action='store_true', help='Không xuất cookie')
        p.add_argument('--delay', type=float, default=3.0, help='Delay giữa các account (giây)')
        p.add_argument('--headless', action='store_true', help='Chạy browser ẩn (có thể bị detect, thử nghiệm)')
        return p.parse_args()

    async def console_run(args):
        setup_logging(log_to_file=True)
        runner = RegistrationRunner(
            workers=args.workers,
            count=args.count,
            use_proxy=args.proxy,
            export_cookie=not args.no_cookie,
            delay_seconds=args.delay,
            headless=args.headless
        )
        stats = await runner.run()
        print(f"\nKết quả: total={stats.total} success={stats.success} fail={stats.fail} "
              f"reason={stats.stop_reason or 'done'}")

    try:
        args = parse_args()
        if args.nogui:
            asyncio.run(console_run(args))
        else:
            gui_main()
    except Exception as e:
        _show_error('Lỗi khi chạy tool', f'Đã xảy ra lỗi:\n{e}')
        return 1

    return 0


if __name__ == '__main__':
    sys.exit(main())

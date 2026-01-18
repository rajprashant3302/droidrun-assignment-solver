#!/usr/bin/env python3
import asyncio
import os
from colorama import init, Fore, Style
from agents.assignment_agent import run_assignment_agent

# Initialize colorama for cross-platform colored output
init(autoreset=True)


def print_banner():
    print(
        f"""
{Fore.CYAN}{Style.BRIGHT}
 █████╗ ███████╗███████╗██╗ ██████╗ ███╗   ██╗███╗   ███╗███████╗███╗   ██╗████████╗
██╔══██╗██╔════╝██╔════╝██║██╔════╝ ████╗  ██║████╗ ████║██╔════╝████╗  ██║╚══██╔══╝
███████║███████╗███████╗██║██║  ███╗██╔██╗ ██║██╔████╔██║█████╗  ██╔██╗ ██║   ██║   
██╔══██║╚════██║╚════██║██║██║   ██║██║╚██╗██║██║╚██╔╝██║██╔══╝  ██║╚██╗██║   ██║   
██║  ██║███████║███████║██║╚██████╔╝██║ ╚████║██║ ╚═╝ ██║███████╗██║ ╚████║   ██║   
╚═╝  ╚═╝╚══════╝╚══════╝╚═╝ ╚═════╝ ╚═╝  ╚═══╝╚═╝     ╚═╝╚══════╝╚═╝  ╚═══╝   ╚═╝   
{Style.RESET_ALL}
{Fore.YELLOW}{Style.BRIGHT}🎓 Autonomous WhatsApp Assignment Solver & Submitter 🎓{Style.RESET_ALL}
{Fore.GREEN}Press Enter to start the assignment automation...{Style.RESET_ALL}
"""
    )


def print_agent_status(agent_name: str):
    print(f"\n{Fore.CYAN}{Style.BRIGHT}🤖 Running Agent: {agent_name}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'=' * 60}{Style.RESET_ALL}")


async def main():
    # Banner + user confirmation
    print_banner()
    input()

    print(
        f"{Fore.GREEN}{Style.BRIGHT}🚀 Assignment Agent is starting up...{Style.RESET_ALL}"
    )

    # Prepare workspace
    os.makedirs("data", exist_ok=True)

    # Run agent
    print_agent_status("ASSIGNMENT_SUBMISSION_AGENT")

    try:
        success = await run_assignment_agent()

        if success:
            print(
                f"\n{Fore.GREEN}{Style.BRIGHT}✅ Assignment workflow completed successfully!{Style.RESET_ALL}"
            )
            print(
                f'{Fore.GREEN}🎉 Assignment submitted successfully for Prashant Raj (2401CS04).{Style.RESET_ALL}'
            )
        else:
            print(
                f"\n{Fore.RED}{Style.BRIGHT}🚨 Assignment automation failed.{Style.RESET_ALL}"
            )
            print(
                f"{Fore.YELLOW}⚠️ Manual intervention may be required.{Style.RESET_ALL}"
            )

    except Exception as e:
        print(
            f"\n{Fore.RED}{Style.BRIGHT}❌ Fatal error occurred:{Style.RESET_ALL}"
        )
        print(f"{Fore.RED}{e}{Style.RESET_ALL}")

    print(
        f"\n{Fore.CYAN}{Style.BRIGHT}👋 Session ended. Stay stress-free!{Style.RESET_ALL}"
    )


if __name__ == "__main__":
    asyncio.run(main())

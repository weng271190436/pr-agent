#!/usr/bin/env python3
"""Interactive PR Chat Tool - Ask questions about a PR interactively with conversation history"""

import sys
from pr_agent import cli
from pr_agent.config_loader import get_settings

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 pr_chat_interactive.py <PR_URL>")
        print("Example: python3 pr_chat_interactive.py https://github.com/kubefleet-dev/kubefleet/pull/373")
        sys.exit(1)
    
    pr_url = sys.argv[1]
    
    print("=" * 60)
    print("Interactive PR Chat (with conversation history)")
    print("=" * 60)
    print(f"PR: {pr_url}")
    print("\nType your questions below. Type 'exit', 'quit', or press Ctrl+C to quit.")
    print("Type 'review' for a full review, 'improve' for suggestions.")
    print("Type 'clear' to clear conversation history.")
    print("=" * 60)
    print()
    
    # Enable conversation history and console output
    get_settings().set("config.publish_output", False)
    get_settings().set("pr_questions.use_conversation_history", True)
    
    # Track conversation for context
    conversation_history = []
    
    while True:
        try:
            question = input("\n🤔 Ask: ").strip()
            
            if not question:
                continue
                
            if question.lower() in ['exit', 'quit', 'q']:
                print("\nGoodbye! 👋")
                break
            
            # Clear history command
            if question.lower() == 'clear':
                conversation_history = []
                print("✓ Conversation history cleared")
                continue
            
            # Handle special commands
            if question.lower() == 'review':
                command = "/review"
            elif question.lower() == 'improve':
                command = "/improve"
            elif question.lower() == 'describe':
                command = "/describe"
            elif question.lower().startswith('/'):
                command = question
            else:
                # For ask commands, add conversation context
                if conversation_history:
                    # Show user we're using history
                    print(f"💭 Using context from {len(conversation_history)} previous question(s)")
                    # Include previous questions for context
                    context_str = "\n".join([f"- {q}" for q in conversation_history[-3:]])  # Last 3 questions
                    enhanced_question = f"Context from previous questions:\n{context_str}\n\nCurrent question: {question}"
                    command = f'/ask "{enhanced_question}"'
                else:
                    command = f'/ask "{question}"'
                
                # Store question in history
                conversation_history.append(question)
            
            print()
            cli.run_command(pr_url, command)
            
        except KeyboardInterrupt:
            print("\n\nGoodbye! 👋")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            continue

if __name__ == '__main__':
    main()

import re
import random

class SimpleChatbot:
    def __init__(self):
        # eisagwgh patterns kai sxetikwn apanthsewn
        self.patterns = [
            # synaisthimata lyphs/thlipshs
            {
                'pattern': r'.*I feel (sad|depressed|down|upset|heartbroken).*',
                'responses': [
                    'I am sorry you feel {0}',
                    'What makes you feel {0}?'
                    'When did you start feeling {0}?'
                ]
            },
            # synaithimata xaras
            {
                'pattern': r'.*I feel (happy|joyful|glad|cheerful|content).*',
                'responses': [
                    'I am happy you are {0}!',
                    'What makes you feel {0}?'
                    'It is great that you feel this way!',
                    'May you continue to feel {0}!'
                ]
            },
            # synaisthimata thymoy
            {
                'pattern': r'.*(I feel (angry|mad|furious|annoyed)) (.+)',
                'responses': [
                    'I understand that you are {0}.',
                    'What made you feel {0}?'
                    'How can you deal with {1}?',
                    'What could make you feel better about {1}?'
                ]
            },
            # synaisthimata fovoy/agxoys
            {
                'pattern': r'.*(I feel (scared|worried|anxious|terrified)) (.+)',
                'responses': [
                    'What makes you feel {0}?',
                    'Being {0} is not easy. When did you start worrying about {1}?',
                    'Have you talked to anyone about {1}?'
                ]
            },
            # sxeseis
            {
                'pattern': r'.*(my mom|my mother|my dad|my father|my friend|my brother|my sister|my boyfriend|my girlfriend) (.+)',
                'responses': [
                    'What is your relationship with {0} like?',
                    'How do you feel when {0} {1};',
                    'Would you want anything to change in your relationship with {0}?'
                ]
            },
            # provlhmata
            {
                'pattern': r'.*(I have a problem|I am in trouble|I need help with) (.+)',
                'responses': [
                    'I understand that {1}.'
                    'When did {1} start?'
                    'How could you deal with this?',
                ]
            },
            # erwthsh gia to 'eliza'
            {
                'pattern': r'.*(what do you think about|what do you believe about|what is your opinion on) (.+)',
                'responses': [
                    'My opinion is not as important as yours.'
                    'What do you think about {1}?',
                    'Why is what i think about {1} important to you?',
                ]
            },
            # epithymies
            {
                'pattern': r'.*(i want to|i wish to|i would like to|i hope) (.+)',
                'responses': [
                    'What is stopping you from {1}?',
                    'What could you do to {1}?'
                    'How would {1} make you feel?'
                ]
            }
        ]
        
        # genikes apanthseis xwris pattern
        self.default_responses = [
            'Tell me more about this.',
            'How does this make you feel?',
            'What do you think about this?',
            'Can you explain?',
            'Continue..',
            'What is your reaction to this?',
            'What does this mean for you?'
        ]

    def respond(self, user_input):
        """Typing..."""
        user_input = user_input.lower().strip()
        
        # elegxos pattern
        for pattern_dict in self.patterns:
            pattern = pattern_dict['pattern']
            responses = pattern_dict['responses']
            
            match = re.match(pattern, user_input)
            if match:
                # tyxaia epilogh apanthshs
                response_template = random.choice(responses)
                
                # antikatastash me groups tou 'match'
                try:
                    response = response_template.format(*match.groups())
                except:
                    # epistrofh apanthshs an de vrethei match
                    response = response_template
                
                return response
        
        return random.choice(self.default_responses)

    def chat(self):
        """Chat with Eliza!"""
        print("Hello! I am here to listen. Tell me what's on your mind.")
        print("(Press 'exit' to end the conversation.)")
        print("-" * 50)
        
        while True:
            user_input = input("You: ")
            
            if user_input.lower() in ['exit']:
                print("Chatbot: Bye! Hope I could be of use.")
                break
            
            if user_input.strip():
                response = self.respond(user_input)
                print(f"Chatbot: {response}")
            else:
                print("Chatbot: You haven't typed anything yet.")


if __name__ == "__main__":
    bot = SimpleChatbot()
    bot.chat()
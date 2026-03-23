import random
from django.http import JsonResponse


JOKES = [
    {"setup": "Why don't scientists trust atoms?", "punchline": "Because they make up everything!"},
    {"setup": "Why did the scarecrow win an award?", "punchline": "Because he was outstanding in his field!"},
    {"setup": "Why don't eggs tell jokes?", "punchline": "They'd crack each other up!"},
    {"setup": "What do you call a fake noodle?", "punchline": "An impasta!"},
    {"setup": "Why did the bicycle fall over?", "punchline": "Because it was two-tired!"},
    {"setup": "What do you call cheese that isn't yours?", "punchline": "Nacho cheese!"},
    {"setup": "Why can't you give Elsa a balloon?", "punchline": "Because she'll let it go!"},
    {"setup": "What do you call a sleeping dinosaur?", "punchline": "A dino-snore!"},
    {"setup": "Why did the math book look so sad?", "punchline": "Because it had too many problems!"},
    {"setup": "What do you call a fish without eyes?", "punchline": "A fsh!"},
    {"setup": "Why did the golfer bring an extra pair of pants?", "punchline": "In case he got a hole in one!"},
    {"setup": "What do you get when you cross a snowman and a vampire?", "punchline": "Frostbite!"},
    {"setup": "Why don't skeletons fight each other?", "punchline": "They don't have the guts!"},
    {"setup": "What do you call a bear with no teeth?", "punchline": "A gummy bear!"},
    {"setup": "Why did the tomato turn red?", "punchline": "Because it saw the salad dressing!"},
]


def random_joke(request):
    joke = random.choice(JOKES)
    return JsonResponse(joke)

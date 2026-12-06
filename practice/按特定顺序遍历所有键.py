favorite_language = {
    'jen': 'python',
    'sarcha': 'c',
    'edward': 'ruby',
    'lixiaojiang': 'python',
}
for name in sorted(favorite_language.keys()):
    print(name.title() + ", thank you for taking the poll.")
favorite_language = {
    'jen': 'python',
    'sarcha': 'c',
    'edward': 'ruby',
    'lixiaojiang': 'python',
}
print("The following languages have been mentioned:")
for language in favorite_language.values():
    print(language.title())
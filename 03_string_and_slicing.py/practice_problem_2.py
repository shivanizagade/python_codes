#write a program to fill in aletter template given below with name and date
letter = '''dear <|Name|>, 
            you are selected!
            <|Date|>'''
print (letter.replace("<|Name|>","shivani").replace("<|Date|>","24 sept 2026"))
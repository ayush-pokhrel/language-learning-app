#print("Language Learning App")
#
import json
#class Connect:
#    def words_ext(self):
#        with open("data/words.json") as f:
#            data = json.load(f)
#
#        return data
#
#connect = Connect
#print(connect.words_ext(self))
#
#---
#thing that you said to do:

import json
a = []
class Words:
    def words_exe(self):
        with open("data/words.json") as f:
            b = json.load(f)
            a.append(b)
            a.append(b.keys())
            a.append(b.values())
            c = 1
            while c:
                a.append(b.keys())

        return a

w = Words()
print(w.words_exe())


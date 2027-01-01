# - Import os.
# - Check whether my_intro.txt exists.
# - Display an appropriate message.

import os
if os.path.exists("Exercise_files/my_intro.txt"):
    print ("File Exists")
else:
    print ("Not Exists")

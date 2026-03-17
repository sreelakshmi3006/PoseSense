import time
import winsound


class PostureAlert:

    def __init__(self):

        self.bad_start = None
        self.beep30 = False
        self.beep180 = False

    def update(self, extreme_bad):

        if extreme_bad:

            if self.bad_start is None:
                self.bad_start = time.time()

            elapsed = time.time() - self.bad_start

            if elapsed > 30 and not self.beep30:
                winsound.Beep(800, 200)
                self.beep30 = True

            if elapsed > 180 and not self.beep180:
                winsound.Beep(1000, 1000)
                self.beep180 = True
                return "Stand up! Stretch! Sit upright!"

        else:

            self.bad_start = None
            self.beep30 = False
            self.beep180 = False

        return None
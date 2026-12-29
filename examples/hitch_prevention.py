"""Small synthetic UI replay. Times are integer milliseconds, no I/O."""
from dataclasses import dataclass


@dataclass
class Preview:
    dwell: int = 50
    ttl: int = 200
    generation: int = 0
    key: str = ""
    focused: int = 0
    pending: bool = False
    expires: int = -1
    sends: int = 0

    def focus(self, key, now):
        self.generation += 1
        self.key, self.focused = key, now
        self.pending, self.expires = False, -1

    def request(self, now):
        if not self.key or self.pending or now < self.expires:
            return None
        if now - self.focused < self.dwell:
            return None
        self.pending = True
        return self.generation

    def ready(self, ticket, now):
        if self.pending and ticket == self.generation:
            self.pending = False
            self.expires = now + self.ttl

    def confirm(self, now):
        if not self.key:
            return "ignored"
        result = "hit" if now < self.expires else "fallback"
        self.sends += 1
        self.focus("", now)
        return result


def compare_frames(baseline, candidate, budget):
    """Compare matched synthetic phases without hiding a moved spike."""
    if not baseline or baseline.keys() != candidate.keys():
        raise ValueError("Both runs need identical named phases")
    return [phase for phase in candidate
            if candidate[phase] > budget and candidate[phase] > baseline[phase]]


if __name__ == "__main__":
    preview = Preview()
    preview.focus("send", 0)
    ticket = preview.request(50)
    preview.ready(ticket, 130)
    print("Sends before confirmation:", preview.sends)
    print("At 180 ms:", preview.confirm(180), "sends:", preview.sends)
    before = dict(hover=8, click=48, cleanup=8)
    after = dict(hover=8, click=8, cleanup=48)
    print("Regressed phases:", compare_frames(before, after, 16.67))

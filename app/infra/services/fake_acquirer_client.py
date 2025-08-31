class FakeAcquirerClient:
    def authorize(self, payment):
        return type("Result", (), {"success": True})

    def capture(self, payment):
        return type("Result", (), {"success": True})

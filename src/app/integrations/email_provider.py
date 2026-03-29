class EmailProviderClient:
    def send(self, to_email: str, subject: str, body: str) -> None:
        raise NotImplementedError

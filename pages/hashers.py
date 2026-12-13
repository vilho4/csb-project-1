from django.contrib.auth.hashers import PBKDF2PasswordHasher


class NotebookPasswordHasher(PBKDF2PasswordHasher):

    # FLAW 2: Cryptographic Failures
    def salt(self):
      return "notebooksalt"

    # FIX: Generate a random salt using Django's implementation.
    # def salt(self):
    # return super().salt()
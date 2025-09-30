
# Async repository prototype (not fully wired). Shows how DIP keeps use-cases unchanged.
class AsyncUserRepository:
    def __init__(self, session):  # expected: AsyncSession
        self.session = session
    # Implement async methods mirroring IUserRepository signature when moving to full async stack.


class AsyncTodoRepository:
    def __init__(self, session):  # expected: AsyncSession
        self.session = session
    # Implement async methods for ITodoRepository when moving to full async stack.

import time


class DebugSession:

    def __init__(self, session_id, code, error_message, analysis):
        self.session_id = session_id
        self.code = code
        self.error_message = error_message
        self.analysis = analysis
        self.hint_level = 0
        self.previous_hints = []
        self.timestamp = time.time()


    def is_expired(self):
        return time.time() - self.timestamp > 1800


    def update_activity(self):
        self.timestamp = time.time()


sessions = {}

def create_session(session_id, code, error_message, analysis):

    cleanup_expired_sessions()
    
    session = DebugSession(session_id, code, error_message, analysis)
    sessions[session_id] = session
    return session


def get_session(session_id):
    return sessions.get(session_id)


def remove_session(session_id):
    sessions.pop(session_id, None)

def cleanup_expired_sessions():
    for session_id, session in list(sessions.items()):
        if session.is_expired():
            remove_session(session_id)
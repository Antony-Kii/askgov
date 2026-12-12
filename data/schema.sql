-- AskGov synthetic enterprise database

CREATE TABLE cmn_location (
    sys_id TEXT PRIMARY KEY NOT NULL,
    name TEXT NOT NULL,
    city TEXT NOT NULL,
    state TEXT NOT NULL
);

CREATE TABLE sys_user (
    sys_id TEXT PRIMARY KEY NOT NULL,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    role TEXT NOT NULL CHECK (
        role IN ('employee', 'hr_admin', 'supervisor')
    ),
    location TEXT NOT NULL,
    active INTEGER NOT NULL CHECK (active IN (0, 1)),
    FOREIGN KEY (location)
        REFERENCES cmn_location(sys_id)
);

CREATE TABLE incident (
    sys_id TEXT PRIMARY KEY NOT NULL,
    number TEXT UNIQUE NOT NULL,
    caller_id TEXT NOT NULL,
    short_description TEXT NOT NULL,
    priority INTEGER NOT NULL CHECK (
        priority BETWEEN 1 AND 5
    ),
    state TEXT NOT NULL CHECK (
        state IN ('new', 'in_progress', 'resolved', 'closed')
    ),
    FOREIGN KEY (caller_id)
        REFERENCES sys_user(sys_id)
);

CREATE TABLE sc_request (
    sys_id TEXT PRIMARY KEY NOT NULL,
    number TEXT UNIQUE NOT NULL,
    requested_for TEXT NOT NULL,
    short_description TEXT NOT NULL,
    request_state TEXT NOT NULL CHECK (
        request_state IN ('pending', 'approved', 'completed')
    ),
    FOREIGN KEY (requested_for)
        REFERENCES sys_user(sys_id)
);

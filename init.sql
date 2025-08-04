CREATE TABLE IF NOT EXISTS logins (
    id SERIAL PRIMARY KEY,
    ip VARCHAR(100),
    city VARCHAR(100),
    country VARCHAR(100),
    timestamp TIMESTAMP
);


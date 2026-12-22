CREATE EXTENSION IF NOT EXISTS "pgcrypto";

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(180) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(30) DEFAULT 'student',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS auth_tokens (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    token VARCHAR(128) UNIQUE NOT NULL,
    expires_at TIMESTAMP WITH TIME ZONE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS survey_responses (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    age_group VARCHAR(32) NOT NULL,
    gender VARCHAR(32) NOT NULL,
    social_media_hours VARCHAR(64) NOT NULL,
    usage_during_study VARCHAR(32) NOT NULL,
    focus_reduction VARCHAR(32) NOT NULL,
    procrastination VARCHAR(32) NOT NULL,
    checking_during_study VARCHAR(32) NOT NULL,
    coursework_distraction VARCHAR(32) NOT NULL,
    time_management_difficulty VARCHAR(32) NOT NULL,
    notification_disruption VARCHAR(32) NOT NULL,
    multitasking VARCHAR(32) NOT NULL,
    time_lost VARCHAR(32) NOT NULL,
    study_delay VARCHAR(32) NOT NULL,
    usage_limitation VARCHAR(32) NOT NULL,
    academic_impact VARCHAR(32) DEFAULT 'Sometimes',
    productivity_without_sm VARCHAR(32) NOT NULL,
    most_used_platform VARCHAR(64) NOT NULL,
    break_frequency VARCHAR(32) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS predictions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    survey_id INTEGER NOT NULL REFERENCES survey_responses(id) ON DELETE CASCADE,
    predicted_label VARCHAR(64) NOT NULL,
    confidence DOUBLE PRECISION NOT NULL,
    probabilities_json JSONB NOT NULL,
    behavioral_indices_json JSONB NOT NULL,
    explanations_json JSONB DEFAULT '{}'::jsonb,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS prediction_history (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    prediction_id INTEGER NOT NULL REFERENCES predictions(id) ON DELETE CASCADE,
    action VARCHAR(50) NOT NULL,
    metadata_json JSONB DEFAULT '{}'::jsonb,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

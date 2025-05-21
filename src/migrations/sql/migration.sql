BEGIN;

CREATE TABLE feedback.alembic_version (
    version_num VARCHAR(32) NOT NULL, 
    CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num)
);

-- Running upgrade  -> 1aef3182264e

CREATE SCHEMA IF NOT EXISTS feedback;

INSERT INTO feedback.alembic_version (version_num) VALUES ('1aef3182264e') RETURNING feedback.alembic_version.version_num;

-- Running upgrade 1aef3182264e -> a1361dd915d8

CREATE TYPE feedback.survey_status AS ENUM ('DRAFT', 'ACTIVE', 'ARCHIVED', 'CUSTOM', 'UNKNOWN');

CREATE TYPE feedback.survey_type AS ENUM ('NPS', 'CSAT', 'CES', 'CUSTOM', 'UNKNOWN');

CREATE TABLE feedback.surveys (
    identifier VARCHAR NOT NULL, 
    user_id VARCHAR NOT NULL, 
    title VARCHAR NOT NULL, 
    status feedback.survey_status, 
    survey_type feedback.survey_type, 
    updated_by VARCHAR, 
    uuid UUID NOT NULL, 
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now(), 
    updated_at TIMESTAMP WITH TIME ZONE, 
    deleted_at TIMESTAMP WITH TIME ZONE, 
    PRIMARY KEY (uuid), 
    UNIQUE (identifier), 
    UNIQUE (title)
);

CREATE INDEX ix_feedback_surveys_created_at ON feedback.surveys (created_at);

CREATE INDEX ix_feedback_surveys_updated_at ON feedback.surveys (updated_at);

CREATE TYPE feedback.question_type AS ENUM ('RATING', 'MULTIPLE_CHOICE', 'OPEN_TEXT', 'UNKNOWN');

CREATE TABLE feedback.questions (
    survey_id VARCHAR NOT NULL, 
    text VARCHAR NOT NULL, 
    type feedback.question_type, 
    "order" INTEGER NOT NULL, 
    is_required BOOLEAN, 
    identifier VARCHAR NOT NULL, 
    updated_by VARCHAR, 
    uuid UUID NOT NULL, 
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now(), 
    updated_at TIMESTAMP WITH TIME ZONE, 
    deleted_at TIMESTAMP WITH TIME ZONE, 
    PRIMARY KEY (uuid), 
    FOREIGN KEY(survey_id) REFERENCES feedback.surveys (identifier), 
    UNIQUE (identifier), 
    CONSTRAINT question_survey_text_type_order_constraint UNIQUE (survey_id, text, type, "order")
);

CREATE INDEX ix_feedback_questions_created_at ON feedback.questions (created_at);

CREATE INDEX ix_feedback_questions_updated_at ON feedback.questions (updated_at);

CREATE TABLE feedback.responses (
    survey_id VARCHAR NOT NULL, 
    user_id VARCHAR NOT NULL, 
    score INTEGER NOT NULL, 
    feedback VARCHAR, 
    identifier VARCHAR NOT NULL, 
    updated_by VARCHAR, 
    uuid UUID NOT NULL, 
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now(), 
    updated_at TIMESTAMP WITH TIME ZONE, 
    deleted_at TIMESTAMP WITH TIME ZONE, 
    PRIMARY KEY (uuid), 
    FOREIGN KEY(survey_id) REFERENCES feedback.surveys (identifier), 
    UNIQUE (identifier), 
    CONSTRAINT response_identifier_user_constraint UNIQUE (identifier, user_id), 
    CONSTRAINT response_user_survey_constraint UNIQUE (user_id, survey_id)
);

CREATE INDEX ix_feedback_responses_created_at ON feedback.responses (created_at);

CREATE INDEX ix_feedback_responses_updated_at ON feedback.responses (updated_at);

CREATE TABLE feedback.question_options (
    question_id VARCHAR NOT NULL, 
    text VARCHAR NOT NULL, 
    value INTEGER NOT NULL, 
    identifier VARCHAR NOT NULL, 
    updated_by VARCHAR, 
    uuid UUID NOT NULL, 
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now(), 
    updated_at TIMESTAMP WITH TIME ZONE, 
    deleted_at TIMESTAMP WITH TIME ZONE, 
    PRIMARY KEY (uuid), 
    FOREIGN KEY(question_id) REFERENCES feedback.questions (identifier), 
    UNIQUE (identifier), 
    CONSTRAINT question_option_question_text_value_constraint UNIQUE (question_id, text, value)
);

CREATE INDEX ix_feedback_question_options_created_at ON feedback.question_options (created_at);

CREATE INDEX ix_feedback_question_options_updated_at ON feedback.question_options (updated_at);

UPDATE feedback.alembic_version SET version_num='a1361dd915d8' WHERE feedback.alembic_version.version_num = '1aef3182264e';

-- Running upgrade a1361dd915d8 -> c8ec7d381419

INSERT INTO
  "feedback".surveys (
    uuid,
    identifier,
    user_id,
    title,
    "status",
    survey_type
  )
VALUES (
  'c7fbbb8b-7a0c-4012-8a1b-06e8fdeb6bab',
  '2wlfFMmnnnz6MnbpUn0kAoS8jQT',
  'system',
  'NPS Score of CarDuka to others', 
  'ACTIVE',
  'NPS'
);

-- create a question for the above question
INSERT INTO
  "feedback".questions (
    identifier,
    uuid,
    survey_id,
    "text",
    "type",
    "order",
    is_required
  )
VALUES (
  '2wll3CinH13yoM5afd7EbMLMyp6',
  'b61ba263-52d8-4067-a98b-d97112deb3d4',
  '2wlfFMmnnnz6MnbpUn0kAoS8jQT', 
  'How likely are you to recommend CarDuka to others?',
  'RATING',
  1,
  true
);

UPDATE feedback.alembic_version SET version_num='c8ec7d381419' WHERE feedback.alembic_version.version_num = 'a1361dd915d8';

-- Running upgrade c8ec7d381419 -> 4a86ba097b0e

ALTER TABLE feedback.responses DROP CONSTRAINT response_user_survey_constraint;

ALTER TABLE feedback.responses DROP CONSTRAINT response_identifier_user_constraint;

ALTER TABLE feedback.responses ALTER COLUMN user_id DROP NOT NULL;

UPDATE feedback.alembic_version SET version_num='4a86ba097b0e' WHERE feedback.alembic_version.version_num = 'c8ec7d381419';

COMMIT;


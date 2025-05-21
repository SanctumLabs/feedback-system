BEGIN;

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

COMMIT;

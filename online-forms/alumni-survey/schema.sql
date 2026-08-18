-- TEHS Alumni Spotlight Survey
-- One row per alumni submission.
-- Required at API layer: english_name, graduation_year. Optional: all others.
-- marketing_consent is optional; if blank/NULL it is treated as "no" (private).

CREATE TABLE IF NOT EXISTS alumni_submissions (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    submitted_at    TEXT    NOT NULL DEFAULT (datetime('now')),
    language        TEXT    NOT NULL DEFAULT 'en',  -- 'en' or 'zh' — which language the alumnus used

    -- Q1: English name (required)
    english_name        TEXT,

    -- Q2: Graduation year, 2014-2023 (required)
    graduation_year     TEXT,

    -- Q3: Universities attended & what you studied. Free text.
    universities        TEXT,

    -- Q4: Accomplishments you are proud of. Free text.
    accomplishments     TEXT,

    -- Q5: Wisdom for future students (a quote). Free text.
    wisdom              TEXT,

    -- Q6: Marketing consent — 'yes' | 'no' | NULL (NULL/empty treated as 'no'/private)
    marketing_consent   TEXT
);

CREATE INDEX IF NOT EXISTS idx_alumni_submissions_submitted_at
    ON alumni_submissions(submitted_at DESC);

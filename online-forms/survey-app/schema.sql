-- AI Coding Class Student Feedback Survey
-- One row per student submission. Completely anonymous.
-- All fields except the auto-timestamp are nullable — students may skip any question.

CREATE TABLE IF NOT EXISTS submissions (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    submitted_at    TEXT    NOT NULL DEFAULT (datetime('now')),
    language        TEXT    NOT NULL DEFAULT 'en',  -- 'en' or 'zh' — which language the student used

    -- Q1: Can you access the class website without a VPN?
    q1_vpn_access   TEXT,  -- 'yes' | 'no' | 'sometimes' | NULL

    -- Q2: Were the quizzes too easy, perfect, too hard?
    q2_quiz_difficulty TEXT, -- 'too_easy' | 'perfect' | 'a_bit_hard' | 'way_too_hard' | NULL

    -- Q3: Class structure (read teaching pages, then build) — what would you change? Free text.
    q3_class_structure TEXT,

    -- Q4: What did you think of the teaching pages? Free text.
    q4_teaching_pages TEXT,

    -- Q5: What did you think of your Trae IDE training? Free text.
    q5_trae_training TEXT,

    -- Q6: More lectures vs. learning by doing?
    q6_lecture_vs_doing TEXT, -- 'more_lectures' | 'more_doing' | 'perfect_balance' | NULL

    -- Q7: Suggestions for Teacher Dan. Free text.
    q7_suggestions_for_dan TEXT
);

CREATE INDEX IF NOT EXISTS idx_submissions_submitted_at
    ON submissions(submitted_at DESC);
CREATE TABLE batches (
    batch_id    SERIAL PRIMARY KEY,
    despatch_no TEXT NOT NULL,
    batch_date  DATE NOT NULL,
    workorder   TEXT,
    project     TEXT NOT NULL,
    UNIQUE (despatch_no, workorder)
);

CREATE TABLE samples (
    sample_id    SERIAL PRIMARY KEY,
    batch_id     INT NOT NULL REFERENCES batches ON DELETE CASCADE,
    sample_code  TEXT NOT NULL,      -- SAMPLEID in the file
    sample_type  TEXT NOT NULL,
    standard_name TEXT,              -- matches standard_values.standard_name
    duplicate_of INT REFERENCES samples,
    UNIQUE (batch_id, sample_code),
    CHECK (sample_type <> 'STD' OR standard_name IS NOT NULL)
);

CREATE TABLE sample_assays (
    assay_id        SERIAL PRIMARY KEY,
    sample_id       INT NOT NULL REFERENCES samples ON DELETE CASCADE,
    analyte         TEXT NOT NULL,
    unit            TEXT NOT NULL,
    value           NUMERIC NOT NULL,
    below_detection BOOLEAN NOT NULL DEFAULT FALSE,
    UNIQUE (sample_id, analyte, unit)
);
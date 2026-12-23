CREATE TABLE standard_values (
    id            SERIAL PRIMARY KEY,
    standard_name TEXT    NOT NULL,
    analyte       TEXT    NOT NULL,
    unit          TEXT    NOT NULL,
    mean          NUMERIC NOT NULL,
    stdev         NUMERIC NOT NULL CHECK (stdev > 0),
    UNIQUE (standard_name, analyte, unit)
);
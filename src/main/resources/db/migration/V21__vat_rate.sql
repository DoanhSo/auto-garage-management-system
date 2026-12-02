-- VAT rate (percent) in force when an estimate line or an invoice was created. NULL marks documents
-- created before tax was computed from one rate; their stored tax amounts are kept as they are.
ALTER TABLE estimate_items ADD COLUMN tax_rate DECIMAL(5,2) NULL AFTER tax_amount;
ALTER TABLE invoices ADD COLUMN tax_rate DECIMAL(5,2) NULL AFTER tax_amount;

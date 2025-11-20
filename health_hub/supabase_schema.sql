-- Supabase Schema for Medicine Store

-- 1. Medicines Table
CREATE TABLE IF NOT EXISTS medicines (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    description TEXT,
    stock INTEGER DEFAULT 0,
    category VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 2. Carts Table (with RLS)
CREATE TABLE IF NOT EXISTS carts (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    medicine_id UUID NOT NULL REFERENCES medicines(id) ON DELETE CASCADE,
    quantity INTEGER NOT NULL DEFAULT 1,
    price DECIMAL(10, 2) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(user_id, medicine_id)
);

-- Enable Row Level Security
ALTER TABLE carts ENABLE ROW LEVEL SECURITY;

-- RLS Policies for carts table
-- Users can only see their own cart items
CREATE POLICY "Users can view own cart items"
    ON carts FOR SELECT
    USING (auth.uid() = user_id);

-- Users can insert their own cart items
CREATE POLICY "Users can insert own cart items"
    ON carts FOR INSERT
    WITH CHECK (auth.uid() = user_id);

-- Users can update their own cart items
CREATE POLICY "Users can update own cart items"
    ON carts FOR UPDATE
    USING (auth.uid() = user_id);

-- Users can delete their own cart items
CREATE POLICY "Users can delete own cart items"
    ON carts FOR DELETE
    USING (auth.uid() = user_id);

-- Medicines table is public (read-only for all)
ALTER TABLE medicines ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Anyone can view medicines"
    ON medicines FOR SELECT
    TO public
    USING (true);

-- Sample data
INSERT INTO medicines (name, price, description, stock, category) VALUES
    ('Paracetamol 500mg', 25.00, 'Pain reliever and fever reducer', 100, 'Pain Relief'),
    ('Amoxicillin 250mg', 150.00, 'Antibiotic for bacterial infections', 50, 'Antibiotics'),
    ('Cetirizine 10mg', 45.00, 'Antihistamine for allergies', 75, 'Allergy'),
    ('Omeprazole 20mg', 80.00, 'Reduces stomach acid', 60, 'Digestive'),
    ('Vitamin D3 1000IU', 120.00, 'Vitamin D supplement', 90, 'Vitamins');

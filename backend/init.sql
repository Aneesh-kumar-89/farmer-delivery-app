-- Initialize database with default data
-- This script runs when the PostgreSQL container starts

-- Create database if it doesn't exist
SELECT 'CREATE DATABASE farmer_delivery_db'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'farmer_delivery_db')\gexec

-- Connect to the database
\c farmer_delivery_db;

-- Create default admin user (password: admin123)
-- Note: This will be created by the application, but we can prepare the database

-- Insert default product categories
INSERT INTO product_categories (name, description, is_active, created_at) VALUES
('Vegetables', 'Fresh vegetables from local farms', true, NOW()),
('Fruits', 'Seasonal fresh fruits', true, NOW()),
('Herbs', 'Fresh herbs and spices', true, NOW()),
('Grains', 'Organic grains and cereals', true, NOW()),
('Dairy', 'Farm fresh dairy products', true, NOW()),
('Meat', 'Fresh meat and poultry', true, NOW())
ON CONFLICT (name) DO NOTHING;

-- Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_users_role ON users(role);
CREATE INDEX IF NOT EXISTS idx_products_farmer_id ON products(farmer_id);
CREATE INDEX IF NOT EXISTS idx_products_category_id ON products(category_id);
CREATE INDEX IF NOT EXISTS idx_products_available ON products(is_available);
CREATE INDEX IF NOT EXISTS idx_orders_customer_id ON orders(customer_id);
CREATE INDEX IF NOT EXISTS idx_orders_status ON orders(status);
CREATE INDEX IF NOT EXISTS idx_deliveries_agent_id ON deliveries(delivery_agent_id);
CREATE INDEX IF NOT EXISTS idx_deliveries_status ON deliveries(status);

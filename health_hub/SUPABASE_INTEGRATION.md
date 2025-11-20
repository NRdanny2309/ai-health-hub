# Supabase Integration Guide - Medicine Store

## Overview

This guide explains how to integrate the Medicine Store with Supabase for real-time data management and user authentication.

---

## Setup Steps

### 1. Create Supabase Project

1. Go to [supabase.com](https://supabase.com)
2. Create a new project
3. Note your **Project URL** and **anon public key**

### 2. Run Database Schema

1. In Supabase Dashboard, go to **SQL Editor**
2. Copy and paste the contents of `supabase_schema.sql`
3. Click **Run** to create tables and policies

### 3. Configure Frontend

Update `static/js/supabase-config.js` with your credentials:

```javascript
const SUPABASE_URL = 'https://your-project.supabase.co';
const SUPABASE_ANON_KEY = 'your-anon-key-here';
```

---

## File Structure

```
health_hub/
├── static/
│   └── js/
│       ├── supabase-config.js      # Supabase initialization
│       └── medicine-store.js        # Medicine store functions
├── templates/
│   └── medicine_store_supabase.html # Supabase-powered UI
└── supabase_schema.sql              # Database schema
```

---

## Key Functions

### fetchMedicines()

Fetches all medicines from Supabase:

```javascript
const medicines = await fetchMedicines();
// Returns: [{ id, name, price, description, ... }]
```

### addToCart(item)

Adds item to user's cart with RLS:

```javascript
await addToCart({ 
    id: medicine.id, 
    name: medicine.name, 
    price: medicine.price 
});
```

---

## Database Schema

### medicines Table

| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| name | VARCHAR(255) | Medicine name |
| price | DECIMAL(10,2) | Price |
| description | TEXT | Description |
| stock | INTEGER | Available stock |
| category | VARCHAR(100) | Category |

### carts Table (with RLS)

| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| user_id | UUID | User reference (FK) |
| medicine_id | UUID | Medicine reference (FK) |
| quantity | INTEGER | Quantity |
| price | DECIMAL(10,2) | Price at time of add |

---

## Row Level Security (RLS)

### Policies Applied

**Carts Table:**
- Users can only view their own cart items
- Users can only insert/update/delete their own items
- Enforced via `auth.uid() = user_id`

**Medicines Table:**
- Public read access
- No write access for regular users

---

## Usage Example

```html
<!-- Include Supabase -->
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>

<!-- Include custom scripts -->
<script src="/static/js/supabase-config.js"></script>
<script src="/static/js/medicine-store.js"></script>

<script>
// Fetch and display medicines
async function loadMedicines() {
    const medicines = await fetchMedicines();
    medicines.forEach(medicine => {
        // Display medicine
    });
}

// Add to cart
async function handleAddToCart(medicine) {
    await addToCart(medicine);
    alert('Added to cart!');
}
</script>
```

---

## Testing

### Test fetchMedicines()

```javascript
// Open browser console on medicine store page
const medicines = await fetchMedicines();
console.log(medicines);
```

### Test addToCart()

```javascript
// Must be logged in
await addToCart({ 
    id: 'medicine-uuid', 
    name: 'Test Medicine', 
    price: 100 
});
```

---

## Security Features

1. **Row Level Security (RLS)** - Users can only access their own cart
2. **Authentication Required** - Must be logged in to add to cart
3. **Server-side Validation** - Supabase validates all operations
4. **HTTPS Only** - All API calls encrypted

---

## Error Handling

```javascript
try {
    const medicines = await fetchMedicines();
} catch (error) {
    console.error('Error:', error);
    // Show user-friendly error message
}
```

---

## Next Steps

1. **Authentication**: Integrate Supabase Auth with Django
2. **Real-time Updates**: Use Supabase subscriptions
3. **Advanced Features**: 
   - Search and filtering
   - Pagination
   - Stock management
   - Order processing

---

## Troubleshooting

### Medicines not loading?
- Check Supabase URL and key in `supabase-config.js`
- Verify RLS policies allow public read on medicines
- Check browser console for errors

### Can't add to cart?
- Ensure user is authenticated
- Check RLS policies on carts table
- Verify user_id matches session.user.id

---

## Resources

- [Supabase Documentation](https://supabase.com/docs)
- [Supabase JS Client](https://supabase.com/docs/reference/javascript)
- [Row Level Security](https://supabase.com/docs/guides/auth/row-level-security)

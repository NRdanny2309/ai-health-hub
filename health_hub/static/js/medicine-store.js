// Medicine Store - Supabase Integration

/**
 * Fetch all medicines from Supabase
 */
async function fetchMedicines() {
    try {
        const { data, error } = await supabase
            .from('medicines')
            .select('*')
            .order('name', { ascending: true });
        
        if (error) throw error;
        
        return data;
    } catch (error) {
        console.error('Error fetching medicines:', error);
        throw error;
    }
}

/**
 * Add item to cart
 * @param {Object} item - Medicine item to add
 */
async function addToCart(item) {
    try {
        // Get current session
        const session = await getCurrentSession();
        
        if (!session) {
            alert('Please login to add items to cart');
            window.location.href = '/auth/login/';
            return;
        }
        
        const userId = session.user.id;
        
        // Check if item already exists in cart
        const { data: existing, error: checkError } = await supabase
            .from('carts')
            .select('*')
            .eq('user_id', userId)
            .eq('medicine_id', item.id)
            .single();
        
        if (existing) {
            // Update quantity
            const { data, error } = await supabase
                .from('carts')
                .update({ 
                    quantity: existing.quantity + 1,
                    updated_at: new Date().toISOString()
                })
                .eq('id', existing.id)
                .select();
            
            if (error) throw error;
        } else {
            // Insert new cart item
            const { data, error } = await supabase
                .from('carts')
                .insert([{
                    user_id: userId,
                    medicine_id: item.id,
                    quantity: 1,
                    price: item.price
                }])
                .select();
            
            if (error) throw error;
        }
        
        return true;
    } catch (error) {
        console.error('Error adding to cart:', error);
        throw error;
    }
}

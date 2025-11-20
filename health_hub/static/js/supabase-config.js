// Supabase Configuration
// Replace with your actual Supabase URL and anon key
const SUPABASE_URL = 'YOUR_SUPABASE_URL';
const SUPABASE_ANON_KEY = 'YOUR_SUPABASE_ANON_KEY';

// Initialize Supabase client
const supabase = window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);

// Get current session
async function getCurrentSession() {
    const { data: { session } } = await supabase.auth.getSession();
    return session;
}

// Check if user is authenticated
async function isAuthenticated() {
    const session = await getCurrentSession();
    return session !== null;
}

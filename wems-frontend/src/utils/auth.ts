// Authentication utility functions
export interface UserRole {
  ADMIN: 'admin';
  MADRASA: 'madrasa';
}

// Define route access control
export const ROUTE_ACCESS = {
  // Admin-only routes
  ADMIN_ONLY: [
    'AdminDashboard'
  ],
  
  // Madrasa-only routes (blocked for admin users)
  MADRASA_ONLY: [
    'Dashboard',
    '/markaz/MarkazList', 
    'markazApply',
    'markazChange', 
    'marhalaChange',
    'markazSetup',
    'confirmation',
    'registrationOverview',
    'registrationLists',
    'oldStudentList', 
    'registraionCard',
    'restore',
    'payment',
    'AddUserForm'
  ],
  
  // Public routes (no authentication required)
  PUBLIC: [
    'Welcome',
    'Signin', 
    'Signup',
    'MadrashaCheck',
    '404 Error'
  ]
};

// Helper function to decode JWT token
export function parseJwt(token: string) {
  try {
    const base64Url = token.split('.')[1];
    const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
    const jsonPayload = decodeURIComponent(
      atob(base64)
        .split('')
        .map(function (c) {
          return '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2);
        })
        .join('')
    );
    return JSON.parse(jsonPayload);
  } catch {
    return null;
  }
}

// Helper function to check if token is expired
export function isTokenExpired(token: string): boolean {
  const decoded = parseJwt(token);
  if (!decoded) return true;
  const currentTime = Date.now() / 1000;
  return decoded.exp < currentTime;
}

// Helper function to get user type from token
export function getUserTypeFromToken(token: string): string | null {
  const decoded = parseJwt(token);
  return decoded?.user_type || null;
}

// Check if route requires authentication
export function requiresAuth(routeName: string | symbol | null | undefined): boolean {
  const name = String(routeName || '');
  return !ROUTE_ACCESS.PUBLIC.includes(name);
}

// Check if admin user is trying to access madrasa-only route
export function isAdminAccessingMadrasaRoute(routeName: string | symbol | null | undefined, userType: string): boolean {
  const name = String(routeName || '');
  return ROUTE_ACCESS.MADRASA_ONLY.includes(name) && userType === 'admin';
}

// Check if non-admin user is trying to access admin-only route  
export function isNonAdminAccessingAdminRoute(routeName: string | symbol | null | undefined, userType: string): boolean {
  const name = String(routeName || '');
  return ROUTE_ACCESS.ADMIN_ONLY.includes(name) && userType !== 'admin';
}

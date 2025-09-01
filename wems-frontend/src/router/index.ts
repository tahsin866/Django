import { createRouter, createWebHistory } from 'vue-router'
import {
  isTokenExpired,
  getUserTypeFromToken,
  requiresAuth,
  isAdminAccessingMadrasaRoute,
  isNonAdminAccessingAdminRoute
} from '@/utils/auth'

// ---- Route Definitions ----
const routes = [
  // Public Routes
  {
    path: '/',
    name: 'Welcome',
    component: () => import('@/Pages/WelcomePage.vue'),
    meta: { title: 'Welcome' },
  },
  {
    path: '/signin',
    name: 'Signin',
    component: () => import('@/views/Auth/Signin.vue'),
    meta: { title: 'Signin' },
  },
  {
    path: '/signup',
    name: 'Signup',
    component: () => import('@/views/Auth/Signup.vue'),
    meta: { title: 'Signup' },
  },
  {
    path: '/error-404',
    name: '404 Error',
    component: () => import('@/views/Errors/FourZeroFour.vue'),
    meta: { title: '404 Error' },
  },

  // Admin Routes
  {
    path: '/AdminDashboard',
    name: 'AdminDashboard',
    component: () => import('@/views/Pages/Admin/dashboard/AdminDashboard.vue'),
    meta: { title: 'AdminDashboard' },
  },

  // User Dashboard
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: () => import('@/views/Ecommerce.vue'),
    meta: { title: 'Dashboard' },
  },

  // Markaz Management
  {
    path: '/markaz/MarkazList',
    name: 'MarkazList',
    component: () => import('@/views/Pages/markaz/MarkazList.vue'),
    meta: { title: 'MarkazList' },
  },
  {
    path: '/markazApply',
    name: 'MarkazApply',
    component: () => import('@/views/Pages/markaz/markazApply.vue'),
    meta: { title: 'MarkazApply' },
  },
  {
    path: '/markazChange',
    name: 'MarkazChange',
    component: () => import('@/views/Pages/markaz/markazChange.vue'),
    meta: { title: 'MarkazChange' },
  },
  {
    path: '/markaz/change/form',
    name: 'MarkazChangeForm',
    component: () => import('@/views/Pages/markaz/markazChangeForm.vue'),
    meta: { title: 'MarkazChangeForm' },
  },
  {
    path: '/markazSetup',
    name: 'MarkazSetup',
    component: () => import('@/views/Pages/markaz/markazSetup.vue'),
    meta: { title: 'MarkazSetup' },
  },
  {
    path: '/confirmation',
    name: 'Confirmation',
    component: () => import('@/views/Pages/markaz/confirmation.vue'),
    meta: { title: 'Confirmation' },
  },
  {
    path: '/marhalaChange',
    name: 'MarhalaChange',
    component: () => import('@/views/Pages/markaz/marhalaChange.vue'),
    meta: { title: 'MarhalaChange' },
  },

  // Registration
  {
    path: '/student/registration/overview',
    name: 'StudentRegistrationOverview',
    component: () => import('@/views/Pages/registraion/registrationOverview.vue'),
    meta: { title: 'Student Registration Overview' },
  },
  {
    path: '/registrationList',
    name: 'RegistrationList',
    component: () => import('@/views/Pages/registraion/registrationList.vue'),
    meta: { title: 'Registration List' },
  },
  {
    path: '/oldStudentList',
    name: 'OldStudentList',
    component: () => import('@/views/Pages/registraion/oldStudentList.vue'),
    meta: { title: 'Old Student List' },
  },
  {
    path: '/student/old/verify',
    name: 'VerifyOldStudents',
    component: () => import('@/views/Pages/registraion/verifyOldStudents.vue'),
    meta: { title: 'Verify Old Students' },
  },
  {
    path: '/student/old/registration/form',
    name: 'OldStudentReg',
    component: () => import('@/views/Pages/registraion/oldStudentReg.vue'),
    meta: { title: 'Old Student Registration' },
  },
  {
    path: '/registraionCard',
    name: 'RegistrationCard',
    component: () => import('@/views/Pages/registraion/registraionCard.vue'),
    meta: { title: 'Registration Card' },
  },
  {
    path: '/registrationTable',
    name: 'RegistrationTable',
    component: () => import('@/views/Pages/registraion/registrationTable.vue'),
    meta: { title: 'Registration Table' },
  },
  {
    path: '/restore',
    name: 'Restore',
    component: () => import('@/views/Pages/registraion/restore.vue'),
    meta: { title: 'Restore' },
  },
  {
    path: '/payment',
    name: 'Payment',
    component: () => import('@/views/Pages/registraion/payment.vue'),
    meta: { title: 'Payment' },
  },

  // Other/Extra
  {
    path: '/add-user',
    name: 'AddUserForm',
    component: () => import('@/Pages/AddUserForm.vue'),
    meta: { title: 'AddUserForm' },
  },
  {
    path: '/MadrashaCheck',
    name: 'MadrashaCheck',
    component: () => import('@/views/Auth/MadrashaCheck.vue'),
    meta: { title: 'MadrashaCheck' },
  },
  {
    path: '/subject/list',
    name: 'SubjectList',
    component: () => import('@/views/Pages/subject/subject.vue'),
    meta: { title: 'Subject' },
  },

    // এডমিন রাউ্টস

  {
    path: '/Marhals/setups',
    name: '/Marhals/setups',
    component: () => import('@/views/Pages/Admin/setup/marhala/MarhalaSetup.vue'),
    meta: { title: 'MarhalaSetup' },
  },
{
    path: '/subject/setups',
    name: '/subject/setups',
    component: () => import('@/views/Pages/Admin/setup/marhala/MarhalaSubjectInfo.vue'),
    meta: { title: 'MarhalaSubjectInfo' },
  },
]

// ---- Router ----
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  scrollBehavior(to, from, savedPosition) {
    return savedPosition || { left: 0, top: 0 }
  },
  routes,
})

export default router

// ---- Navigation Guard ----
router.beforeEach(async (to, from, next) => {
  document.title = `${to.meta.title} | মাদরাসা পেনেল`

  const token = localStorage.getItem('token');
  const routeName = String(to.name || '');

  // Auth required and missing token
  if (requiresAuth(routeName) && !token) {
    console.log(`Authentication required for ${routeName}, redirecting to signin`);
    next({ name: 'Signin' });
    return;
  }

  // Token exists - validate/role check
  if (token) {
    // Expired token
    if (isTokenExpired(token)) {
      console.log('Token expired, clearing localStorage and redirecting to signin');
      localStorage.removeItem('token');
      localStorage.removeItem('user_type');
      localStorage.removeItem('user_id');
      next({ name: 'Signin' });
      return;
    }

    // Role-based access control
    const userType = getUserTypeFromToken(token);
    console.log(`Current user type: ${userType}, accessing route: ${routeName}`);

    if (requiresAuth(routeName)) {
      // Block non-admin users from admin routes
      if (isNonAdminAccessingAdminRoute(routeName, userType || '')) {
        console.log(`❌ Access denied: Non-admin user (${userType}) trying to access admin route ${routeName}`);
        next({ name: 'Dashboard' });
        return;
      }
      // Block admin users from madrasa-only routes
      if (isAdminAccessingMadrasaRoute(routeName, userType || '')) {
        console.log(`❌ Access denied: Admin user trying to access madrasa-only route ${routeName}`);
        next({ name: 'AdminDashboard' });
        return;
      }
      // Auto-redirect authenticated users accessing signin page
      if (routeName === 'Signin') {
        if (userType === 'admin') {
          console.log('✅ Auto-redirecting authenticated admin to AdminDashboard');
          next({ name: 'AdminDashboard' });
          return;
        } else if (userType === 'madrasa') {
          console.log('✅ Auto-redirecting authenticated madrasa user to Dashboard');
          next({ name: 'Dashboard' });
          return;
        }
      }
    }
  }

  console.log(`✅ Access granted to ${routeName}`);
  next();
});

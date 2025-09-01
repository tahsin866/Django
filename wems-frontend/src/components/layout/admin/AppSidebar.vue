<template>
  <aside style="font-family: 'SolaimanLipi', sans-serif;" :class="[
    'fixed mt-16 flex flex-col lg:mt-0 top-0 px-0 left-0 bg-[#18222e] text-[#e0e6ed] h-screen transition-all duration-300 ease-in-out z-99999 border-none shadow-none',
    {
      'lg:w-[280px]': isExpanded || isMobileOpen || isHovered,
      'lg:w-[70px]': !isExpanded && !isHovered,
      'translate-x-0 w-[280px]': isMobileOpen,
      '-translate-x-full': !isMobileOpen,
      'lg:translate-x-0': true,
    },
  ]" @mouseenter="!isExpanded && setHovered(true)" @mouseleave="setHovered(false)">
    <!-- Header -->
    <div :class="[
      'py-5 px-4 bg-gradient-to-r from-emerald-600/80 to-emerald-800/80 border-b border-emerald-900/30',
      !isExpanded && !isHovered ? 'lg:px-3' : 'px-4',
    ]">
      <div v-if="isExpanded || isHovered || isMobileOpen" class="flex items-center">
        <h1 class="text-base font-semibold text-emerald-50 text-xl text-center tracking-wide">
          এক্সাম মেনেজমেন্ট সিস্টেম
        </h1>
      </div>
      <div v-else class="flex justify-center">
        <div class="w-8 h-8 bg-emerald-600 rounded-lg flex items-center justify-center">
          <span class="text-white text-sm font-semibold">E</span>
        </div>
      </div>
    </div>

    <!-- Navigation -->
    <div
      class="flex-1 overflow-y-auto bg-[#18222e] custom-scrollbar">
      <nav class="px-0 py-2">
        <div class="space-y-1">
          <div v-for="(item, index) in menuItems" :key="item.label">
            <!-- Submenu Items -->
            <div v-if="item.items">
              <button @click="toggleSubmenu(index)" :class="[
                'w-full flex items-center text-left px-5 py-2 text-xl font-medium rounded transition-all duration-150',
                {
                  'bg-emerald-50/10 text-emerald-400 border-l-4 border-emerald-400': isSubmenuOpen(index),
                  'text-[#e0e6ed] hover:bg-[#223049] hover:text-emerald-400 border-l-4 border-transparent': !isSubmenuOpen(index),
                },
                !isExpanded && !isHovered ? 'justify-center' : '',
              ]">
                <span class="flex-shrink-0 w-5 h-5">
                  <component :is="item.icon" class="w-full h-full" />
                </span>
                <span v-if="isExpanded || isHovered || isMobileOpen" class="ml-3 flex-1">
                  {{ item.label }}
                </span>
                <ChevronDownIcon v-if="isExpanded || isHovered || isMobileOpen" :class="[
                  'ml-2 w-4 h-4 transition-transform duration-200',
                  { 'rotate-180': isSubmenuOpen(index) },
                ]" />
              </button>

              <!-- Submenu -->
              <transition @enter="startTransition" @after-enter="endTransition" @before-leave="startTransition"
                @after-leave="endTransition">
                <div v-show="isSubmenuOpen(index) && (isExpanded || isHovered || isMobileOpen)" class="bg-[#1d2737] rounded-md ml-3 my-1 py-1">
                  <button v-for="subItem in item.items" :key="subItem.label" @click="router.push(subItem.href)" :class="[
                    'flex items-center w-full px-5 py-2 text-xl rounded transition-all duration-150',
                    {
                      'bg-emerald-50/10 text-emerald-400': isActive(subItem.href),
                      'text-[#e0e6ed] hover:bg-[#223049] hover:text-emerald-400': !isActive(subItem.href),
                    },
                  ]">
                    <span class="flex-shrink-0 w-4 h-4 mr-3">
                      <component :is="subItem.icon" class="w-full h-full" />
                    </span>
                    <span class="flex-1 text-left">{{ subItem.label }}</span>
                  </button>
                </div>
              </transition>
            </div>

            <!-- Direct Link Items -->
            <button v-else-if="item.href" @click="router.push(item.href)" :class="[
              'w-full flex items-center px-5 py-2 text-xl font-medium rounded transition-all duration-150',
              {
                'bg-emerald-50/10 text-emerald-400 border-l-4 border-emerald-400': isActive(item.href),
                'text-[#e0e6ed] hover:bg-[#223049] hover:text-emerald-400 border-l-4 border-transparent': !isActive(item.href),
              },
              !isExpanded && !isHovered ? 'justify-center' : '',
            ]">
              <span class="flex-shrink-0 w-5 h-5">
                <component :is="item.icon" class="w-full h-full" />
              </span>
              <span v-if="isExpanded || isHovered || isMobileOpen" class="ml-3">
                {{ item.label }}
              </span>
            </button>
          </div>
        </div>
      </nav>
    </div>
  </aside>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useSidebar } from '@/composables/useSidebar'

// Import all icons you need individually
import {
  HomeIcon,          // Dashboard
  SettingsIcon,      // Setup & Settings
  BarChartIcon,      // Stats, Payment, Performance
  BoxCubeIcon,       // Bill, Madrasa, Markaz
  UserGroupIcon,     // Teams, Groups, Inclusion
  CalenderIcon,      // Routine, Attendance
  UserCircleIcon,    // Admin, Supervisor, Profile
  DocsIcon,          // Documents, Registration, Khata
  ChevronDownIcon,   // Dropdown arrow
  ListIcon,          // List
  TaskIcon,          // Task/Training
  RefreshIcon,       // Refresh/Change
  SendIcon,          // Apply/Send
  DraftIcon,         // Draft
  TrashIcon,         // Delete/Cancel
  FolderIcon,        // Folder/Subject
  SupportIcon,       // Support/Help
  SchoolIcon         // School/Help
} from '@/icons'

const router = useRouter()
const { isExpanded, isMobileOpen, isHovered, setHovered } = useSidebar()

const openSubmenu = ref<string | null>(null)

// ---- Menu Items with related icons ----
const menuItems = computed(() => [
  {
    label: 'ই এম ড্যাশবোর্ড',
    href: '/AdminDashboard',
    icon: HomeIcon,
  },
  {
    label: 'সেটাপ সংক্রান্ত',
    key: 'setup',
    icon: SettingsIcon,
    items: [
      { label: 'মারহালা সেটাপ', href: '/Marhals/setups', icon: ListIcon },
      { label: 'বিষয় সেটাপ', href: '/subject/setups', icon: FolderIcon },
      { label: 'কেন্দ্রীয় পরীক্ষা সেটাপ', href: '/student-reg-card', icon: DocsIcon },
      { label: 'ব্যবহারকারী সেটাপ', href: '/student-reg-draft-soft-delete', icon: UserGroupIcon },
      { label: 'নির্দেশনা', href: '/student-reg-payment', icon: BarChartIcon }
    ]
  },
  {
    label: 'এডমিন গ্রুপ',
    key: 'adminGroup',
    icon: UserGroupIcon,
    items: [
      { label: 'গ্রুপ সেটাপ', href: '/madrasha-list', icon: ListIcon },
      { label: 'কাজ বন্টন', href: '/students-registration-list', icon: TaskIcon },
      { label: 'কাজের তদারকি', href: '/student-reg-card', icon: UserCircleIcon },
      { label: 'এডমিন পারফমেন্স', href: '/student-reg-draft-soft-delete', icon: BarChartIcon },
      { label: 'নির্দেশনা', href: '/student-reg-payment', icon: SupportIcon }
    ]
  },
  {
    label: 'ভাতা ও বিল',
    key: 'bill',
    icon: BoxCubeIcon,
    items: [
      { label: 'নেগরান ভাতা', href: '/madrasha-list', icon: UserCircleIcon },
      { label: 'মুমতাহিন ভাতা', href: '/students-registration-list', icon: UserCircleIcon },
      { label: 'মাদরাসা এডমিন', href: '/student-reg-card', icon: UserCircleIcon },
      { label: 'মারকায এডমিন ভাতা', href: '/student-reg-draft-soft-delete', icon: UserCircleIcon },
      { label: 'জোনাল ভাতা', href: '/student-reg-payment', icon: UserGroupIcon }
    ]
  },
  {
    label: 'মাদরাসা সংক্রান্ত',
    key: 'madrasa',
    icon: SchoolIcon,
    items: [
      { label: 'মাদরাসা তালিকা', href: '/madrasha-list', icon: ListIcon },
      { label: 'বিবিধ', href: '/students-registration-list', icon: FolderIcon },
      { label: 'মাদরাসা এডমিন', href: '/student-reg-card', icon: UserCircleIcon },
      { label: 'ড্রাফ্ট/সফ্ট ডিলিট', href: '/student-reg-draft-soft-delete', icon: TrashIcon },
      { label: 'পেমেন্ট', href: '/student-reg-payment', icon: BarChartIcon }
    ]
  },
  {
    label: 'মারকায সংক্রান্ত',
    key: 'markaz',
    icon: BoxCubeIcon,
    items: [
      { label: 'মারকায আবেদন তালিকা', href: '/markaz-setup', icon: SendIcon },
      { label: 'প্রস্তাবিত মারকায', href: '/soft-delete-draft-list', icon: DraftIcon },
      { label: 'মারকায তালিকা', href: '/all-markaz-list', icon: ListIcon },
      { label: 'মারকায পরিবর্তনের আবেদন', href: '/markaz-change-apply-list', icon: RefreshIcon },
      { label: 'মারকায এডমিন', href: '/stu-payment', icon: UserCircleIcon },
      { label: 'মারকায এডমিন ট্রেনিং', href: '/stu-payment', icon: TaskIcon },
      { label: 'মারকায গ্রুপ', href: '/stu-payment', icon: UserGroupIcon }
    ]
  },
  {
    label: 'পরীক্ষার রুটিন',
    key: 'examRoutine',
    icon: CalenderIcon,
    items: [
      { label: 'পরীক্ষার রুটিন গ্রুপ', href: '/negran-mumtahin', icon: UserGroupIcon },
      { label: 'পরীক্ষার রুটিন', href: '/mumtahin-list', icon: CalenderIcon },
      { label: 'মৌখিক পরীক্ষার মুমতাহিন', href: '/negran-apoint-list', icon: UserCircleIcon }
    ]
  },
  {
    label: 'হাজিরা সংক্রান্ত',
    key: 'attendance',
    icon: CalenderIcon,
    items: [
      { label: 'স্টাফ হাজিরা', href: '/negran-mumtahin', icon: UserGroupIcon },
      { label: 'নেগরান হাজিরা', href: '/negran-mumtahin', icon: UserCircleIcon },
      { label: 'শিক্ষার্থী হাজিরা', href: '/mumtahin-list', icon: UserGroupIcon },
      { label: 'নিরিক্ষক হাজিরা', href: '/mumtahin-list', icon: UserGroupIcon },
      { label: 'লেবার হাজিরা', href: '/negran-apoint-list', icon: UserGroupIcon },
    ]
  },
  {
    label: 'নিবন্ধন সংক্রান্ত',
    key: 'registration',
    icon: DocsIcon,
    items: [
      { label: 'মাদরাসার তালিকা', href: '/madrasha-list', icon: ListIcon },
      { label: 'নিবন্ধন তালিকা', href: '/nibondon-markaz-list', icon: DocsIcon },
      { label: 'বাতিলকৃত নিবন্ধন তালিকা', href: '/abandon-stu-list', icon: TrashIcon },
      { label: 'পেমেন্ট তালিকা', href: '/student-list', icon: BarChartIcon },
      { label: 'বোর্ড ফেরত তালিকা', href: '/student-list', icon: BarChartIcon },
      { label: 'সফ্ট ডিলিট/ড্রাফ্ট তালিকা', href: '/student-list', icon: DraftIcon }
    ]
  },
  {
    label: 'অন্তর্ভুক্তি সংক্রান্ত',
    key: 'inclusion',
    icon: UserGroupIcon,
    items: [
      { label: 'অন্তর্ভুক্তি তালিকা', href: '/inclusion-list', icon: ListIcon },
      { label: 'রোল জেনারেট', href: '/inclusion-list', icon: TaskIcon },
      { label: 'প্রবেশপত্র তৈরি', href: '/inclusion-list', icon: DocsIcon },
      { label: 'পেমেন্ট', href: '/inclusion-list', icon: BarChartIcon },
      { label: 'বাতিলকৃত নিবন্ধন তালিকা', href: '/inclusion-list', icon: TrashIcon },
      { label: 'অন্তর্ভুক্তি তালিকা', href: '/inclusion-list', icon: ListIcon },
    ]
  },
  {
    label: 'খাতা ও লুজ',
    key: 'khataLoose',
    icon: DocsIcon,
    items: [
      { label: 'খাতা ও লুজ সেটাপ', href: '/khata-loose-setup', icon: SettingsIcon },
      { label: 'খাতা ও লুজ জেনারেট', href: '/khata-loose-setup', icon: TaskIcon },
      { label: 'খাত ও লুজের হিসাব', href: '/khata-loose-setup', icon: BarChartIcon },
      { label: 'অন্যান্য', href: '/khata-loose-setup', icon: FolderIcon },
    ]
  },
  {
    label: 'নেগরান সংক্রান্ত',
    key: 'negran',
    icon: UserCircleIcon,
    items: [
      { label: 'আবেদন তালিকা', href: '/negran-application-list', icon: ListIcon },
      { label: 'প্রস্তাবিত তালিকা', href: '/negran-application-list', icon: DraftIcon },
      { label: 'নেগরান তালিকা', href: '/negran-application-list', icon: UserGroupIcon },
      { label: 'নেগরান এডমিন', href: '/negran-application-list', icon: UserCircleIcon },
      { label: 'নেগরান ট্রেনিং', href: '/negran-application-list', icon: TaskIcon },
      { label: 'নেগরান সেটাপ', href: '/negran-application-list', icon: SettingsIcon },
      { label: 'নেগরান পরিবর্তন', href: '/negran-application-list', icon: RefreshIcon },
    ]
  },
  {
    label: 'মুমতাহিন সংক্রান্ত',
    key: 'mumtahin',
    icon: UserCircleIcon,
    items: [
      { label: 'আবেদন তালিকা', href: '/mumtahin-application-list', icon: ListIcon },
      { label: 'প্রস্তাবিত তালিকা', href: '/mumtahin-application-list', icon: DraftIcon },
      { label: 'মুমতাহিন তালিকা', href: '/mumtahin-application-list', icon: UserGroupIcon },
      { label: 'দারসিয়াত মুমতাহিন', href: '/mumtahin-application-list', icon: DocsIcon },
      { label: 'হিফজ মুমতাহিন নির্বাচন', href: '/mumtahin-application-list', icon: TaskIcon },
      { label: 'মুমতাহিন ট্রেনিং', href: '/mumtahin-application-list', icon: TaskIcon },
    ]
  },
  {
    label: 'জোন সংক্রান্ত',
    key: 'zone',
    icon: BoxCubeIcon,
    items: [
      { label: 'জোন সেটাপ', href: '/mumtahin-application-list', icon: SettingsIcon },
      { label: 'জোন তালিকা', href: '/mumtahin-application-list', icon: ListIcon },
      { label: 'জোনাল নির্বাচন', href: '/mumtahin-application-list', icon: TaskIcon },
      { label: 'সাব-জোন সেটাপ', href: '/mumtahin-application-list', icon: SettingsIcon },
      { label: 'জোনওয়ারী মারকায সেটাপ', href: '/mumtahin-application-list', icon: SettingsIcon },
      { label: 'জোন ট্রাকিং', href: '/mumtahin-application-list', icon: BarChartIcon },
      { label: 'যানবাহন সেটিং', href: '/mumtahin-application-list', icon: SettingsIcon },
      { label: 'জোন মনিটরিং', href: '/mumtahin-application-list', icon: SupportIcon },
    ]
  },
  {
    label: 'পেকেজিং',
    key: 'packaging',
    icon: DocsIcon,
    items: [
      { label: 'খাতা পেকেজিং', href: '/mumtahin-application-list', icon: FolderIcon },
      { label: 'লুস পেকেজিং', href: '/mumtahin-application-list', icon: FolderIcon },
      { label: 'পেকেজিং তালিকা', href: '/mumtahin-application-list', icon: ListIcon },
      { label: 'পেকেজ ট্রাকিং', href: '/mumtahin-application-list', icon: BarChartIcon },
      { label: 'হিফজ মুমতাহিন নির্বাচন', href: '/mumtahin-application-list', icon: TaskIcon },
      { label: 'মুমতাহিন ট্রেনিং', href: '/mumtahin-application-list', icon: TaskIcon },
    ]
  },
  {
    label: 'ফলাফল সংক্রান্ত',
    key: 'result',
    icon: BarChartIcon,
    items: [
      { label: 'ফলাফল কন্ডিশন', href: '/mumtahin-application-list', icon: TaskIcon },
      { label: 'মেধা কন্ডিশন', href: '/mumtahin-application-list', icon: TaskIcon },
      { label: 'পরিদর্শন ফর্মুলা', href: '/mumtahin-application-list', icon: DocsIcon },
      { label: 'নিরিক্ষণ ফর্মুলা', href: '/mumtahin-application-list', icon: DocsIcon },
      { label: 'দারসিয়াত ফলাফল', href: '/mumtahin-application-list', icon: DocsIcon },
      { label: 'হিফজ ফলাফল', href: '/mumtahin-application-list', icon: DocsIcon },
      { label: 'ফলাফল সংশোধন', href: '/mumtahin-application-list', icon: RefreshIcon },
      { label: 'ফলাফল পুনঃনিরীক্ষণ', href: '/mumtahin-application-list', icon: RefreshIcon },
      { label: 'সমন্বয় নিরিক্ষণ', href: '/mumtahin-application-list', icon: SupportIcon },
      { label: 'নাম্বার বাড়ানো কমানো', href: '/mumtahin-application-list', icon: TaskIcon },
    ]
  },
  {
    label: 'যোগযোগ',
    key: 'communication',
    icon: SupportIcon,
    items: [
      { label: 'মেসেজিং', href: '/mumtahin-application-list', icon: SendIcon },
      { label: 'নোটিফিকেশন', href: '/mumtahin-application-list', icon: DocsIcon },
      { label: 'নোটিফিকেশন সেটিংস', href: '/mumtahin-application-list', icon: SettingsIcon },
      { label: 'টিকিট রাইজিং', href: '/mumtahin-application-list', icon: TaskIcon },
      { label: 'সাপোর্ট', href: '/mumtahin-application-list', icon: SupportIcon },
      { label: 'নোটিস', href: '/mumtahin-application-list', icon: DocsIcon },
    ]
  },
  {
    label: 'রিপোর্টস',
    key: 'reports',
    icon: BarChartIcon,
    items: [
      { label: 'মেসেজিং', href: '/mumtahin-application-list', icon: SendIcon },
      { label: 'নোটিফিকেশন', href: '/mumtahin-application-list', icon: DocsIcon },
      { label: 'নোটিফিকেশন সেটিংস', href: '/mumtahin-application-list', icon: SettingsIcon },
      { label: 'টিকিট রাইজিং', href: '/mumtahin-application-list', icon: TaskIcon },
      { label: 'সাপোর্ট', href: '/mumtahin-application-list', icon: SupportIcon },
      { label: 'নোটিস', href: '/mumtahin-application-list', icon: DocsIcon },
    ]
  },
])

const isActive = (href: string) => window.location.pathname === href

const toggleSubmenu = (groupIndex: string | number) => {
  const currentKey = `${groupIndex}`
  openSubmenu.value = openSubmenu.value === currentKey ? null : currentKey
}

import type { Component } from 'vue';
interface SubMenuItem {
  label: string;
  href: string;
  icon: Component;
}

const isSubmenuOpen = (groupIndex: string | number) => {
  const key = `${groupIndex}`
  const index = typeof groupIndex === 'number' ? groupIndex : Number(groupIndex)
  return (
    openSubmenu.value === key ||
    (
      Array.isArray(menuItems.value[index]?.items) &&
      menuItems.value[index].items.some((subItem: SubMenuItem) => isActive(subItem.href))
    )
  )
}

const endTransition = (el: Element, done?: () => void) => {
  (el as HTMLElement).style.height = "";
  if (done) done();
}

const startTransition = (el: Element, done?: () => void) => {
  (el as HTMLElement).style.height = "auto";
  if (done) done();
}
</script>

<style scoped>
.custom-scrollbar {
  scrollbar-width: thin;
  scrollbar-color: #3ba97b #18222e;
  max-height: 100%;
}
.custom-scrollbar::-webkit-scrollbar {
  width: 7px;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: #3ba97b;
  border-radius: 8px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: #18222e;
  border-radius: 8px;
}
</style>

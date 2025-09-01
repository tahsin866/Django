<template>
  <AdminLayout>
    <div class=" font-[SolaimanLipi]">
      <div class="bg-white dark:bg-slate-800 rounded-lg  dark:border-slate-700 p-6">
        <div class="mb-4">
          <h2 class="text-xl  font-semibold text-slate-800 dark:text-slate-100">মারহালা বিষয় সারসংক্ষেপ</h2>
          <p class="text-md text-slate-500 dark:text-slate-300">মারহালা অনুযায়ী মোট বিষয় ও ছাত্র-ছাত্রী বিভাজন</p>
        </div>

        <div class="overflow-x-auto text-xl">
          <table class="min-w-full divide-y divide-gray-200 dark:divide-slate-700">
            <thead class="bg-gray-50 dark:bg-slate-900">
              <tr>
                <th class="px-4 py-3 text-left  font-medium text-slate-700 dark:text-slate-300">মারহালা নাম</th>
                <th class="px-6 py-3 text-center  font-medium text-slate-700 dark:text-slate-300">মোট বিষয়</th>
                <th class="px-6 py-3 text-center  font-medium text-slate-700 dark:text-slate-300">পুরুষ</th>
                <th class="px-6 py-3 text-center  font-medium text-slate-700 dark:text-slate-300">মহিলা</th>
                <th class="px-6 py-3 text-center  font-medium text-slate-700 dark:text-slate-300">উত্তর</th>
                <th class="px-6 py-3 text-center  font-medium text-slate-700 dark:text-slate-300">অ্যাকশন</th>
              </tr>
            </thead>

            <tbody class="bg-white dark:bg-slate-800 divide-y divide-gray-100 dark:divide-slate-700 text-xl">
              <tr v-for="row in displayedRows" :key="row.id" class="hover:bg-gray-50 dark:hover:bg-slate-700/50">
                <td class="px-4 py-4  text-slate-800 dark:text-slate-100">
                  {{ row.name }}
                </td>

                <td class="px-6 py-4 text-center  font-semibold text-slate-800 dark:text-slate-100">
                  {{ formatNumber(row.totalSubjects) }}
                </td>

                <td class="px-6 py-4 text-center  text-slate-700 dark:text-slate-200">
                  {{ formatNumber(row.male) }}
                </td>

                <td class="px-6 py-4 text-center  text-slate-700 dark:text-slate-200">
                  {{ formatNumber(row.female) }}
                </td>

                <td class="px-6 py-4 text-center  text-slate-700 dark:text-slate-200">
                  {{ formatNumber(row.uttor) }}
                </td>

                <td class="px-6 py-4 text-center">
                  <!-- action button styled like screenshot -->
                  <button
                    @click="onSetup(row)"
                    type="button"
                    class="inline-flex items-center px-4 py-2 bg-slate-800 text-white rounded-md shadow-sm hover:bg-slate-900 dark:bg-slate-700 dark:hover:bg-slate-600"
                  >
                    বিষয় সেটাপ করুন
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- optional: summary / pagination placeholder -->
        <div class="mt-4 flex items-center justify-between text-sm text-slate-500 dark:text-slate-400">
          <div>মোট মারহালা: <span class="font-semibold text-slate-700 dark:text-slate-100">{{ rows.length }}</span></div>
          <div v-if="rows.length > displayedRows.length" class="text-right">
            <button @click="showAll = !showAll" class="text-blue-600 dark:text-blue-400 underline">
              {{ showAll ? 'সংকীর্ণ করুন' : 'সব দেখুন' }}
            </button>
          </div>
        </div>
      </div>
    </div>
  </AdminLayout>
</template>

<script setup lang="ts">
import { computed, defineEmits, defineProps, ref } from 'vue';
import AdminLayout from '@/components/layout/AdminLayout.vue';

interface Row {
  id: number | string;
  name: string;
  totalSubjects: number;
  male: number;
  female: number;
  uttor: number;
}

const props = defineProps<{
  data?: Row[]; // optional prop so parent can pass real data
}>();

const emit = defineEmits<{
  (e: 'setup', row: Row): void;
}>();

// mock data to match the screenshot layout when prop not supplied
const defaultRows = [
  { id: 1, name: 'ফজীলত', totalSubjects: 11, male: 4, female: 4, uttor: 3 },
  { id: 2, name: 'সানাবিয়া উলীয়া', totalSubjects: 10, male: 1, female: 2, uttor: 7 },
  { id: 3, name: 'সানাবিয়া', totalSubjects: 8, male: 8, female: 0, uttor: 0 },
  { id: 4, name: 'মুলতাওয়াসিতা', totalSubjects: 9, male: 1, female: 0, uttor: 8 },
  { id: 5, name: 'ইবতিদাইয়া', totalSubjects: 9, male: 2, female: 1, uttor: 6 },
  { id: 6, name: 'তাহফিজুল কুরআন', totalSubjects: 3, male: 0, female: 0, uttor: 3 },
  { id: 7, name: 'ইলমুত তাজবিদ ওয়াল কিরাআত', totalSubjects: 4, male: 0, female: 0, uttor: 4 }
] as Row[];

// rows reactive source - prefer prop data if provided
const rows = ref<Row[]>(props.data && props.data.length ? props.data : defaultRows);

const showAll = ref<boolean>(false);

// computed slice to mimic screenshot that may show limited rows
const displayedRows = computed(() => {
  return showAll.value ? rows.value : rows.value.slice(0, rows.value.length);
});

// formatting helper (Bangla locale)
function formatNumber(n: number) {
  try {
    return new Intl.NumberFormat('bn-BD').format(n);
  } catch {
    return String(n);
  }
}

function onSetup(row: Row) {
  // emit event to parent so parent can navigate / open modal
  emit('setup', row);
}
</script>

<style scoped>
/* minor visual tweaks to better match screenshot spacing */
table th {
  border-bottom: 1px solid rgba(15,23,42,0.06);
}
table td {
  vertical-align: middle;
}
</style>

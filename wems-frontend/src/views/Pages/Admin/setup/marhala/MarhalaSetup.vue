<template>
<AdminLayout>
    <div

    style="font-family: 'SolaimanLipi', sans-serif;"

    class="p-6 bg-gray-50 min-h-screen flex flex-col gap-8">
    <!-- Card -->
    <div class="bg-white rounded-sm shadow px-6 py-6">
      <div class="flex justify-between items-center mb-4">
        <div class="flex items-center gap-2">
          <i class="fas fa-layer-group text-xl text-gray-700"></i>
          <h2 class="font-bold text-lg">মারহালা ব্যবস্থাপনা</h2>
          <span class="text-sm text-gray-400">সব মারহালার তথ্য এবং বিষয় ভিত্তিক বিশ্লেষণ</span>
        </div>
        <div class="flex gap-4 items-center">
          <div class="flex flex-col items-center">
            <span class="text-2xl font-bold text-gray-700">7</span>
            <span class="text-xl text-gray-400">মোট মারহালা</span>
          </div>
          <div class="flex flex-col items-center">
            <span class="text-2xl font-bold text-gray-700">54</span>
            <span class="text-xl text-gray-400">মোট বিষয়</span>
          </div>
          <button class="bg-emerald-600 text-white px-4 py-2 rounded font-semibold hover:bg-emerald-700 transition">
            <i class="fas fa-plus mr-1"></i> নতুন মারহালা যোগ করুন
          </button>
        </div>
      </div>
      <!-- Table -->
      <div class="overflow-x-auto">
        <table class="min-w-full border-collapse">
          <thead>
            <tr class="bg-gray-100 text-gray-600 text-sm">
              <th class="text-left px-4 py-2 font-semibold">মারহালা নাম</th>
              <th class="text-center px-4 py-2 font-semibold">বিষয়</th>
              <th class="text-center px-4 py-2 font-semibold">পুরুষ</th>
              <th class="text-center px-4 py-2 font-semibold">নারী</th>
              <th class="text-center px-4 py-2 font-semibold">উচ্চ</th>
              <th class="text-center px-4 py-2 font-semibold">অ্যাকশন</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="marhala in marhalas" :key="marhala.id" class="border-b hover:bg-gray-50">
              <td class="flex items-center gap-3 px-4 py-2">
                <i class="fas fa-layer-group text-gray-500"></i>
                <div>
                  <div class="font-semibold text-gray-700">{{ marhala.name }}</div>
                  <div class="text-xl text-gray-400">ID: {{ marhala.id }}</div>
                </div>
              </td>
              <td class="text-center px-4 py-2 font-bold text-gray-700">{{ marhala.subjects }}</td>
              <td class="text-center px-4 py-2">{{ marhala.male }}</td>
              <td class="text-center px-4 py-2">{{ marhala.female }}</td>
              <td class="text-center px-4 py-2">{{ marhala.high }}</td>
              <td class="px-4 py-2 flex gap-2 justify-center">
                <button class="bg-emerald-600 text-white px-3 py-1 rounded text-xl font-bold hover:bg-emerald-700 transition flex items-center gap-1">
                  <i class="fas fa-eye"></i> বিস্তারিত
                </button>
                <button class="bg-gray-100 text-gray-600 px-3 py-1 rounded text-xl font-bold hover:bg-gray-200 transition flex items-center gap-1">
                  <i class="fas fa-edit"></i> সম্পাদনা
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Visualization Section -->
    <div class="bg-white rounded-sm shadow px-6 py-6">
      <h3 class="font-bold text-md mb-4 flex gap-2 items-center">
        <i class="fas fa-chart-bar"></i> বিষয় ভিত্তিক বিশ্লেষণ/ডিস্ট্রিবিউশন
      </h3>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div v-for="item in visualizeData" :key="item.name" class="bg-gray-50 rounded-lg p-4">
          <div class="font-semibold text-gray-700 mb-2 flex gap-2 items-center">
            <i class="fas fa-layer-group"></i>
            {{ item.name }} <span class="ml-auto text-xl text-gray-500">{{ item.total }} বিষয়</span>
          </div>
          <div class="h-3 flex rounded overflow-hidden bg-gray-200 mb-3">
            <div
              class="bg-gray-600"
              :style="{ width: ((item.male / item.total) * 100) + '%' }"
              :title="`পুরুষ: ${item.male}`"
            ></div>
            <div
              class="bg-gray-400"
              :style="{ width: ((item.female / item.total) * 100) + '%' }"
              :title="`নারী: ${item.female}`"
            ></div>
            <div
              class="bg-gray-300"
              :style="{ width: ((item.high / item.total) * 100) + '%' }"
              :title="`উচ্চ: ${item.high}`"
            ></div>
          </div>
          <div class="flex justify-between text-xl text-gray-500">
            <span>পুরুষ: {{ item.male }}</span>
            <span>নারী: {{ item.female }}</span>
            <span>উচ্চ: {{ item.high }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</AdminLayout>
</template>

<script setup lang="ts">
import AdminLayout from '@/components/layout/admin/AdminLayout.vue'
import { ref } from 'vue'

type Marhala = {
  id: string
  name: string
  subjects: number
  male: number
  female: number
  high: number
}

const marhalas = ref<Marhala[]>([
  { id: '10:9', name: 'নূরানী', subjects: 11, male: 4, female: 4, high: 3 },
  { id: '10:10', name: 'সানাভিয়্য উলিয়া', subjects: 10, male: 1, female: 2, high: 7 },
  { id: '10:11', name: 'সানাভিয়া', subjects: 8, male: 8, female: 0, high: 0 },
  { id: '10:12', name: 'মুতাওয়াসসিত', subjects: 9, male: 1, female: 8, high: 0 },
  { id: '10:14', name: 'ইনফিরাদ', subjects: 9, male: 2, female: 1, high: 6 },
  { id: '10:15', name: 'আলিমিয়্য কুদ্দাম', subjects: 3, male: 0, female: 0, high: 3 },
  { id: '10:16', name: 'ইমামত ইমামিয়্য এবং কিরাআত', subjects: 4, male: 0, female: 0, high: 4 },
])

type VisualizeItem = {
  name: string
  total: number
  male: number
  female: number
  high: number
}

const visualizeData = ref<VisualizeItem[]>([
  { name: 'নূরানী', total: 11, male: 4, female: 4, high: 3 },
  { name: 'সানাভিয়্য উলিয়া', total: 10, male: 1, female: 2, high: 7 },
  { name: 'সানাভিয়া', total: 8, male: 8, female: 0, high: 0 },
  { name: 'মুতাওয়াসসিত', total: 9, male: 1, female: 8, high: 0 },
  { name: 'ইনফিরাদ', total: 9, male: 2, female: 1, high: 6 },
  { name: 'আলিমিয়্য কুদ্দাম', total: 3, male: 0, female: 0, high: 3 },
  { name: 'ইমামত ইমামিয়্য এবং কিরাআত', total: 4, male: 0, female: 0, high: 4 },
])
</script>

<style scoped>
body {
  background: #f7fafc;
}
</style>

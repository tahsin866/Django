<template>
  <AdminLayout>
    <div class="font-[SolaimanLipi] min-h-screen bg-gray-50 dark:bg-slate-950 transition-colors duration-300">
      <!-- Header + Controls -->
      <MarkazHeader
        :examName="examName"
        :searchQuery="searchQuery"
        @update:searchQuery="val => (searchQuery = val)"
        @refresh="fetchAgreements"
        @create="onCreate"
      />

      <div class="mx-auto px-6 lg:px-8 py-8 space-y-8">
        <StatsCards :stats="stats" />

        <div class="bg-white rounded-md shadow-md border overflow-hidden dark:bg-slate-900">
          <!-- Loading / Empty / Table states managed inside table component -->
          <AgreementTable
            :loading="loading"
            :agreements="agreements"
            :filtered="filteredAgreements"
            @view="onView"
            @edit="onEdit"
            @delete="onRequestDelete"
            @submit="onRequestSubmit"
          />

          <!-- pagination area (could be moved into AgreementTable if preferred) -->
        </div>

        <!-- Details panel below the table (inline, not modal) -->
        <AgreementDetailsPanel
          v-if="selectedAgreement"
          :agreement="selectedAgreement"
          @close="selectedAgreement = null"
        />

        <!-- Confirm dialogs -->
        <ConfirmDialog
          v-model:visible="showDeleteModal"
          title="আবেদন মুছে ফেলুন"
          description="আপনি কি নিশ্চিত যে এই আবেদনটি স্থায়ীভাবে মুছে ফেলতে চান? এই কাজটি অপরিবর্তনীয়!"
          confirmLabel="মুছে ফেলুন"
          cancelLabel="বাতিল করুন"
          @confirm="confirmDelete"
        />

        <ConfirmDialog
          v-model:visible="showSubmitModal"
          title="বোর্ডে দাখিল করুন"
          description="আপনি কি নিশ্চিত যে এই আবেদনটি চূড়ান্তভাবে বোর্ডে দাখিল করতে চান? দাখিলের পর পরিবর্তন করা যাবে না।"
          confirmLabel="দাখিল করুন"
          cancelLabel="বাতিল করুন"
          @confirm="confirmSubmit"
        />

        <Toast position="top-right" />
      </div>
    </div>
  </AdminLayout>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue';
import AdminLayout from '@/components/layout/AdminLayout.vue';
import MarkazHeader from '@/views/Pages/markaz/components/MarkazHeader.vue';
import StatsCards from '@/views/Pages/markaz/components/StatsCards.vue';
import AgreementTable from '@/views/Pages/markaz/components/AgreementTable.vue';
import AgreementDetailsPanel from '@/views/Pages/markaz/components/AgreementDetailsPanel.vue';
import ConfirmDialog from '@/views/Pages/markaz/components/ConfirmDialog.vue';
import Toast from 'primevue/toast';
import { useToast } from 'primevue/usetoast';
// Update the path below to match the actual location of useAgreements.ts or .js
import { useAgreements } from '@/views/Pages/markaz/composable/useAgreements';
// If the file is not in 'components', adjust the path accordingly, e.g.:
// import { useAgreements } from '@/views/Pages/markaz/useAgreements';
// or
// import { useAgreements } from '@/composables/useAgreements';

// composable provides reactive data + actions
const { agreements, loading, stats, fetchAgreements, deleteAgreementById, submitAgreementById, examName } = useAgreements();

const toast = useToast();

// local UI state
const searchQuery = ref('');
// Define the Agreement type based on your data structure
type Agreement = {
  id: number;
  application_date: string;
  markaz_type: string;
  main_madrasa: string;
  associated_madrasas: string[];
  exam_name: string;
  main_total_students: number;
  associated_total_students: number;
  status: string;
};

const selectedAgreement = ref<Agreement | null>(null);
const showDeleteModal = ref(false);
const showSubmitModal = ref(false);
const pendingDeleteId = ref<number | null>(null);
const pendingSubmitId = ref<number | null>(null);

// derived filtered list (simple client-side filtering)
const filteredAgreements = computed(() => {
  if (!searchQuery.value) return agreements.value;
  const q = searchQuery.value.toLowerCase();
  return agreements.value.filter(
    a =>
      a.main_madrasa.toLowerCase().includes(q) ||
      a.exam_name.toLowerCase().includes(q) ||
      (a.markaz_type && a.markaz_type.toLowerCase().includes(q))
  );
});

// handlers passed to child components
function onView(agreement: Agreement) {
  selectedAgreement.value = agreement;
}

function onEdit(agreement: Agreement) {
  // navigate to edit page
  // if you use named routes, replace with router.push({ name: 'MarkazEdit', params: { id: agreement.id } })
  window.location.href = `/markaz/edit/${agreement.id}`;
}

function onRequestDelete(agreement: Agreement) {
  pendingDeleteId.value = agreement.id;
  showDeleteModal.value = true;
}

function confirmDelete() {
  if (!pendingDeleteId.value) return;
  deleteAgreementById(pendingDeleteId.value);
  toast.add({ severity: 'success', summary: 'মুছে ফেলা হয়েছে', detail: 'আবেদন সফলভাবে মুছে ফেলা হয়েছে', life: 3000 });
  showDeleteModal.value = false;
  pendingDeleteId.value = null;
  // if details panel was open for the deleted item, close it
  if (selectedAgreement.value?.id === pendingDeleteId.value) selectedAgreement.value = null;
}

function onRequestSubmit(agreement: Agreement) {
  pendingSubmitId.value = agreement.id;
  showSubmitModal.value = true;
}

function confirmSubmit() {
  if (!pendingSubmitId.value) return;
  submitAgreementById(pendingSubmitId.value);
  toast.add({ severity: 'info', summary: 'দাখিল', detail: 'আবেদন বোর্ডে দাখিল হয়েছে!', life: 3000 });
  showSubmitModal.value = false;
  pendingSubmitId.value = null;
}

function onCreate() {
  // navigate to create form
  window.location.href = '/markazApply';
}
</script>

<style scoped>
/* Parent level styles kept minimal - children control their own layout */
</style>

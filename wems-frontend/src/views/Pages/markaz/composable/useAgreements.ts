import { ref } from 'vue';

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

const agreements = ref<Agreement[]>([]);
const loading = ref<boolean>(true);
const stats = ref({
  total: 0,
  pending: 0,
  submitted: 0,
  processing: 0,
  approved: 0,
  rejected: 0
});
const examName = ref<string>('উদাহরণ পরীক্ষা ২০২৫ (ফেক ডেটা)');

export function useAgreements() {
  // mock fetch
  async function fetchAgreements() {
    loading.value = true;
    await new Promise(r => setTimeout(r, 300));
    const mock: Agreement[] = [
      {
        id: 1,
        application_date: '2025-08-06',
        markaz_type: 'প্রধান',
        main_madrasa: 'মাদরাসা আল-হুদা',
        associated_madrasas: ['মাদরাসা ফারুকিয়া', 'মাদরাসা ইসলামিয়া'],
        exam_name: 'বার্ষিক পরীক্ষা',
        main_total_students: 120,
        associated_total_students: 80,
        status: 'pending'
      },
      {
        id: 2,
        application_date: '2025-08-01',
        markaz_type: 'সহযোগী',
        main_madrasa: 'মাদরাসা নূরানী',
        associated_madrasas: [],
        exam_name: 'ফাইনাল পরীক্ষা',
        main_total_students: 75,
        associated_total_students: 0,
        status: 'approved'
      }
    ];
    agreements.value = mock;
    stats.value = {
      total: mock.length,
      pending: mock.filter(m => m.status === 'pending').length,
      submitted: mock.filter(m => m.status === 'submitted').length,
      processing: mock.filter(m => m.status === 'processing').length,
      approved: mock.filter(m => m.status === 'approved').length,
      rejected: mock.filter(m => m.status === 'rejected').length
    };
    loading.value = false;
  }

  function deleteAgreementById(id: number) {
    agreements.value = agreements.value.filter(a => a.id !== id);
    stats.value.total = agreements.value.length;
    stats.value.pending = agreements.value.filter(m => m.status === 'pending').length;
  }

  function submitAgreementById(id: number) {
    const a = agreements.value.find(x => x.id === id);
    if (a) a.status = 'submitted';
    stats.value.submitted = agreements.value.filter(m => m.status === 'submitted').length;
  }

  // initial load
  fetchAgreements();

  return {
    agreements,
    loading,
    stats,
    examName,
    fetchAgreements,
    deleteAgreementById,
    submitAgreementById
  };
}

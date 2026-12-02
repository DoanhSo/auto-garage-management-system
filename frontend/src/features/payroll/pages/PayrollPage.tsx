import { useAuth } from '../../../app/providers/AuthProvider';
import { PageHeader } from '../../../shared/components/ui';
import { MyPayslipsTable } from '../components/MyPayslipsTable';
import { PayrollManagerView } from '../components/PayrollManagerView';

export function PayrollPage() {
  const { user } = useAuth();
  const manager = user?.role === 'ADMIN' || user?.role === 'RECEPTIONIST';
  return manager ? <PayrollManagerView canApprove={user?.role === 'ADMIN'} /> : <MyPayslipsView />;
}

function MyPayslipsView() {
  return (
    <div className="page">
      <PageHeader title="Phiếu lương của tôi" />
      <MyPayslipsTable />
    </div>
  );
}

import { useCallback, useMemo, useState } from 'react';
import { Eye, Info, RefreshCw } from 'lucide-react';
import type { ColumnDef } from '@tanstack/react-table';
import { useAuth } from '../../../app/providers/AuthProvider';
import { Button, Loading, PageHeader, QueryError, TableSkeleton } from '../../../shared/components/ui';
import { DataTable, Pagination } from '../../../shared/components/DataTable';
import { useUiPolicy } from '../../../shared/config/policy';
import { useDebouncedValue } from '../../../shared/hooks/useDebouncedValue';
import { useMediaQuery } from '../../../shared/hooks/useMediaQuery';
import { useTableSearchParams } from '../../../shared/hooks/useTableSearchParams';
import { formatDateTime } from '../../../shared/utils/format';
import type { UiPolicy } from '../../../shared/types/contracts';
import type { RepairOrder, RepairOrderStatus } from '../types/repairTypes';
import { useRepairOrdersQuery } from '../hooks/useRepair';
import { RepairOrderCards, RepairOrderStatusBadge } from '../components/RepairOrderCards';
import { REPAIR_STATUS_LABELS, RepairOrderFilters } from '../components/RepairOrderFilters';
import { RepairOrderDetailModal } from '../components/RepairOrderDetailModal';
import { WorkshopBayGrid } from '../components/WorkshopBayGrid';
import { VehicleLabel } from '../components/VehicleLabel';

const sortFields = ['id', 'orderCode', 'receivedAt', 'status', 'createdAt'];
type ViewMode = 'list' | 'bays';

function ReadyRepairOrders({ policy }: { policy: UiPolicy }) {
  const { user } = useAuth();
  const isCustomer = user?.role === 'CUSTOMER';
  const compact = useMediaQuery('(max-width: 640px)');
  const table = useTableSearchParams(policy);
  const [selectedOrderId, setSelectedOrderId] = useState<string | null>(null);

  const view: ViewMode = !isCustomer && table.params.get('view') === 'bays' ? 'bays' : 'list';
  const keyword = table.params.get('keyword')?.slice(0, 254) ?? '';
  const debounced = useDebouncedValue(keyword);
  const rawStatus = table.params.get('status');
  const status =
    rawStatus && rawStatus in REPAIR_STATUS_LABELS ? (rawStatus as RepairOrderStatus) : undefined;
  const sortBy = sortFields.includes(table.params.get('sortBy') ?? '')
    ? table.params.get('sortBy')!
    : 'createdAt';
  const sortDir = table.params.get('sortDir') === 'asc' ? 'asc' : 'desc';

  const orders = useRepairOrdersQuery({
    keyword: debounced.trim() || undefined,
    status,
    page: table.page,
    size: table.size,
    sortBy,
    sortDir,
  });

  const openDetail = useCallback((order: RepairOrder) => setSelectedOrderId(order.id), []);

  const columns = useMemo<ColumnDef<RepairOrder>[]>(
    () => [
      {
        accessorKey: 'orderCode',
        header: 'Mã lệnh',
        cell: ({ row }) => <span className="code-cell">{row.original.orderCode}</span>,
      },
      {
        accessorKey: 'vehicleId',
        header: 'Phương tiện',
        cell: ({ row }) => <VehicleLabel vehicleId={row.original.vehicleId} />,
      },
      {
        accessorKey: 'customerComplaint',
        header: 'Triệu chứng',
        cell: ({ row }) => (
          <span className="email-cell">{row.original.customerComplaint || 'Chưa ghi nhận'}</span>
        ),
      },
      {
        accessorKey: 'odometerIn',
        header: 'Số km vào',
        meta: { align: 'right' },
        cell: ({ row }) => (
          <span className="nowrap">{row.original.odometerIn.toLocaleString('vi-VN')} km</span>
        ),
      },
      {
        accessorKey: 'status',
        header: 'Trạng thái',
        cell: ({ row }) => <RepairOrderStatusBadge status={row.original.status} />,
      },
      {
        accessorKey: 'receivedAt',
        header: 'Nhận xe lúc',
        cell: ({ row }) => (
          <span className="muted nowrap">{formatDateTime(row.original.receivedAt)}</span>
        ),
      },
      {
        id: 'actions',
        header: 'Thao tác',
        cell: ({ row }) => (
          <div className="row-actions">
            <Button
              variant="ghost"
              aria-label={`Xem lệnh sửa chữa ${row.original.orderCode}`}
              onClick={() => openDetail(row.original)}
            >
              <Eye size={16} />
              <span>Chi tiết</span>
            </Button>
          </div>
        ),
      },
    ],
    [openDetail],
  );

  const isFiltering = Boolean(keyword.trim() || status);
  const ready = keyword === debounced;
  return (
    <>
      <PageHeader
        title={isCustomer ? 'Tiến độ sửa xe' : 'Lệnh sửa chữa'}
        actions={
          <Button
            variant="secondary"
            disabled={orders.isFetching}
            onClick={() => {
              void orders.refetch();
            }}
          >
            <RefreshCw size={16} />
            Làm mới
          </Button>
        }
      />
      <div className="info-strip">
        <Info size={18} />
        <span>
          {isCustomer
            ? 'Mở chi tiết phiếu để xem chẩn đoán, duyệt hoặc từ chối từng hạng mục báo giá.'
            : 'Lệnh sửa chữa được tạo khi tiếp nhận xe. Mở chi tiết để chẩn đoán, lập báo giá, phân công và bàn giao.'}
        </span>
      </div>
      <section className="panel table-panel">
        {!isCustomer && (
          <div className="tabs" role="group" aria-label="Chế độ hiển thị">
            <button
              type="button"
              aria-pressed={view === 'list'}
              onClick={() => table.update({ view: undefined })}
            >
              Danh sách lệnh
            </button>
            <button
              type="button"
              aria-pressed={view === 'bays'}
              onClick={() => table.update({ view: 'bays' })}
            >
              Sơ đồ khoang xưởng
            </button>
          </div>
        )}
        <RepairOrderFilters
          keyword={keyword}
          status={status}
          sortBy={sortBy}
          sortDir={sortDir}
          onChange={table.update}
        />
        {orders.isPending || (!orders.data && !ready) ? (
          <TableSkeleton
            columns={columns.length}
            rows={6}
            label="Đang tải danh sách lệnh sửa chữa…"
          />
        ) : orders.error ? (
          <QueryError
            error={orders.error}
            retry={() => {
              void orders.refetch();
            }}
          />
        ) : view === 'bays' ? (
          <WorkshopBayGrid orders={orders.data.content} onOpenDetail={openDetail} />
        ) : (
          <>
            {compact ? (
              <RepairOrderCards orders={orders.data.content} onOpenDetail={openDetail} />
            ) : (
              <DataTable
                caption="Danh sách lệnh sửa chữa"
                columns={columns}
                data={orders.data.content}
                busy={orders.isFetching || !ready}
                hideOnMobile={['customerComplaint', 'receivedAt']}
                emptyTitle={
                  isFiltering ? 'Không tìm thấy lệnh sửa chữa phù hợp' : 'Chưa có lệnh sửa chữa nào'
                }
                emptyDescription={
                  isFiltering
                    ? 'Thử xóa bộ lọc hoặc đổi từ khóa tìm kiếm.'
                    : 'Lệnh sửa chữa sẽ được tạo tự động khi lễ tân tiếp nhận xe vào xưởng.'
                }
              />
            )}
            <Pagination
              page={table.page}
              size={table.size}
              data={orders.data}
              policy={policy}
              disabled={orders.isFetching}
              onChange={(page, size) => table.update({ page, size })}
            />
          </>
        )}
      </section>
      <RepairOrderDetailModal
        orderId={selectedOrderId}
        open={!!selectedOrderId}
        onClose={() => setSelectedOrderId(null)}
      />
    </>
  );
}

export function RepairOrdersPage() {
  const policy = useUiPolicy();
  return policy.isPending ? (
    <Loading label="Đang tải chính sách hệ thống…" />
  ) : policy.error ? (
    <QueryError
      error={policy.error}
      retry={() => {
        void policy.refetch();
      }}
    />
  ) : (
    <ReadyRepairOrders policy={policy.data} />
  );
}

import { useCallback, useMemo, useRef, useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import {
  AlertTriangle,
  Edit2,
  Package,
  Plus,
  RotateCcw,
  Search,
  SlidersHorizontal,
  Trash2,
  X,
} from 'lucide-react';
import type { ColumnDef } from '@tanstack/react-table';
import { useToast } from '../../../app/providers/ToastProvider';
import { useAuth } from '../../../app/providers/AuthProvider';
import { WAREHOUSE_ROLES } from '../../../app/access';
import {
  Badge,
  Button,
  ConfirmDialog,
  Field,
  Modal,
  PageHeader,
  StatusBadge,
  QueryError,
  TableSkeleton,
} from '../../../shared/components/ui';
import { DataTable } from '../../../shared/components/DataTable';
import { useMediaQuery } from '../../../shared/hooks/useMediaQuery';
import { useDebouncedValue } from '../../../shared/hooks/useDebouncedValue';
import { errorMessage } from '../../../shared/api/errors';
import {
  usePartsQuery,
  useLowStockPartsQuery,
  useSuppliersQuery,
  useCreatePartMutation,
  useUpdatePartMutation,
  useActivatePartMutation,
  useDeactivatePartMutation,
} from '../hooks/useInventory';
import type { Part, PartCreateInput, PartUpdateInput } from '../types/inventory';

const sortOptions = [
  ['id:desc', 'Mã phụ tùng · Mới nhất'],
  ['id:asc', 'Mã phụ tùng · Cũ nhất'],
  ['partName:asc', 'Tên phụ tùng · A → Z'],
  ['partName:desc', 'Tên phụ tùng · Z → A'],
  ['stockQuantity:asc', 'Tồn kho · Thấp nhất trước'],
  ['stockQuantity:desc', 'Tồn kho · Cao nhất trước'],
  ['sellingPrice:desc', 'Giá bán · Cao → Thấp'],
  ['sellingPrice:asc', 'Giá bán · Thấp → Cao'],
];

export function PartsPage() {
  const compact = useMediaQuery('(max-width: 640px)');
  const notify = useToast();
  const { user } = useAuth();
  const canManage = !!user && WAREHOUSE_ROLES.includes(user.role);
  const isAdmin = user?.role === 'ADMIN';
  const [searchParams, setSearchParams] = useSearchParams();

  const query = searchParams.get('q') ?? '';
  const debouncedQuery = useDebouncedValue(query);
  const supplierId = searchParams.get('supplier') ?? '';
  const onlyLowStock = searchParams.get('lowStock') === '1';
  const [active, setActive] = useState<boolean | undefined>(undefined);
  const rawSort = searchParams.get('sort');
  const validSort = sortOptions.some(([val]) => val === rawSort) ? rawSort! : 'id:desc';
  const [sortField, sortDir] = validSort.split(':');
  const rawPage = Number(searchParams.get('page') ?? '0');
  const page = Number.isSafeInteger(rawPage) && rawPage >= 0 ? rawPage : 0;

  const updateParams = useCallback(
    (updates: Record<string, string | number | undefined>) => {
      setSearchParams(
        (prev) => {
          const next = new URLSearchParams(prev);
          Object.entries(updates).forEach(([k, v]) => {
            if (v === undefined || v === '' || (k === 'page' && Number(v) === 0)) {
              next.delete(k);
            } else {
              next.set(k, String(v));
            }
          });
          return next;
        },
        { replace: true },
      );
    },
    [setSearchParams],
  );

  const [editing, setEditing] = useState<Part | null>(null);
  const [creating, setCreating] = useState(false);
  const [deletingPart, setDeletingPart] = useState<Part | null>(null);

  const createTrigger = useRef<HTMLButtonElement>(null);

  const { data: suppliersData } = useSuppliersQuery({ size: 100, active: true });
  const suppliers = suppliersData?.content || [];

  const { data, isLoading, isFetching, isError, error, refetch } = usePartsQuery({
    query: debouncedQuery.trim() || undefined,
    supplierId: supplierId ? Number(supplierId) : undefined,
    active,
    page,
    size: 20,
    sortBy: sortField,
    sortDir,
  });

  const { data: lowStockParts } = useLowStockPartsQuery();

  const createMutation = useCreatePartMutation();
  const updateMutation = useUpdatePartMutation();
  const deactivateMutation = useDeactivatePartMutation();
  const activateMutation = useActivatePartMutation();
  const activatePart = activateMutation.mutateAsync;
  const activatingId = activateMutation.isPending ? String(activateMutation.variables) : null;

  const filterCount =
    (query.trim() ? 1 : 0) +
    (supplierId ? 1 : 0) +
    (onlyLowStock ? 1 : 0) +
    (active !== undefined ? 1 : 0);

  const isFiltered =
    query.length > 0 ||
    supplierId !== '' ||
    onlyLowStock ||
    active !== undefined ||
    sortField !== 'id' ||
    sortDir !== 'desc';

  const handleResetFilters = () => {
    setActive(undefined);
    updateParams({
      q: undefined,
      supplier: undefined,
      lowStock: undefined,
      sort: undefined,
      page: undefined,
    });
  };

  const handleCreate = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const form = e.currentTarget;
    const formData = new FormData(form);
    const input: PartCreateInput = {
      sku: (formData.get('sku') as string)?.trim().toUpperCase(),
      partName: (formData.get('partName') as string)?.trim(),
      unit: (formData.get('unit') as string)?.trim(),
      description: (formData.get('description') as string)?.trim() || undefined,
      preferredSupplierId: formData.get('preferredSupplierId')
        ? Number(formData.get('preferredSupplierId'))
        : undefined,
      purchasePrice: Number(formData.get('purchasePrice') || 0),
      sellingPrice: Number(formData.get('sellingPrice') || 0),
      reorderLevel: Number(formData.get('reorderLevel') || 0),
      warrantyDays: Number(formData.get('warrantyDays') || 0),
      warrantyKm: Number(formData.get('warrantyKm') || 0),
      warrantyTerms: (formData.get('warrantyTerms') as string)?.trim() || undefined,
    };

    try {
      await createMutation.mutateAsync(input);
      notify('Đã thêm phụ tùng mới.');
      setCreating(false);
    } catch (err: unknown) {
      notify(errorMessage(err) ?? 'Không thể lưu phụ tùng.');
    }
  };

  const handleUpdate = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    if (!editing) return;
    const form = e.currentTarget;
    const formData = new FormData(form);
    const input: PartUpdateInput = {
      partName: (formData.get('partName') as string)?.trim(),
      unit: (formData.get('unit') as string)?.trim(),
      description: (formData.get('description') as string)?.trim() || undefined,
      preferredSupplierId: formData.get('preferredSupplierId')
        ? Number(formData.get('preferredSupplierId'))
        : undefined,
      purchasePrice: Number(formData.get('purchasePrice') || 0),
      sellingPrice: Number(formData.get('sellingPrice') || 0),
      reorderLevel: Number(formData.get('reorderLevel') || 0),
      warrantyDays: Number(formData.get('warrantyDays') || 0),
      warrantyKm: Number(formData.get('warrantyKm') || 0),
      warrantyTerms: (formData.get('warrantyTerms') as string)?.trim() || undefined,
      isActive: formData.get('isActive') === 'true',
      version: editing.version,
    };

    try {
      await updateMutation.mutateAsync({ id: editing.id, data: input });
      notify('Đã cập nhật phụ tùng.');
      setEditing(null);
    } catch (err: unknown) {
      notify(errorMessage(err) ?? 'Cập nhật thất bại.');
    }
  };

  const handleDeactivate = async () => {
    if (!deletingPart) return;
    try {
      await deactivateMutation.mutateAsync(deletingPart.id);
      notify(`Đã ngừng kinh doanh phụ tùng ${deletingPart.partName}.`);
      setDeletingPart(null);
    } catch (err: unknown) {
      notify(errorMessage(err) ?? 'Thao tác không thành công.');
    }
  };

  // Reopening is reversible, so it runs without a confirmation step.
  const handleActivate = useCallback(
    async (part: Part) => {
      try {
        await activatePart(part.id);
        notify(`Đã kinh doanh lại phụ tùng ${part.partName}.`);
      } catch (err: unknown) {
        notify(errorMessage(err) ?? 'Thao tác không thành công.');
      }
    },
    [activatePart, notify],
  );

  const openEdit = useCallback((part: Part) => {
    setEditing(part);
  }, []);

  const displayList = useMemo(() => {
    if (onlyLowStock) return lowStockParts || [];
    return data?.content || [];
  }, [onlyLowStock, lowStockParts, data]);

  const columns = useMemo<ColumnDef<Part>[]>(
    () => [
      {
        id: 'part',
        header: 'Phụ tùng',
        cell: ({ row }) => (
          <div className="account-cell">
            <span className="avatar bg-primary-soft text-primary">
              <Package size={16} />
            </span>
            <div>
              <strong style={{ display: 'block' }}>{row.original.partName}</strong>
              <span className="muted font-mono" style={{ fontSize: '12px' }}>
                {row.original.sku}
              </span>
              {row.original.preferredSupplierName && (
                <span className="text-muted" style={{ display: 'block', fontSize: '11px' }}>
                  NCC: {row.original.preferredSupplierName}
                </span>
              )}
            </div>
          </div>
        ),
      },
      {
        accessorKey: 'unit',
        header: 'ĐVT',
        cell: ({ row }) => <span style={{ fontWeight: 550 }}>{row.original.unit}</span>,
      },
      {
        id: 'prices',
        header: 'Đơn giá (VNĐ)',
        meta: { align: 'right' },
        cell: ({ row }) => (
          <div style={{ fontSize: '13px' }}>
            <div style={{ fontWeight: 650 }}>
              {Number(row.original.sellingPrice).toLocaleString('vi-VN')} đ
            </div>
            <div className="muted" style={{ fontSize: '11px' }}>
              Vốn: {Number(row.original.purchasePrice).toLocaleString('vi-VN')} đ
            </div>
          </div>
        ),
      },
      {
        id: 'stock',
        header: 'Tồn kho & Khả dụng',
        meta: { align: 'right' },
        cell: ({ row }) => {
          const stock = Number(row.original.stockQuantity || 0);
          const reserved = Number(row.original.reservedQuantity || 0);
          const available = Number(row.original.availableQuantity || 0);
          const reorder = Number(row.original.reorderLevel || 0);
          const isLow = stock <= reorder;

          return (
            <div>
              <div
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'flex-end',
                  gap: '8px',
                }}
              >
                <span
                  className={isLow ? 'text-danger' : undefined}
                  style={{ fontSize: '14px', fontWeight: 700 }}
                >
                  {available} {row.original.unit}
                </span>
                {isLow && (
                  <Badge variant="warning" className="flex items-center gap-1">
                    <AlertTriangle size={11} /> Cảnh báo
                  </Badge>
                )}
              </div>
              <div className="muted" style={{ fontSize: '11px', marginTop: '2px' }}>
                Tồn: {stock} | Giữ: {reserved} | Min: {reorder}
              </div>
            </div>
          );
        },
      },
      {
        id: 'warranty',
        header: 'Bảo hành',
        cell: ({ row }) => (
          <span className="muted" style={{ fontSize: '12px' }}>
            {row.original.warrantyDays > 0 ? `${row.original.warrantyDays} ngày` : '—'}
            {row.original.warrantyKm > 0 ? ` / ${row.original.warrantyKm} km` : ''}
          </span>
        ),
      },
      {
        accessorKey: 'isActive',
        header: 'Trạng thái',
        cell: ({ row }) => <StatusBadge active={row.original.isActive} />,
      },
      ...(canManage
        ? [
            {
              id: 'actions',
              header: 'Thao tác',
              cell: ({ row }: { row: { original: Part } }) => (
                <div className="row-actions">
                  <Button
                    variant="ghost"
                    aria-label={`Sửa phụ tùng ${row.original.partName}`}
                    onClick={() => openEdit(row.original)}
                  >
                    <Edit2 size={16} />
                    <span>Sửa</span>
                  </Button>
                  {isAdmin && row.original.isActive && (
                    <Button
                      variant="ghost"
                      className="delete-action"
                      aria-label={`Ngừng kinh doanh ${row.original.partName}`}
                      onClick={() => setDeletingPart(row.original)}
                    >
                      <Trash2 size={16} />
                      <span>Ngừng</span>
                    </Button>
                  )}
                  {isAdmin && !row.original.isActive && (
                    <Button
                      variant="ghost"
                      aria-label={`Kinh doanh lại ${row.original.partName}`}
                      pending={activatingId === String(row.original.id)}
                      onClick={() => handleActivate(row.original)}
                    >
                      <RotateCcw size={16} />
                      <span>Mở lại</span>
                    </Button>
                  )}
                </div>
              ),
            },
          ]
        : []),
    ],
    [openEdit, canManage, isAdmin, activatingId, handleActivate],
  );

  const totalElements = onlyLowStock ? lowStockParts?.length || 0 : data?.totalElements || 0;
  const totalPages = onlyLowStock ? 1 : data?.totalPages || 1;

  return (
    <>
      <PageHeader
        title="Danh mục phụ tùng"
        actions={
          canManage ? (
            <Button variant="primary" ref={createTrigger} onClick={() => setCreating(true)}>
              <Plus size={18} />
              <span>Thêm phụ tùng</span>
            </Button>
          ) : undefined
        }
      />

      <div className="info-strip">
        <Package size={18} />
        <span>
          Lượng khả dụng = Tồn thực tế - Lượng giữ chỗ cho các phiếu sửa chữa đang thực hiện. Tồn
          kho tự động cập nhật qua chứng từ nhập/xuất kho.
        </span>
      </div>

      <section className="panel table-panel">
        {/* Bộ lọc phụ tùng */}
        <div className="user-filters" role="search" aria-label="Bộ lọc phụ tùng">
          <div className="user-filters-heading">
            <div>
              <SlidersHorizontal size={16} aria-hidden />
              <h2>Bộ lọc phụ tùng</h2>
              {filterCount > 0 && <span className="filter-count">{filterCount} đang áp dụng</span>}
            </div>
            <Button
              variant="ghost"
              className="filter-reset"
              disabled={!isFiltered}
              onClick={handleResetFilters}
            >
              <RotateCcw size={14} />
              Đặt lại
            </Button>
          </div>

          <div
            className="user-filter-grid"
            style={{
              gridTemplateColumns:
                'minmax(220px, 1.4fr) minmax(200px, 1fr) minmax(180px, 1fr) minmax(200px, 1fr)',
            }}
          >
            {/* Tìm kiếm */}
            <div className="user-filter-field">
              <label htmlFor="part-search-input">Tìm kiếm</label>
              <div className="user-search">
                <Search size={17} aria-hidden />
                <input
                  id="part-search-input"
                  className="input"
                  placeholder="Nhập tên phụ tùng hoặc SKU"
                  value={query}
                  onChange={(e) => {
                    updateParams({ q: e.target.value || undefined, page: undefined });
                  }}
                />
                {query && (
                  <button
                    type="button"
                    className="search-clear"
                    aria-label="Xóa từ khóa tìm kiếm"
                    onClick={() => {
                      updateParams({ q: undefined, page: undefined });
                    }}
                  >
                    <X size={15} />
                  </button>
                )}
              </div>
            </div>

            {/* Chế độ xem tồn / cảnh báo */}
            <fieldset className="user-filter-field status-filter">
              <legend>Chế độ tồn kho</legend>
              <div className="status-segments">
                <button
                  type="button"
                  className={!onlyLowStock ? 'selected' : ''}
                  aria-pressed={!onlyLowStock}
                  onClick={() => updateParams({ lowStock: undefined, page: undefined })}
                >
                  Tất cả tồn
                </button>
                <button
                  type="button"
                  className={onlyLowStock ? 'selected bg-danger-soft text-danger' : ''}
                  aria-pressed={onlyLowStock}
                  onClick={() => updateParams({ lowStock: '1', page: undefined })}
                >
                  Cảnh báo ({lowStockParts?.length || 0})
                </button>
              </div>
            </fieldset>

            {/* Nhà cung cấp */}
            <div className="user-filter-field">
              <label htmlFor="part-supplier-select">Nhà cung cấp</label>
              <select
                id="part-supplier-select"
                className="input"
                value={supplierId}
                onChange={(e) => {
                  updateParams({ supplier: e.target.value || undefined, page: undefined });
                }}
              >
                <option value="">Tất cả nhà cung cấp</option>
                {suppliers.map((s) => (
                  <option key={s.id} value={s.id}>
                    {s.supplierName}
                  </option>
                ))}
              </select>
            </div>

            {/* Sắp xếp */}
            <div className="user-filter-field">
              <label htmlFor="part-sort-select">Sắp xếp theo</label>
              <select
                id="part-sort-select"
                className="input"
                value={`${sortField}:${sortDir}`}
                onChange={(e) => {
                  const nextSort = e.target.value;
                  updateParams({
                    sort: nextSort === 'id:desc' ? undefined : nextSort,
                    page: undefined,
                  });
                }}
              >
                {sortOptions.map(([val, label]) => (
                  <option key={val} value={val}>
                    {label}
                  </option>
                ))}
              </select>
            </div>
          </div>
        </div>

        {/* Nội dung bảng */}
        {isLoading ? (
          <TableSkeleton columns={columns.length} rows={6} label="Đang tải danh mục phụ tùng…" />
        ) : isError ? (
          <QueryError error={error} retry={() => refetch()} />
        ) : compact ? (
          <div style={{ padding: '16px', display: 'flex', flexDirection: 'column', gap: '12px' }}>
            {displayList.map((p) => {
              const isLow = Number(p.stockQuantity) <= Number(p.reorderLevel);
              return (
                <div
                  key={p.id}
                  style={{
                    border: '1px solid var(--border)',
                    borderRadius: '10px',
                    padding: '14px',
                    background: 'var(--surface)',
                    display: 'flex',
                    flexDirection: 'column',
                    gap: '8px',
                  }}
                >
                  <div
                    style={{
                      display: 'flex',
                      justifyContent: 'space-between',
                      alignItems: 'flex-start',
                    }}
                  >
                    <div>
                      <strong style={{ fontSize: '15px' }}>{p.partName}</strong>
                      <div className="muted font-mono" style={{ fontSize: '12px' }}>
                        {p.sku}
                      </div>
                    </div>
                    {isLow ? (
                      <Badge variant="warning">Tồn thấp</Badge>
                    ) : (
                      <StatusBadge active={p.isActive} />
                    )}
                  </div>
                  <div
                    style={{ display: 'flex', justifyContent: 'space-between', fontSize: '13px' }}
                  >
                    <span>
                      Giá bán: <strong>{Number(p.sellingPrice).toLocaleString('vi-VN')} đ</strong>
                    </span>
                    <span>
                      Khả dụng:{' '}
                      <strong className={isLow ? 'text-danger' : 'text-primary'}>
                        {p.availableQuantity} {p.unit}
                      </strong>
                    </span>
                  </div>
                  <div
                    style={{
                      display: 'flex',
                      justifyContent: 'space-between',
                      alignItems: 'center',
                      paddingTop: '8px',
                      borderTop: '1px solid var(--border-light)',
                    }}
                  >
                    <span className="muted" style={{ fontSize: '11px' }}>
                      Tồn: {p.stockQuantity} | Giữ: {p.reservedQuantity}
                    </span>
                    <div className="row-actions">
                      {canManage && (
                        <Button variant="ghost" onClick={() => openEdit(p)}>
                          <Edit2 size={15} /> Sửa
                        </Button>
                      )}
                      {isAdmin && p.isActive && (
                        <Button
                          variant="ghost"
                          className="delete-action"
                          onClick={() => setDeletingPart(p)}
                        >
                          <Trash2 size={15} /> Ngừng
                        </Button>
                      )}
                      {isAdmin && !p.isActive && (
                        <Button
                          variant="ghost"
                          aria-label={`Kinh doanh lại ${p.partName}`}
                          pending={activatingId === String(p.id)}
                          onClick={() => handleActivate(p)}
                        >
                          <RotateCcw size={15} /> Mở lại
                        </Button>
                      )}
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        ) : (
          <DataTable
            caption="Danh sách phụ tùng"
            columns={columns}
            data={displayList}
            busy={isFetching}
            emptyTitle={isFiltered ? 'Không tìm thấy phụ tùng phù hợp' : 'Chưa có phụ tùng nào'}
            emptyDescription={
              isFiltered
                ? 'Thử xóa bộ lọc hoặc đổi từ khóa SKU / tên phụ tùng.'
                : 'Thêm phụ tùng mới để quản lý tồn kho và xuất cho lệnh sửa chữa.'
            }
          />
        )}

        {/* Phân trang */}
        <div className="pagination" style={{ borderTop: '1px solid var(--border)' }}>
          <div className="pagination-info">
            Hiển thị{' '}
            <strong>
              {displayList.length > 0 ? 1 : 0}–{displayList.length}
            </strong>{' '}
            trong <strong>{totalElements}</strong> kết quả
            <span style={{ marginLeft: '12px', color: 'var(--muted)' }}>
              Trang {page + 1} / {totalPages}
            </span>
          </div>
          <div className="pagination-controls">
            <Button
              variant="secondary"
              disabled={page === 0 || isFetching || onlyLowStock}
              onClick={() => updateParams({ page: Math.max(0, page - 1) })}
            >
              Trang trước
            </Button>
            <Button
              variant="secondary"
              disabled={page >= totalPages - 1 || isFetching || onlyLowStock}
              onClick={() => updateParams({ page: page + 1 })}
            >
              Trang sau
            </Button>
          </div>
        </div>
      </section>

      {/* Modal Thêm phụ tùng 4 cột */}
      <Modal
        open={creating}
        onOpenChange={setCreating}
        title="Thêm phụ tùng mới"
        description="Khai báo mã phụ tùng, đơn giá, định mức dự trữ và điều kiện bảo hành."
        size="lg"
      >
        <form onSubmit={handleCreate} className="modal-form grid-4col">
          <div className="form-section-label">ĐỊNH DANH & KHO</div>

          <div className="col-span-2">
            <Field label="Tên phụ tùng" required>
              <input
                name="partName"
                className="input"
                placeholder="VD: Nhớt tổng hợp Castrol 5W-30 (Can 4L)"
                required
                autoFocus
              />
            </Field>
          </div>

          <Field label="Mã SKU" required>
            <input name="sku" className="input font-mono" placeholder="VD: PRT-OIL-5W30" required />
          </Field>

          <Field label="Đơn vị tính" required>
            <input name="unit" className="input" placeholder="Ví dụ: Can, Cái, Bộ..." required />
          </Field>

          <div className="col-span-2">
            <Field label="Nhà cung cấp ưu tiên">
              <select name="preferredSupplierId" className="input">
                <option value="">Chọn nhà cung cấp</option>
                {suppliers.map((s) => (
                  <option key={s.id} value={s.id}>
                    {s.supplierName} ({s.supplierCode})
                  </option>
                ))}
              </select>
            </Field>
          </div>

          <Field label="Mức tồn tối thiểu">
            <input name="reorderLevel" type="number" min="0" defaultValue="5" className="input" />
          </Field>

          <div className="form-section-label">GIÁ & BẢO HÀNH</div>

          <Field label="Giá nhập (₫)">
            <input
              name="purchasePrice"
              type="number"
              min="0"
              step="1000"
              defaultValue="0"
              className="input"
            />
          </Field>

          <Field label="Giá bán (₫)" required>
            <input
              name="sellingPrice"
              type="number"
              min="0"
              step="1000"
              defaultValue="0"
              required
              className="input"
            />
          </Field>

          <Field label="Bảo hành (ngày)">
            <input name="warrantyDays" type="number" min="0" defaultValue="90" className="input" />
          </Field>

          <Field label="Bảo hành (km)">
            <input name="warrantyKm" type="number" min="0" defaultValue="5000" className="input" />
          </Field>

          <div className="col-span-2">
            <Field label="Điều khoản bảo hành">
              <input
                name="warrantyTerms"
                className="input"
                placeholder="VD: Bảo hành 1 đổi 1 nếu lỗi từ nhà sản xuất"
              />
            </Field>
          </div>

          <div className="col-span-2">
            <Field label="Mô tả kỹ thuật">
              <input
                name="description"
                className="input"
                placeholder="Ghi chú tương thích các dòng xe, lưu ý khi lắp ráp..."
              />
            </Field>
          </div>

          <div className="modal-form-actions">
            <Button
              variant="secondary"
              onClick={() => setCreating(false)}
              disabled={createMutation.isPending}
            >
              Hủy
            </Button>
            <Button variant="primary" type="submit" pending={createMutation.isPending}>
              Thêm phụ tùng
            </Button>
          </div>
        </form>
      </Modal>

      {/* Modal Sửa phụ tùng 4 cột */}
      <Modal
        open={!!editing}
        onOpenChange={(open) => !open && setEditing(null)}
        title="Sửa phụ tùng"
        description={`Chỉnh sửa thông tin phụ tùng ${editing?.sku}`}
        size="lg"
      >
        {editing && (
          <form onSubmit={handleUpdate} className="modal-form grid-4col">
            <div className="form-section-label">ĐỊNH DANH & KHO</div>

            <div className="col-span-2">
              <Field label="Tên phụ tùng" required>
                <input
                  name="partName"
                  className="input"
                  defaultValue={editing.partName}
                  required
                  autoFocus
                />
              </Field>
            </div>

            <Field label="Mã SKU">
              <input
                name="sku"
                className="input font-mono"
                defaultValue={editing.sku}
                readOnly
                disabled
              />
            </Field>

            <Field label="Đơn vị tính" required>
              <input name="unit" className="input" defaultValue={editing.unit} required />
            </Field>

            <div className="col-span-2">
              <Field label="Nhà cung cấp ưu tiên">
                <select
                  name="preferredSupplierId"
                  className="input"
                  defaultValue={editing.preferredSupplierId || ''}
                >
                  <option value="">Chọn nhà cung cấp</option>
                  {suppliers.map((s) => (
                    <option key={s.id} value={s.id}>
                      {s.supplierName} ({s.supplierCode})
                    </option>
                  ))}
                </select>
              </Field>
            </div>

            <Field label="Mức tồn tối thiểu">
              <input
                name="reorderLevel"
                type="number"
                min="0"
                defaultValue={editing.reorderLevel}
                className="input"
              />
            </Field>

            <Field label="Trạng thái kinh doanh">
              <select name="isActive" className="input" defaultValue={String(editing.isActive)}>
                <option value="true">Đang kinh doanh</option>
                <option value="false">Ngừng kinh doanh</option>
              </select>
            </Field>

            <div className="form-section-label">GIÁ & BẢO HÀNH</div>

            <Field label="Giá nhập (₫)">
              <input
                name="purchasePrice"
                type="number"
                min="0"
                step="1000"
                defaultValue={editing.purchasePrice}
                className="input"
              />
            </Field>

            <Field label="Giá bán (₫)" required>
              <input
                name="sellingPrice"
                type="number"
                min="0"
                step="1000"
                defaultValue={editing.sellingPrice}
                required
                className="input"
              />
            </Field>

            <Field label="Bảo hành (ngày)">
              <input
                name="warrantyDays"
                type="number"
                min="0"
                defaultValue={editing.warrantyDays}
                className="input"
              />
            </Field>

            <Field label="Bảo hành (km)">
              <input
                name="warrantyKm"
                type="number"
                min="0"
                defaultValue={editing.warrantyKm}
                className="input"
              />
            </Field>

            <div className="col-span-2">
              <Field label="Điều khoản bảo hành">
                <input
                  name="warrantyTerms"
                  className="input"
                  defaultValue={editing.warrantyTerms || ''}
                  placeholder="VD: Bảo hành 1 đổi 1..."
                />
              </Field>
            </div>

            <div className="col-span-2">
              <Field label="Mô tả kỹ thuật">
                <input
                  name="description"
                  className="input"
                  defaultValue={editing.description || ''}
                  placeholder="Ghi chú tương thích các dòng xe..."
                />
              </Field>
            </div>

            <div className="modal-form-actions">
              <Button
                variant="secondary"
                onClick={() => setEditing(null)}
                disabled={updateMutation.isPending}
              >
                Hủy
              </Button>
              <Button variant="primary" type="submit" pending={updateMutation.isPending}>
                Lưu thay đổi
              </Button>
            </div>
          </form>
        )}
      </Modal>

      {/* ConfirmDialog ngừng kinh doanh */}
      <ConfirmDialog
        open={!!deletingPart}
        title="Ngừng kinh doanh phụ tùng?"
        description={`Chuyển phụ tùng "${deletingPart?.partName}" sang trạng thái ngừng kinh doanh. Phụ tùng này sẽ không xuất hiện khi tạo báo giá hoặc phiếu sửa chữa mới, nhưng lịch sử tồn kho và giao dịch được giữ nguyên.`}
        confirmLabel="Ngừng kinh doanh"
        danger
        pending={deactivateMutation.isPending}
        onCancel={() => setDeletingPart(null)}
        onConfirm={handleDeactivate}
      />
    </>
  );
}

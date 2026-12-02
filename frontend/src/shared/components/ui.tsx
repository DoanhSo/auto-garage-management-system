import {
  cloneElement,
  isValidElement,
  useId,
  useMemo,
  useRef,
  useState,
  type ComponentPropsWithRef,
  type InputHTMLAttributes,
  type ReactNode,
} from 'react';
import * as Dialog from '@radix-ui/react-dialog';
import * as AlertDialog from '@radix-ui/react-alert-dialog';
import { AlertCircle, Eye, EyeOff, LoaderCircle, X } from 'lucide-react';
import type { Role } from '../types/contracts';
import { roleLabels } from '../types/contracts';
import { errorMessage } from '../api/errors';

export function Button({
  variant = 'secondary',
  pending = false,
  children,
  className = '',
  disabled,
  ...props
}: ComponentPropsWithRef<'button'> & {
  variant?: 'primary' | 'secondary' | 'ghost' | 'danger';
  pending?: boolean;
}) {
  return (
    <button
      type="button"
      {...props}
      disabled={disabled || pending}
      aria-busy={pending || undefined}
      className={`button button-${variant} ${className}`}
    >
      {pending && <LoaderCircle className="spin" size={16} aria-hidden />}
      {children}
    </button>
  );
}
export function Field({
  label,
  error,
  hint,
  children,
  required = false,
  className = '',
}: {
  label: string;
  error?: string;
  hint?: ReactNode;
  children: ReactNode;
  required?: boolean;
  className?: string;
}) {
  const generated = useId();
  const element = isValidElement<InputHTMLAttributes<HTMLInputElement>>(children) ? children : null;
  const id = element?.props.id ?? generated;
  const showHint = !!hint && !error;
  const control = element
    ? cloneElement(element, {
        id,
        'aria-required': required || undefined,
        'aria-invalid': !!error,
        'aria-describedby':
          [showHint ? `${id}-hint` : '', error ? `${id}-error` : ''].filter(Boolean).join(' ') ||
          undefined,
      })
    : children;
  return (
    <div className={`field ${className}`.trim()}>
      <label className="field-label" htmlFor={id}>
        {label}
        {required && <span className="required"> *</span>}
      </label>
      {control}
      {showHint && (
        <span className="field-hint" id={`${id}-hint`}>
          {hint}
        </span>
      )}
      {error && (
        <span className="field-error" id={`${id}-error`} role="alert">
          {error}
        </span>
      )}
    </div>
  );
}
export function PasswordInput(props: ComponentPropsWithRef<'input'>) {
  const [visible, setVisible] = useState(false);
  return (
    <span className="password-field">
      <input {...props} className="input" type={visible ? 'text' : 'password'} />
      <button
        type="button"
        className="password-toggle"
        onClick={() => setVisible((value) => !value)}
        aria-label={visible ? 'Ẩn mật khẩu' : 'Hiện mật khẩu'}
        aria-pressed={visible}
      >
        {visible ? <EyeOff size={18} /> : <Eye size={18} />}
      </button>
    </span>
  );
}
export function FormError({ message }: { message?: string }) {
  return message ? (
    <div className="alert alert-error" role="alert">
      <AlertCircle size={18} aria-hidden />
      <span>{message}</span>
    </div>
  ) : null;
}
export function RoleBadge({ role }: { role: Role }) {
  return (
    <span className={`badge badge-neutral badge-role-${role.toLowerCase()}`}>
      {roleLabels[role]}
    </span>
  );
}
export function StatusBadge({ active }: { active: boolean }) {
  return (
    <span className={`badge ${active ? 'badge-success' : 'badge-neutral'}`}>
      <span className="status-dot" aria-hidden />
      {active ? 'Hoạt động' : 'Đã khóa'}
    </span>
  );
}
export function PageHeader({
  eyebrow,
  title,
  description,
  actions,
}: {
  eyebrow?: string;
  title: string;
  description?: string;
  actions?: ReactNode;
}) {
  return (
    <div className="page-header">
      <div>
        {eyebrow && <p className="eyebrow">{eyebrow}</p>}
        <h1>{title}</h1>
        {description && <p className="description">{description}</p>}
      </div>
      {actions && <div className="page-actions">{actions}</div>}
    </div>
  );
}
export function Loading({ label = 'Đang tải dữ liệu…' }: { label?: string }) {
  return (
    <div className="loading-state" role="status">
      <LoaderCircle className="spin" size={20} />
      <span>{label}</span>
    </div>
  );
}
export function TableSkeleton({
  columns = 5,
  rows = 6,
  label = 'Đang tải dữ liệu…',
}: {
  columns?: number;
  rows?: number;
  label?: string;
}) {
  return (
    <div
      className="table-skeleton"
      role="status"
      aria-label={label}
      style={{ ['--skeleton-cols' as string]: columns }}
    >
      <div className="table-skeleton-row is-head" aria-hidden="true">
        {Array.from({ length: columns }, (_, c) => (
          <span key={c} className="table-skeleton-cell" />
        ))}
      </div>
      {Array.from({ length: rows }, (_, r) => (
        <div key={r} className="table-skeleton-row" aria-hidden="true">
          {Array.from({ length: columns }, (_, c) => (
            <span key={c} className="table-skeleton-cell" />
          ))}
        </div>
      ))}
    </div>
  );
}
export function QueryError({ error, retry }: { error: unknown; retry?: () => void }) {
  return (
    <div className="empty-state" role="alert">
      <AlertCircle size={28} />
      <h2>Chưa thể tải dữ liệu</h2>
      <p>{errorMessage(error)}</p>
      {retry && <Button onClick={retry}>Thử lại</Button>}
    </div>
  );
}
export function Empty({
  title = 'Chưa có dữ liệu',
  description = 'Dữ liệu sẽ xuất hiện tại đây khi có phát sinh.',
  action,
}: {
  title?: string;
  description?: string;
  action?: ReactNode;
}) {
  return (
    <div className="empty-state">
      <div className="empty-mark" aria-hidden>
        —
      </div>
      <h2>{title}</h2>
      <p>{description}</p>
      {action}
    </div>
  );
}
export function Sheet({
  open,
  title,
  description,
  children,
  onClose,
  pending = false,
  onRestoreFocus,
  placement = 'center',
  size,
  className,
}: {
  open: boolean;
  title: string;
  description: string;
  children: ReactNode;
  onClose: () => void;
  pending?: boolean;
  onRestoreFocus?: () => void;
  placement?: 'side' | 'center';
  size?: 'sm' | 'md' | 'lg' | 'xl';
  className?: string;
}) {
  return (
    <Dialog.Root
      open={open}
      onOpenChange={(value) => {
        if (!value && !pending) onClose();
      }}
    >
      <Dialog.Portal>
        <Dialog.Overlay className="overlay" />
        <Dialog.Content
          className={`sheet ${placement === 'center' ? 'centered-dialog' : ''} ${size ? `sheet-${size}` : ''} ${className ?? ''}`.trim()}
          onCloseAutoFocus={(event) => {
            if (onRestoreFocus) {
              event.preventDefault();
              onRestoreFocus();
            }
          }}
          onEscapeKeyDown={(event) => {
            if (pending) event.preventDefault();
          }}
          onPointerDownOutside={(event) => {
            if (pending) event.preventDefault();
          }}
        >
          <header className="sheet-header">
            <div>
              <Dialog.Title>{title}</Dialog.Title>
              <Dialog.Description>{description}</Dialog.Description>
            </div>
            <Button variant="ghost" aria-label="Đóng form" disabled={pending} onClick={onClose}>
              <X size={20} />
            </Button>
          </header>
          {children}
        </Dialog.Content>
      </Dialog.Portal>
    </Dialog.Root>
  );
}
export function ConfirmDialog({
  open,
  title,
  description,
  onCancel,
  onConfirm,
  pending = false,
  error,
  confirmLabel = 'Xác nhận',
  danger = false,
}: {
  open: boolean;
  title: string;
  description: string;
  onCancel: () => void;
  onConfirm: () => void;
  pending?: boolean;
  error?: string;
  confirmLabel?: string;
  danger?: boolean;
}) {
  return (
    <AlertDialog.Root
      open={open}
      onOpenChange={(value) => {
        if (!value && !pending) onCancel();
      }}
    >
      <AlertDialog.Portal>
        <AlertDialog.Overlay className="overlay" />
        <AlertDialog.Content className="confirm-dialog">
          <AlertDialog.Title>{title}</AlertDialog.Title>
          <AlertDialog.Description>{description}</AlertDialog.Description>
          <FormError message={error} />
          <div className="form-actions">
            <AlertDialog.Cancel asChild>
              <Button disabled={pending} onClick={onCancel}>
                Hủy
              </Button>
            </AlertDialog.Cancel>
            <AlertDialog.Action asChild>
              <Button
                variant={danger ? 'danger' : 'primary'}
                pending={pending}
                onClick={(event) => {
                  event.preventDefault();
                  onConfirm();
                }}
              >
                {confirmLabel}
              </Button>
            </AlertDialog.Action>
          </div>
        </AlertDialog.Content>
      </AlertDialog.Portal>
    </AlertDialog.Root>
  );
}
export function ReadOnlyField({ label, children }: { label: string; children: ReactNode }) {
  const id = useId();
  return (
    <div className="detail-field">
      <dt id={id}>{label}</dt>
      <dd aria-labelledby={id}>{children}</dd>
    </div>
  );
}

export function Badge({
  children,
  variant = 'secondary',
  className = '',
}: {
  children: ReactNode;
  variant?: 'primary' | 'secondary' | 'success' | 'warning' | 'danger' | 'outline';
  className?: string;
}) {
  const variantClass =
    {
      primary: 'badge-primary',
      secondary: 'badge-neutral',
      success: 'badge-success',
      warning: 'badge-warning',
      danger: 'badge-danger',
      outline: 'badge-outline',
    }[variant] || 'badge-neutral';

  return <span className={`badge ${variantClass} ${className}`}>{children}</span>;
}

export function Modal({
  open,
  title,
  children,
  onOpenChange,
  description = '',
  size,
  className,
}: {
  open: boolean;
  title: string;
  description?: string;
  children: ReactNode;
  onOpenChange: (open: boolean) => void;
  size?: 'sm' | 'md' | 'lg' | 'xl';
  className?: string;
}) {
  return (
    <Sheet
      open={open}
      title={title}
      description={description}
      placement="center"
      size={size}
      className={className}
      onClose={() => onOpenChange(false)}
    >
      {children}
    </Sheet>
  );
}

export function ConfirmModal({
  open,
  title,
  description,
  confirmLabel = 'Xác nhận',
  variant = 'primary',
  pending = false,
  onConfirm,
  onOpenChange,
}: {
  open: boolean;
  title: string;
  description: string;
  confirmLabel?: string;
  variant?: 'primary' | 'danger';
  pending?: boolean;
  onConfirm: () => void;
  onOpenChange: (open: boolean) => void;
}) {
  return (
    <ConfirmDialog
      open={open}
      title={title}
      description={description}
      confirmLabel={confirmLabel}
      danger={variant === 'danger'}
      pending={pending}
      onConfirm={onConfirm}
      onCancel={() => onOpenChange(false)}
    />
  );
}

export interface ComboboxOption {
  value: string;
  label: string;
  /** Tên nhóm hiển thị làm tiêu đề trong danh sách. */
  group?: string;
  disabled?: boolean;
  /** Dòng phụ nhỏ bên dưới nhãn. */
  description?: string;
}

const foldText = (text: string) =>
  text
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .replace(/đ/g, 'd')
    .replace(/Đ/g, 'D')
    .toLowerCase();

/** Ô chọn có gõ phím tìm kiếm (không phân biệt dấu), điều hướng bằng phím mũi tên. */
export function Combobox({
  id,
  options,
  value,
  onChange,
  placeholder = 'Chọn hoặc gõ để tìm…',
  disabled = false,
  clearable = true,
  emptyText = 'Không có kết quả phù hợp',
  ...aria
}: {
  id?: string;
  options: ComboboxOption[];
  value: string;
  onChange: (value: string) => void;
  placeholder?: string;
  disabled?: boolean;
  clearable?: boolean;
  emptyText?: string;
  'aria-required'?: boolean;
  'aria-invalid'?: boolean;
  'aria-describedby'?: string;
  'aria-label'?: string;
}) {
  const generated = useId();
  const inputId = id ?? generated;
  const listId = `${inputId}-list`;
  const [open, setOpen] = useState(false);
  const [query, setQuery] = useState('');
  const [active, setActive] = useState(0);
  const rootRef = useRef<HTMLDivElement>(null);

  const selected = options.find((option) => option.value === value);
  const filtered = useMemo(() => {
    const term = foldText(query.trim());
    return options.filter(
      (option) =>
        !term || foldText(`${option.label} ${option.description ?? ''}`).includes(term),
    );
  }, [options, query]);

  const choose = (option: ComboboxOption) => {
    if (option.disabled) return;
    onChange(option.value);
    setOpen(false);
    setQuery('');
  };

  const move = (delta: number) => {
    if (filtered.length === 0) return;
    let next = active;
    for (let i = 0; i < filtered.length; i += 1) {
      next = (next + delta + filtered.length) % filtered.length;
      if (!filtered[next].disabled) break;
    }
    setActive(next);
  };

  return (
    <div
      className="combobox"
      ref={rootRef}
      onBlur={(event) => {
        if (!rootRef.current?.contains(event.relatedTarget as Node | null)) {
          setOpen(false);
          setQuery('');
        }
      }}
    >
      <input
        {...aria}
        id={inputId}
        className="input combobox-input"
        role="combobox"
        aria-expanded={open}
        aria-controls={listId}
        aria-autocomplete="list"
        aria-activedescendant={open && filtered[active] ? `${inputId}-opt-${active}` : undefined}
        autoComplete="off"
        disabled={disabled}
        placeholder={selected ? selected.label : placeholder}
        value={open ? query : (selected?.label ?? '')}
        onFocus={() => {
          setOpen(true);
          setActive(Math.max(0, filtered.findIndex((option) => option.value === value)));
        }}
        onChange={(event) => {
          setQuery(event.target.value);
          setOpen(true);
          setActive(0);
        }}
        onKeyDown={(event) => {
          if (event.key === 'ArrowDown') {
            event.preventDefault();
            if (!open) setOpen(true);
            else move(1);
          } else if (event.key === 'ArrowUp') {
            event.preventDefault();
            move(-1);
          } else if (event.key === 'Enter' && open) {
            event.preventDefault();
            if (filtered[active]) choose(filtered[active]);
          } else if (event.key === 'Escape' && open) {
            event.stopPropagation();
            setOpen(false);
            setQuery('');
          }
        }}
      />
      {clearable && value && !disabled && (
        <button
          type="button"
          className="combobox-clear"
          aria-label="Xóa lựa chọn"
          onMouseDown={(event) => event.preventDefault()}
          onClick={() => {
            onChange('');
            setQuery('');
          }}
        >
          <X size={14} aria-hidden />
        </button>
      )}
      {open && (
        <ul className="combobox-list" id={listId} role="listbox">
          {filtered.length === 0 && <li className="combobox-empty">{emptyText}</li>}
          {filtered.map((option, index) => (
            <li key={option.value} role="presentation">
              {option.group && option.group !== filtered[index - 1]?.group && (
                <div className="combobox-group">{option.group}</div>
              )}
              <div
                id={`${inputId}-opt-${index}`}
                role="option"
                aria-selected={option.value === value}
                aria-disabled={option.disabled || undefined}
                className={`combobox-option${index === active ? ' is-active' : ''}${
                  option.disabled ? ' is-disabled' : ''
                }`}
                onMouseDown={(event) => event.preventDefault()}
                onMouseEnter={() => setActive(index)}
                onClick={() => choose(option)}
              >
                <span>{option.label}</span>
                {option.description && <small>{option.description}</small>}
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

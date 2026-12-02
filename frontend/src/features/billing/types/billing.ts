export type InvoiceStatus = 'UNPAID' | 'PARTIALLY_PAID' | 'PAID' | 'VOID';
export type InvoiceItemType = 'SERVICE' | 'PART' | 'DISCOUNT' | 'SURCHARGE';
export type PaymentDirection = 'IN' | 'OUT';
export type PaymentMethod = 'CASH' | 'CARD' | 'BANK_TRANSFER' | 'VIETQR';

export interface CustomerSnapshot {
  customerCode?: string;
  fullName?: string;
  phone?: string;
  email?: string;
  address?: string;
  taxCode?: string;
}

export interface VehicleSnapshot {
  plateNumber?: string;
  vin?: string;
  make?: string;
  model?: string;
  year?: number;
  color?: string;
  odometer?: number;
}

export interface InvoiceItem {
  id: string;
  lineNo: number;
  itemType: InvoiceItemType;
  repairTaskId: string | null;
  partId: string | null;
  itemName: string;
  unit: string | null;
  quantity: string;
  unitPrice: string;
  unitCost: string;
  lineTotal: string;
  warrantyDays: number;
  warrantyKm: number;
  warrantyTerms: string | null;
}

export interface Invoice {
  id: string;
  invoiceCode: string;
  repairOrderId: string;
  customerId: string;
  customerSnapshot: CustomerSnapshot;
  vehicleSnapshot: VehicleSnapshot;
  status: InvoiceStatus;
  subtotal: string;
  discountAmount: string;
  taxAmount: string;
  /** VAT percent of the invoice; null for invoices issued before the single VAT rate. */
  taxRate?: string | number | null;
  totalAmount: string;
  paidAmount?: string;
  balanceAmount?: string;
  issuedByName: string | null;
  issuedAt: string;
  dueDate: string | null;
  voidReason: string | null;
  voidedByName: string | null;
  voidedAt: string | null;
  version: string;
  items: InvoiceItem[];
}

export interface InvoiceIssueInput {
  repairOrderId: string | number;
  discountAmount?: string | number;
  dueDate?: string;
  requestKey?: string;
}

/** Whether an invoice can be issued for a repair order now, with the first blocking reason. */
export interface InvoiceReadiness {
  ready: boolean;
  reason?: string | null;
}

/** Handover payment rule: debt versus credit limit and what must still be collected. */
export interface HandoverReadiness {
  allowed: boolean;
  reasons: string[];
  invoiceId: number | null;
  invoiceBalance: number | string;
  customerDebt: number | string;
  creditLimit: number | string;
  minimumPayment: number | string;
  overdueInvoiceCodes: string[];
}

export interface InvoiceItemWarrantyInput {
  warrantyDays: number;
  warrantyKm: number;
  warrantyTerms?: string;
}

export interface InvoiceVoidInput {
  voidReason: string;
}

export interface Payment {
  id: string;
  transactionCode: string;
  direction: PaymentDirection;
  invoiceId: string | null;
  invoiceCode: string | null;
  inventoryDocumentId: string | null;
  documentCode: string | null;
  amount: string;
  paymentMethod: PaymentMethod;
  providerReference: string | null;
  paidAt: string;
  recordedByName: string | null;
  notes: string | null;
}

export interface PaymentReceiveInput {
  invoiceId: string | number;
  amount: string | number;
  paymentMethod: PaymentMethod;
  /** Mã giao dịch của hệ thống; bỏ trống để máy chủ tự sinh. */
  transactionCode?: string;
  /** Mã tham chiếu của ngân hàng hoặc cổng thanh toán. */
  providerReference?: string;
  notes?: string;
  requestKey?: string;
}

export interface SupplierPaymentInput {
  /** Mã giao dịch của hệ thống; bỏ trống để máy chủ tự sinh. */
  transactionCode?: string;
  inventoryDocumentId: string | number;
  amount: string | number;
  paymentMethod: PaymentMethod;
  providerReference?: string;
  notes?: string;
  requestKey?: string;
}

export interface InvoiceBalanceItem {
  invoiceId: string;
  invoiceCode: string;
  repairOrderId: string | null;
  issuedAt: string | null;
  dueDate: string | null;
  status: string;
  totalAmount: string;
  paidAmount: string;
  balanceAmount: string;
}

export interface CustomerDebtBalance {
  customerId: string;
  customerCode: string;
  customerName: string;
  phone: string | null;
  creditLimit: string;
  paymentTermDays: number;
  totalInvoiced: string;
  totalPaid: string;
  balanceAmount: string;
  invoiceCount: number;
  overdueCount: number;
  overdueAmount: string;
  nearestDueDate: string | null;
  invoices: InvoiceBalanceItem[];
}

export interface SupplierDebtBalance {
  supplierId: string;
  supplierCode: string;
  supplierName: string;
  phone: string | null;
  paymentTermDays: number;
  totalPurchased: string;
  totalPaid: string;
  balanceAmount: string;
}

/** VietQR transfer content; `payload` is the text drawn into the QR image. */
export interface VietQr {
  payload: string;
  bankName: string;
  bankBin: string;
  accountNumber: string;
  accountName: string | null;
  amount: number | string;
  description: string;
}

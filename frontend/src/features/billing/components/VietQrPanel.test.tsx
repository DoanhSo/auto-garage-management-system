import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { http, HttpResponse } from 'msw';
import { describe, expect, it, vi } from 'vitest';
import { server } from '../../../test/server';
import { envelope } from '../../../test/fixtures';
import { VietQrPanel } from './VietQrPanel';

vi.mock('qrcode', () => ({
  default: { toDataURL: vi.fn(async () => 'data:image/png;base64,UVI=') },
}));

function show(amount: number, invalidReason?: string) {
  return render(
    <QueryClientProvider client={new QueryClient()}>
      <VietQrPanel
        invoiceId="21"
        invoiceCode="INV-C70426E0"
        amount={amount}
        invalidReason={invalidReason}
      />
    </QueryClientProvider>,
  );
}

describe('VietQrPanel', () => {
  it('vẽ mã QR kèm ngân hàng, số tài khoản, số tiền và nội dung chuyển khoản', async () => {
    const asked: string[] = [];
    server.use(
      http.get('/api/v1/billing/payments/vietqr', ({ request }) => {
        asked.push(new URL(request.url).search);
        return HttpResponse.json(
          envelope({
            payload: '000201010212...6304ABCD',
            bankName: 'MB Bank',
            bankBin: '970422',
            accountNumber: '09639438720811',
            accountName: '',
            amount: 1350000,
            description: 'Thanh toan INVC70426E0 30K12345 NGUYEN VAN A',
          }),
        );
      }),
    );

    show(1350000);

    expect(await screen.findByRole('img', { name: /Mã VietQR thanh toán/ })).toHaveAttribute(
      'src',
      'data:image/png;base64,UVI=',
    );
    expect(screen.getByText('MB Bank')).toBeInTheDocument();
    expect(screen.getByText('09639438720811')).toBeInTheDocument();
    expect(screen.getByText('Thanh toan INVC70426E0 30K12345 NGUYEN VAN A')).toBeInTheDocument();
    expect(screen.queryByText('Chủ tài khoản')).not.toBeInTheDocument();
    expect(screen.getByRole('link', { name: /Tải ảnh QR/ })).toHaveAttribute(
      'download',
      'vietqr-INV-C70426E0-1350000.png',
    );
    expect(asked[0]).toContain('invoiceId=21');
    expect(asked[0]).toContain('amount=1350000');
  });

  it('số tiền không hợp lệ thì ẩn QR, nêu lý do và không gọi máy chủ', () => {
    const call = vi.fn();
    server.use(http.get('/api/v1/billing/payments/vietqr', call));

    show(9000000, 'Số tiền thu vượt số còn nợ (1.350.000 đ).');

    expect(screen.getByRole('status')).toHaveTextContent('vượt số còn nợ');
    expect(screen.queryByRole('img')).not.toBeInTheDocument();
    expect(call).not.toHaveBeenCalled();
  });

  it('máy chủ từ chối thì hiện thông báo lỗi', async () => {
    server.use(
      http.get('/api/v1/billing/payments/vietqr', () =>
        HttpResponse.json(
          { ...envelope(null, 2029), detail: 'Chưa cấu hình tài khoản nhận tiền VietQR.' },
          { status: 409 },
        ),
      ),
    );

    show(1000);

    expect(await screen.findByRole('alert')).toHaveTextContent(/tài khoản nhận tiền VietQR/);
  });
});

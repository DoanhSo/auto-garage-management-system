import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { describe, expect, it } from 'vitest';
import { server } from '../../../test/server';
import { baseHandlers } from '../../../test/fixtures';
import { VatTotals, lineVat } from './VatTotals';

describe('VatTotals', () => {
  it('tính VAT theo mức cấu hình trên từng dòng và cộng vào tổng', async () => {
    server.use(...baseHandlers());
    render(
      <QueryClientProvider client={new QueryClient()}>
        <VatTotals lineAmounts={[1000000, 250000]} totalLabel="Tổng cộng dự toán" />
      </QueryClientProvider>,
    );

    expect(await screen.findByText('VAT 8%')).toBeInTheDocument();
    expect(screen.getByText('Tổng cộng dự toán').nextSibling).toHaveTextContent(/1\.350\.000/);
  });

  it('làm tròn nửa lên về đồng', () => {
    expect(lineVat(12345, 8)).toBe(988);
    expect(lineVat(0, 8)).toBe(0);
  });
});

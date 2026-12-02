import { useUiPolicy } from '../../../shared/config/policy';
import { money } from '../../../shared/utils/format';

/** VAT on one line, rounded half-up to whole dong (same rule as the server). */
export function lineVat(amount: number, ratePercent: number) {
  return amount > 0 ? Math.round((amount * ratePercent) / 100) : 0;
}

/** Pre-tax subtotal, VAT at the configured rate and the total the customer will see on the estimate. */
export function VatTotals({
  lineAmounts,
  totalLabel,
}: {
  lineAmounts: number[];
  totalLabel: string;
}) {
  const { data: policy } = useUiPolicy();
  const rate = policy?.vatRatePercent ?? 0;
  const subtotal = lineAmounts.reduce((sum, amount) => sum + amount, 0);
  const vat = lineAmounts.reduce((sum, amount) => sum + lineVat(amount, rate), 0);
  return (
    <div className="estimate-totals">
      <div className="estimate-subtotal">
        <span>Tạm tính</span>
        <span>{money(subtotal)}</span>
      </div>
      <div className="estimate-subtotal">
        <span>VAT {rate}%</span>
        <span>{money(vat)}</span>
      </div>
      <div className="estimate-total">
        <span>{totalLabel}</span>
        <span>{money(subtotal + vat)}</span>
      </div>
    </div>
  );
}

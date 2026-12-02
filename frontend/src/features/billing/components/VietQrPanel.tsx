import { useEffect, useState } from 'react';
import QRCode from 'qrcode';
import { Download } from 'lucide-react';
import { errorMessage } from '../../../shared/api/errors';
import { Loading } from '../../../shared/components/ui';
import { money } from '../../../shared/utils/format';
import { useVietQrQuery } from '../hooks/useBilling';

/**
 * QR for the customer to scan with any banking app: account, amount and transfer note are pre-filled.
 * The image is drawn in the browser; nothing is sent to a third-party QR service.
 */
export function VietQrPanel({
  invoiceId,
  invoiceCode,
  amount,
  invalidReason,
}: {
  invoiceId: string | number;
  invoiceCode: string;
  amount: number;
  /** Set when the amount typed in the form cannot be collected; the QR is hidden. */
  invalidReason?: string;
}) {
  const valid = !invalidReason && Number.isInteger(amount) && amount > 0;
  const qr = useVietQrQuery(invoiceId, amount, valid);
  const [image, setImage] = useState<string>();
  const payload = valid ? qr.data?.payload : undefined;

  useEffect(() => {
    let cancelled = false;
    if (!payload) return;
    QRCode.toDataURL(payload, { errorCorrectionLevel: 'M', margin: 2, width: 260 })
      .then((url) => {
        if (!cancelled) setImage(url);
      })
      .catch(() => {
        if (!cancelled) setImage(undefined);
      });
    return () => {
      cancelled = true;
    };
  }, [payload]);

  if (!valid) {
    return (
      <div className="vietqr-panel vietqr-panel-empty" role="status">
        {invalidReason ?? 'Nhập số tiền là số đồng nguyên lớn hơn 0 để tạo mã QR.'}
      </div>
    );
  }
  if (qr.isError) {
    return (
      <div className="vietqr-panel vietqr-panel-empty" role="alert">
        {errorMessage(qr.error)}
      </div>
    );
  }
  if (!qr.data || !image || !payload) {
    return (
      <div className="vietqr-panel vietqr-panel-empty">
        <Loading label="Đang tạo mã QR…" />
      </div>
    );
  }

  const info = qr.data;
  return (
    <div className="vietqr-panel" aria-label="Mã QR chuyển khoản">
      <img
        className="vietqr-image"
        src={image}
        alt={`Mã VietQR thanh toán ${money(info.amount)}`}
      />
      <div className="vietqr-info">
        <dl className="vietqr-fields">
          <div>
            <dt>Ngân hàng</dt>
            <dd>{info.bankName}</dd>
          </div>
          <div>
            <dt>Số tài khoản</dt>
            <dd className="vietqr-strong">{info.accountNumber}</dd>
          </div>
          {info.accountName ? (
            <div>
              <dt>Chủ tài khoản</dt>
              <dd>{info.accountName}</dd>
            </div>
          ) : null}
          <div>
            <dt>Số tiền</dt>
            <dd className="vietqr-strong">{money(info.amount)}</dd>
          </div>
          <div>
            <dt>Nội dung</dt>
            <dd>{info.description}</dd>
          </div>
        </dl>
        <a
          className="button button-secondary button-sm"
          href={image}
          download={`vietqr-${invoiceCode}-${Number(info.amount)}.png`}
        >
          <Download size={15} /> Tải ảnh QR
        </a>
        <p className="field-hint">
          Khách quét bằng app ngân hàng. Sau khi thấy tiền về tài khoản, bấm Ghi nhận thanh toán.
        </p>
      </div>
    </div>
  );
}

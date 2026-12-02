import { useCallback, useEffect, useRef, useState } from 'react';
import { Camera, RotateCcw } from 'lucide-react';
import { Button, FormError, Sheet } from './ui';

const JPEG_QUALITY = 0.9;

/** Tên tệp ảnh chụp theo giờ máy: anh-chup-YYYYMMDD-HHmmss.jpg */
export function capturedFileName(now: Date = new Date()) {
  const pad = (n: number) => String(n).padStart(2, '0');
  const date = `${now.getFullYear()}${pad(now.getMonth() + 1)}${pad(now.getDate())}`;
  const time = `${pad(now.getHours())}${pad(now.getMinutes())}${pad(now.getSeconds())}`;
  return `anh-chup-${date}-${time}.jpg`;
}

/** Trình duyệt có hỗ trợ mở camera trực tiếp không (cần localhost hoặc HTTPS). */
export function canUseCameraStream() {
  return typeof navigator !== 'undefined' && Boolean(navigator.mediaDevices?.getUserMedia);
}

function cameraErrorMessage(error: unknown) {
  const name = error instanceof DOMException || error instanceof Error ? error.name : '';
  if (name === 'NotAllowedError' || name === 'SecurityError') {
    return 'Trình duyệt chưa cho phép dùng camera. Hãy cấp quyền camera cho trang này, hoặc bấm "Chọn ảnh từ máy".';
  }
  if (name === 'NotFoundError' || name === 'OverconstrainedError') {
    return 'Không tìm thấy camera trên thiết bị này. Hãy bấm "Chọn ảnh từ máy".';
  }
  if (name === 'NotReadableError') {
    return 'Camera đang được ứng dụng khác sử dụng. Hãy tắt ứng dụng đó rồi thử lại.';
  }
  return 'Không mở được camera. Hãy thử lại hoặc bấm "Chọn ảnh từ máy".';
}

function CameraBody({
  onCapture,
  onClose,
  onFallback,
}: {
  onCapture: (file: File) => void;
  onClose: () => void;
  onFallback: () => void;
}) {
  const videoRef = useRef<HTMLVideoElement>(null);
  const streamRef = useRef<MediaStream | null>(null);
  const [error, setError] = useState<string>();
  const [ready, setReady] = useState(false);
  const [shot, setShot] = useState<{ blob: Blob; url: string } | null>(null);

  const stopStream = useCallback(() => {
    streamRef.current?.getTracks().forEach((track) => track.stop());
    streamRef.current = null;
  }, []);

  useEffect(() => {
    let cancelled = false;
    navigator.mediaDevices
      .getUserMedia({ video: { facingMode: 'environment' }, audio: false })
      .then((stream) => {
        if (cancelled) {
          stream.getTracks().forEach((track) => track.stop());
          return;
        }
        streamRef.current = stream;
        const video = videoRef.current;
        if (video) {
          video.srcObject = stream;
          void video.play?.()?.catch(() => undefined);
        }
        setReady(true);
      })
      .catch((err: unknown) => {
        if (!cancelled) setError(cameraErrorMessage(err));
      });
    return () => {
      cancelled = true;
      stopStream();
    };
  }, [stopStream]);

  useEffect(() => () => (shot ? URL.revokeObjectURL(shot.url) : undefined), [shot]);

  function takePhoto() {
    const video = videoRef.current;
    if (!video) return;
    const canvas = document.createElement('canvas');
    canvas.width = video.videoWidth || 1280;
    canvas.height = video.videoHeight || 720;
    canvas.getContext('2d')?.drawImage(video, 0, 0, canvas.width, canvas.height);
    canvas.toBlob(
      (blob) => {
        if (blob) setShot({ blob, url: URL.createObjectURL(blob) });
        else setError('Không chụp được ảnh. Hãy thử lại.');
      },
      'image/jpeg',
      JPEG_QUALITY,
    );
  }

  function acceptPhoto() {
    if (!shot) return;
    onCapture(new File([shot.blob], capturedFileName(), { type: 'image/jpeg' }));
    stopStream();
    onClose();
  }

  return (
    <div className="camera-capture">
      <FormError message={error} />
      <div className="camera-capture-frame">
        <video
          ref={videoRef}
          className={shot ? 'is-hidden' : undefined}
          autoPlay
          muted
          playsInline
          aria-label="Hình từ camera"
        />
        {shot && <img src={shot.url} alt="Ảnh vừa chụp" />}
      </div>
      <div className="form-actions">
        {error && (
          <Button
            type="button"
            onClick={() => {
              stopStream();
              onFallback();
            }}
          >
            Chọn ảnh từ máy
          </Button>
        )}
        {shot ? (
          <>
            <Button type="button" onClick={() => setShot(null)}>
              <RotateCcw size={16} /> Chụp lại
            </Button>
            <Button type="button" variant="primary" onClick={acceptPhoto}>
              Dùng ảnh
            </Button>
          </>
        ) : (
          <Button type="button" variant="primary" disabled={!ready} onClick={takePhoto}>
            <Camera size={16} /> Chụp
          </Button>
        )}
      </div>
    </div>
  );
}

/** Cửa sổ chụp ảnh bằng camera; đóng cửa sổ thì camera tắt. */
export function CameraCaptureModal({
  open,
  onClose,
  onCapture,
  onFallback,
}: {
  open: boolean;
  onClose: () => void;
  onCapture: (file: File) => void;
  onFallback: () => void;
}) {
  return (
    <Sheet
      open={open}
      title="Chụp ảnh"
      description="Hướng camera vào xe hoặc bộ phận cần chụp rồi bấm Chụp."
      onClose={onClose}
      placement="center"
      size="md"
    >
      {open && <CameraBody onCapture={onCapture} onClose={onClose} onFallback={onFallback} />}
    </Sheet>
  );
}

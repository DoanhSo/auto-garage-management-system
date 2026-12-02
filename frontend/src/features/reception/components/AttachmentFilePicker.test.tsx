import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { AttachmentFilePicker } from './AttachmentFilePicker';
import { capturedFileName } from '../../../shared/components/CameraCaptureModal';

const stop = vi.fn();
const originalMediaDevices = Object.getOwnPropertyDescriptor(navigator, 'mediaDevices');

function setMediaDevices(value: unknown) {
  Object.defineProperty(navigator, 'mediaDevices', { configurable: true, value });
}

beforeEach(() => {
  stop.mockReset();
  Object.assign(URL, {
    createObjectURL: vi.fn(() => 'blob:preview'),
    revokeObjectURL: vi.fn(),
  });
  vi.spyOn(HTMLMediaElement.prototype, 'play').mockResolvedValue(undefined);
  vi.spyOn(HTMLCanvasElement.prototype, 'getContext').mockReturnValue({
    drawImage: vi.fn(),
  } as unknown as CanvasRenderingContext2D);
  vi.spyOn(HTMLCanvasElement.prototype, 'toBlob').mockImplementation((callback) =>
    callback(new Blob(['jpeg'], { type: 'image/jpeg' })),
  );
});

afterEach(() => {
  if (originalMediaDevices) Object.defineProperty(navigator, 'mediaDevices', originalMediaDevices);
  else delete (navigator as { mediaDevices?: unknown }).mediaDevices;
});

describe('AttachmentFilePicker – chụp ảnh', () => {
  it('chụp bằng camera thì thêm ảnh JPEG và tắt camera khi xong', async () => {
    setMediaDevices({
      getUserMedia: vi.fn().mockResolvedValue({ getTracks: () => [{ stop }] }),
    });
    const onChange = vi.fn();
    const existing = new File(['a'], 'cu.pdf', { type: 'application/pdf' });
    render(<AttachmentFilePicker files={[existing]} onChange={onChange} />);

    fireEvent.click(screen.getByRole('button', { name: /Chụp ảnh/ }));
    const shoot = await screen.findByRole('button', { name: /^Chụp$/ });
    await waitFor(() => expect(shoot).toBeEnabled());
    fireEvent.click(shoot);
    fireEvent.click(await screen.findByRole('button', { name: 'Dùng ảnh' }));

    expect(onChange).toHaveBeenCalledTimes(1);
    const [files] = onChange.mock.calls[0] as [File[]];
    expect(files).toHaveLength(2);
    expect(files[0]).toBe(existing);
    expect(files[1].type).toBe('image/jpeg');
    expect(files[1].name).toMatch(/^anh-chup-\d{8}-\d{6}\.jpg$/);
    expect(stop).toHaveBeenCalled();
  });

  it('bị từ chối quyền camera thì báo lỗi tiếng Việt và cho chọn ảnh từ máy', async () => {
    const denied = Object.assign(new Error('denied'), { name: 'NotAllowedError' });
    setMediaDevices({ getUserMedia: vi.fn().mockRejectedValue(denied) });
    render(<AttachmentFilePicker files={[]} onChange={vi.fn()} />);
    const fallback = screen.getByLabelText('Chụp ảnh bằng camera thiết bị');
    const click = vi.spyOn(fallback, 'click');

    fireEvent.click(screen.getByRole('button', { name: /Chụp ảnh/ }));

    expect(await screen.findByText(/chưa cho phép dùng camera/)).toBeInTheDocument();
    fireEvent.click(screen.getByRole('button', { name: 'Chọn ảnh từ máy' }));
    expect(click).toHaveBeenCalled();
  });

  it('không có camera trực tiếp thì mở ô chọn ảnh có capture', () => {
    setMediaDevices(undefined);
    const onChange = vi.fn();
    render(<AttachmentFilePicker files={[]} onChange={onChange} />);
    const fallback = screen.getByLabelText('Chụp ảnh bằng camera thiết bị');
    expect(fallback).toHaveAttribute('capture', 'environment');
    const click = vi.spyOn(fallback, 'click');

    fireEvent.click(screen.getByRole('button', { name: /Chụp ảnh/ }));
    expect(click).toHaveBeenCalled();
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument();

    const photo = new File(['p'], 'IMG_1.jpg', { type: 'image/jpeg' });
    fireEvent.change(fallback, { target: { files: [photo] } });
    expect(onChange).toHaveBeenCalledWith([photo]);
  });

  it('đặt tên ảnh chụp theo ngày giờ', () => {
    expect(capturedFileName(new Date(2026, 10, 24, 9, 5, 7))).toBe('anh-chup-20261124-090507.jpg');
  });
});

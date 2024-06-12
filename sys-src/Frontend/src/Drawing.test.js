import { render, fireEvent } from '@testing-library/svelte';
import { expect, test, beforeEach, vi, describe } from 'vitest';
import { createCanvas } from 'canvas';

import Drawing from './Drawing.svelte';

function createCanvasMock() {
  const canvas = createCanvas();
  const ctx = canvas.getContext('2d');

  // Add any additional mock methods if needed
  ctx.fillRect = vi.fn();
  ctx.lineTo = vi.fn();
  ctx.stroke = vi.fn();
  ctx.beginPath = vi.fn();
  ctx.moveTo = vi.fn();
  ctx.clearRect = vi.fn();
  ctx.drawImage = vi.fn();

  return { canvas, ctx };
}

describe("Drawing", () => {
  beforeEach(() => {
    const { canvas } = createCanvasMock();
    const originalCreateElement = document.createElement;
  
    vi.spyOn(document, 'createElement').mockImplementation((element) => {
      if (element === 'canvas') {
        return canvas;
      }
      return originalCreateElement.call(document, element);
    });

    HTMLAnchorElement.prototype.click = vi.fn();
  });

  test('should draw something on the canvas', () => {
    const { container } = render(Drawing);
    const canvas = container.querySelector('canvas');
    const ctx = canvas.getContext('2d');
    
    // Perform some actions on the component that triggers canvas drawing
    fireEvent.mouseDown(canvas, { clientX: 50, clientY: 50 });
    fireEvent.mouseMove(canvas, { clientX: 100, clientY: 100 });
    fireEvent.mouseUp(canvas);
    
    // Now check if the canvas drawing methods were called as expected
    expect(ctx.lineTo).toHaveBeenCalled();
    expect(ctx.stroke).toHaveBeenCalled();
  });
  
  test('should switch to eraser', async () => {
    const { getByText, container } = render(Drawing);
    const eraserButton = getByText('Eraser');
    const canvas = container.querySelector('canvas');
    const ctx = canvas.getContext('2d');
    
    await fireEvent.click(eraserButton);
    fireEvent.mouseDown(canvas, { clientX: 50, clientY: 50 });
    fireEvent.mouseMove(canvas, { clientX: 100, clientY: 100 });
    fireEvent.mouseUp(canvas);
    
    expect(ctx.strokeStyle).toBe('#ffffff');
    expect(ctx.lineWidth).toBe(10);
    expect(ctx.lineTo).toHaveBeenCalled();
    expect(ctx.stroke).toHaveBeenCalled();
  });
  
  test('should save the image', async () => {
    const { getByText, container } = render(Drawing);
    const saveButton = getByText('Save');
    const canvas = container.querySelector('canvas');
    
    // Mock the toDataURL method
    const toDataURLMock = vi.fn().mockReturnValue('data:image/png;base64,test');
    canvas.toDataURL = toDataURLMock;
    
    await fireEvent.click(saveButton);
    
    expect(toDataURLMock).toHaveBeenCalled();
  });
  
  test('should send the image', async () => {
    const { getByText, container } = render(Drawing);
    const sendButton = getByText('Send');
    const canvas = container.querySelector('canvas');
    
    // Mock the toBlob method
    const toBlobMock = vi.fn().mockImplementation((callback) => callback(new Blob()));
    canvas.toBlob = toBlobMock;
    
    // Mock fetch
    global.fetch = vi.fn().mockResolvedValue({ ok: true });
    
    await fireEvent.click(sendButton);
    
    expect(toBlobMock).toHaveBeenCalled();
    expect(fetch).toHaveBeenCalledWith(
      'https://your-post-url.com/upload',
      expect.objectContaining({
        method: 'POST',
        body: expect.any(FormData)
      })
    );
  });
  
  test('should undo drawing', async () => {
    const { getByText, container } = render(Drawing);
    const undoButton = getByText('Undo');
    const canvas = container.querySelector('canvas');
    const ctx = canvas.getContext('2d');
    
    await fireEvent.click(undoButton);
    
    expect(ctx.clearRect).toHaveBeenCalled();
  });
});

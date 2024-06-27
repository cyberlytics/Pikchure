import { render, fireEvent } from '@testing-library/svelte';
import { expect, test, beforeEach, vi, describe, waitFor } from 'vitest';
import { createCanvas } from 'canvas';

import Drawing from './Drawing.svelte';
import App from './App.svelte'

function createCanvasMock() {
  const canvas = createCanvas();
  const ctx = canvas.getContext('2d');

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

  let component;

  beforeEach(() => {
    document.data = { username: 'testUser' };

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

    fireEvent.mouseDown(canvas, { clientX: 50, clientY: 50 });
    fireEvent.mouseMove(canvas, { clientX: 100, clientY: 100 });
    fireEvent.mouseUp(canvas);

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
  
  test('should undo drawing', async () => {
    const { getByText, container } = render(Drawing);
    const undoButton = getByText('Undo');
    const canvas = container.querySelector('canvas');
    const ctx = canvas.getContext('2d');
    
    await fireEvent.click(undoButton);
    
    expect(ctx.clearRect).toHaveBeenCalled();
  });

  test('should send the image', async () => {
    // Render components and set up canvas
    const component = render(App);
    const { container } = render(Drawing);
    const sendButton = component.getByText('Run');
    const canvas = container.querySelector('canvas');

    // Mock the toBlob method
    const toBlobMock = vi.fn().mockImplementation((callback) => callback(new Blob()));
    canvas.toBlob = toBlobMock;
  
    // Mock fetch
    const mockResponse = {
      ok: true,
      json: vi.fn().mockResolvedValue({ image: "b'base64image'" })
    };
    global.fetch = vi.fn().mockResolvedValue(mockResponse);
  
    await fireEvent.click(sendButton);
  
    await vi.waitFor(() => {
      expect(toBlobMock).toHaveBeenCalled();
      expect(fetch).toHaveBeenCalledWith(
        'http://127.0.0.1:5000/generateImage',
        expect.objectContaining({
          method: 'POST',
          body: expect.any(String)
        })
      );
    });
  });
});

<script>
  import { onMount } from 'svelte';
  import { writable, get } from 'svelte/store';

  let canvas;
  let ctx;
  let drawing = false;
  let currentTool = 'pen';
  export var history = writable([]);
  export var historyIndex = writable(-1);

  var historyIndexContent = 0;
  const unsubscribeHistoryIndex = historyIndex.subscribe((value) => historyIndexContent = value)

  var historyContent = 0;
  const unsubscribeHistory = history.subscribe((value) => historyContent = value)

  onMount(() => {
    ctx = canvas.getContext('2d');
    canvas.width = 300; // Set the width of the canvas
    canvas.height = 300; // Set the height of the canvas

    // Optional: Set canvas background color
    ctx.fillStyle = 'white';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
  });

  function startDrawing(event) {
    drawing = true;
    addHistory();
    draw(event);
  }

  function stopDrawing() {
    drawing = false;
    ctx.beginPath();
    addHistory();
  }

  function draw(event) {
    if (!drawing) return;

    const rect = canvas.getBoundingClientRect();
    const x = event.clientX - rect.left;
    const y = event.clientY - rect.top;

    if (currentTool === 'pen') {
      ctx.lineWidth = 2; // Set line width
      ctx.lineCap = 'round'; // Set line cap
      ctx.strokeStyle = 'black'; // Set line color
    } else if (currentTool === 'eraser') {
      ctx.lineWidth = 10; // Eraser width
      ctx.strokeStyle = 'white'; // Eraser color
    }

    ctx.lineTo(x, y);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(x, y);
  }

  function usePen() {
    currentTool = 'pen';
  }

  function useEraser() {
    currentTool = 'eraser';
  }

  function saveImage() {
    const link = document.createElement('a');
    link.download = 'drawing.png';
    link.href = canvas.toDataURL('image/png');
    link.click();
  }

  async function sendImage() {
    canvas.toBlob(async (blob) => {
      const formData = new FormData();
      formData.append('image', blob, 'drawing.png');

      try {
        const response = await fetch('https://your-post-url.com/upload', {
          method: 'POST',
          body: formData
        });

        if (response.ok) {
          console.log('Image uploaded successfully');
        } else {
          console.error('Image upload failed');
        }
      } catch (error) {
        console.error('Error uploading image:', error);
      }
    }, 'image/png');
  }

  function addHistory() {
    console.log(historyContent);
    // Add the current state of the canvas to the history
    history.update(historyArray => {
      if (historyIndexContent > -1) {
        historyArray = historyArray.slice(0, historyIndexContent + 1);
      }
      return [...historyArray, canvas.toDataURL()];
    });
    historyIndex.update((n) => n + 1);
  }

  function undo() {
    historyIndex.update(index => {
      if (index > 0) {
        restoreCanvas(historyContent[index - 2]);
        return index - 2;
      }
      else {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
      }
      return index;
    });
  }

  function restoreCanvas(dataUrl) {
    const img = new Image();
    img.src = dataUrl;
    img.onload = () => {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.drawImage(img, 0, 0);
    };
  }
</script>

<style>
  canvas {
    border: 1px solid rgb(57, 56, 56);
    cursor: crosshair;
  }
  .toolbar {
    margin-bottom: 10px;
  }
  .toolbar button {
    margin-right: 5px;
    color: white;
  }
</style>

<main>
  <div class="toolbar">
    <button on:click={usePen}>Pen</button>
    <button on:click={useEraser}>Eraser</button>
    <button on:click={saveImage}>Save</button>
    <button on:click={sendImage}>Send</button>
    <button on:click={undo}>Undo</button>
  </div>
  
  <canvas
    bind:this={canvas}
    on:mousedown={startDrawing}
    on:mouseup={stopDrawing}
    on:mouseout={stopDrawing}
    on:blur={stopDrawing}
    on:mousemove={draw}
    data-testid="canvas"
  ></canvas>
</main>

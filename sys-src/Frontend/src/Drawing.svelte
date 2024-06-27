<script>
  import { onMount, createEventDispatcher } from 'svelte';
  import { writable, get } from 'svelte/store';
  import Tailwind from './Tailwind.svelte';
  import { faSave, faUndo, faPen, faEraser, faTrash } from '@fortawesome/free-solid-svg-icons';
  import { FontAwesomeIcon } from '@fortawesome/svelte-fontawesome';
  let image = "";
  let canvas;
  let ctx;
  let drawing = false;
  let currentTool = 'pen';
  export const url = window.location.host;
  export var history = writable([]);
  export var historyIndex = writable(-1);

  const dispatch = createEventDispatcher();

  var historyIndexContent = 0;
  const unsubscribeHistoryIndex = historyIndex.subscribe((value) => historyIndexContent = value);

  var historyContent = 0;
  const unsubscribeHistory = history.subscribe((value) => historyContent = value);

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

  export async function sendImage(seed, gamma, prompt, username) {
  canvas.toBlob(async (blob) => {
    const formData = new FormData();

    // Convert blob to base64 encoded string
    const reader = new FileReader();
    reader.readAsDataURL(blob);
    reader.onloadend = async () => {
      const base64String = reader.result.split(',')[1]; // Extract base64 string      
      let input_image = base64String;      
      try {
        const response = await fetch("/generateImage", {   
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({input_image, prompt, gamma, seed, username})
        });

        if (response.ok) {
          console.log('Image uploaded successfully');
          const responseData = await response.json();
          console.log('Received Image:', responseData.image)
          let base64Image = responseData.image;
          if (base64Image.startsWith("b'") && base64Image.endsWith("'")) {
              base64Image = base64Image.slice(2, -1);
          }
          dispatch('imageGenerated', { image: base64Image }); // Pass the image data
        } else {
          console.error('Image upload failed');
        }
      } catch (error) {
        console.error('Error uploading image:', error);
      }
    };
  }, 'image/png');
}

  function addHistory() {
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

  function deleteSketch(){
    ctx.clearRect(0,0,canvas.width, canvas.height);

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
  .toolbar button {
    margin-right: 5px;
  }
</style>

<Tailwind/>

<main class="flex flex-col items-center mt-1">
  <div class="border-2 border-gray-500 rounded-sm">
  <canvas
    bind:this={canvas}
    on:mousedown={startDrawing}
    on:mouseup={stopDrawing}
    on:mouseout={stopDrawing}
    on:blur={stopDrawing}
    on:mousemove={draw}
    class="bg-white cursor-crosshair"
    data-testid="canvas"
    style="width: 300px; height: 300px;"
  ></canvas>
  </div>

  <div class="toolbar mt-4 flex" style="width: 355px;">
    <button 
      on:click={usePen}
      class="flex-1 px-3 py-2 active:scale-90 text-white rounded flex items-center justify-center"
      class:bg-green-500={currentTool === 'pen'}
      class:hover:bg-green-600={currentTool === 'pen'}
      class:bg-blue-500={currentTool !== 'pen'}
      class:hover:bg-blue-600={currentTool !== 'pen'}
    >
      <FontAwesomeIcon icon={faPen} class="mr-2" /> Pen
    </button>
    <button 
      on:click={useEraser}
      class="flex-1 px-3 py-2 active:scale-90 text-white rounded flex items-center justify-center"
      class:bg-green-500={currentTool === 'eraser'}
      class:hover:bg-green-600={currentTool === 'eraser'}
      class:bg-blue-500={currentTool !== 'eraser'}
      class:hover:bg-blue-600={currentTool !== 'eraser'}
    >
      <FontAwesomeIcon icon={faEraser} class="mr-2" /> Eraser
    </button>
    <button 
      on:click={saveImage}
      class="flex-1 px-4 py-2 active:scale-90 bg-gray-500 hover:bg-gray-600 text-white rounded flex items-center justify-center"
    >
      <FontAwesomeIcon icon={faSave} class="mr-2" /> Save
    </button>
    <button 
      on:click={undo}
      class="flex-1 px-3 py-2 active:scale-90 bg-gray-500 hover:bg-gray-600 text-white rounded flex items-center justify-center"
    >
    <FontAwesomeIcon icon={faUndo} class="mr-2" /> Undo
    </button>

    <button 
    on:click={deleteSketch}
    class="flex-1 px-3 py-2 active:scale-90 bg-gray-500 hover:bg-gray-600 text-white rounded flex items-center justify-center"
    >
    <FontAwesomeIcon icon={faTrash} class="mr-2" /> Clear
    </button>

  </div>
</main>



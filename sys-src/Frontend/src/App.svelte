<script>
	import Drawing from './Drawing.svelte';
	import Tailwindcss from "./Tailwind.svelte";
    import Navbar from "./Navbar.svelte";
    import { faDownload } from '@fortawesome/free-solid-svg-icons';
    import { FontAwesomeIcon } from '@fortawesome/svelte-fontawesome';

    export let username = document.data.username;
    let sendImageComponent;

	///Selection Drawing styles
	let drawing_styles =[
        {label: "Cinematic",
        value: "cinematic still {prompt} . emotional, harmonious, vignette, highly detailed, high budget, bokeh, cinemascope, moody, epic, gorgeous, film grain, grainy",
    },
    {
        label: "3D Model",
        value: "professional 3d model {prompt} . octane render, highly detailed, volumetric, dramatic lighting",
    },
    {
        label: "Anime",
        value: "anime artwork {prompt} . anime style, key visual, vibrant, studio anime,  highly detailed",
    },
    {
        label: "Digital Art",
        value: "concept art {prompt} . digital artwork, illustrative, painterly, matte painting, highly detailed",
    },
    {
        label: "Photographic",
        value: "cinematic photo {prompt} . 35mm photograph, film, bokeh, professional, 4k, highly detailed",
    },
    {
        label: "Pixel art",
        value: "pixel-art {prompt} . low-res, blocky, pixel art style, 8-bit graphics",
    },
    {
        label: "Fantasy art",
        value: "ethereal fantasy concept art of  {prompt} . magnificent, celestial, ethereal, painterly, epic, majestic, magical, fantasy art, cover art, dreamy",
    },
    {
        label: "Neonpunk",
        value: "neonpunk style {prompt} . cyberpunk, vaporwave, neon, vibes, vibrant, stunningly beautiful, crisp, detailed, sleek, ultramodern, magenta highlights, dark purple shadows, high contrast, cinematic, ultra detailed, intricate, professional",
    },
    {
        label: "Manga",
        value: "manga style {prompt} . vibrant, high-energy, detailed, iconic, Japanese comic style",
    },
	];

	let selected_drawing_style


    //Selection Prompt styles
	let prompt_styles =[
		{value:"1", label:"Prompt Style1"},
		{value:"2", label:"Prompt Style2"},
		{value:"3", label:"Prompt Style3"}
	];

	let selected_prompt_style


    //Seeding
	let seed_value = 42;
    let sketch_guidance = 0.5;
    let prompt = "";



    //Commands
	function RunCommand(){

	}

	function RandomCommand(){
		seed_value= Math.floor(Math.random() * (1000)) + 1;
	}


    //

    // document.addEventListener('DOMContentLoaded', function () {
    //         const rangeInput = document.getElementById('guidance_range');
    //         const rangeLabel = document.getElementById('guidance_label');

    //         // Update the label with the initial value
    //         rangeLabel.textContent = `${rangeInput.value}`;

            // Event listener for input change
        //     rangeInput.addEventListener('input', function () {
        //         rangeLabel.textContent = `${rangeInput.value}`;
        //     });
        // });

    let generatedImage = '';

    function handleImageGenerated(event) {
        generatedImage = `data:image/png;base64,${event.detail.image}`;
    }

    function downloadImage(){
        if (!generatedImage) {
            return;
        }

        const link = document.createElement('a');
        link.href = generatedImage;
        link.download = 'generatedImage.png';
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
    }
    

</script>

<Tailwindcss/>


<main>
    
    <div class ="grid grid-cols-12 grid-rows-7 gap-4 h-screen">
        <div class="row-start-1">
            <Navbar/>
        </div>
        
        {#if generatedImage}
            <img src={generatedImage} class="styled-image rounded col-start-8 row-start-2 row-span-3 col-span-4" alt="Generated" />
            <div class="toolbar mt-4 flex col-start-8 row-start-3" style="width: 296px; height:50px; margin-top:135px">

                <button 
                on:click={downloadImage}
                class="flex-1 px-3 py-2 active:scale-90 bg-gray-500 hover:bg-gray-600 text-white rounded flex items-center justify-center"
                >
                <FontAwesomeIcon icon={faDownload} class="mr-2" /> Download
                </button>
            </div>
        {/if}

        <!-- Drawing:    -->
		<div class="col-start-2 col-span-3 row-start-2 row-span-2" >
			<Drawing on:imageGenerated={handleImageGenerated} bind:this={sendImageComponent}/>
		</div>       

        <!-- Run Button -->
        <div class="col-start-6 row-start-3">
            <button on:click={sendImageComponent.sendImage(seed_value, sketch_guidance, selected_drawing_style.replace("{prompt}", prompt), username)} class=" font-mono bg-gray-600 rounded-lg px-6 text-lg font-semibold text-white shadow-md
                hover:bg-gray-600/95 active:scale-95 active:transition-all">Run</button>
        </div>

        <!-- Instructions -->
        <div class="bg-gray-600 col-start-8 row-start-5 col-span-3 row-span-3 ">
            <div class="p-4">
                <h2 class="text-white">Instructions:</h2>
                <ul class="list-disc text-white pl-4">
                    <li>Enter a text prompt (e.g. cat)</li>
                    <li>Start sketching</li>
                    <li>Change the image style using a style template</li>
                    <li>Adjust the effect of sketch guidance using the slider</li>
                    <li>Try different seeds to generate different results</li>
                    <li>Save your sketch to refine it later</li>
                    <li>Download generated Image</li>
                </ul>
            </div>
        </div>

        <!-- Prompt  -->
        <div class="bg-gray-600 col-start-2 row-start-5 col-span-3 row-span-1 flex items-center rounded">
            <label for="prompt" id="PromptLabel" class="text-white mr-2">Prompt:</label>
            <input id="prompt" type="text" bind:value={prompt} class="border-2 border-white p-2 rounded">
        </div>

        <!-- Drawing Style  -->
        <div class="bg-gray-600 rounded col-start-2 row-start-6 col-span-2 row-span-1 flex items-center style">
            <div class="text-white mr-2">Style:</div> 
            <select bind:value={selected_drawing_style} class="border-2 p-2 rounded">
                {#each drawing_styles as style}
    			<option value={style.value}>{style.label}</option>
  				{/each}
            </select>
        </div>

        <!-- Prompt Style  -->
        <div class="rounded bg-gray-600 col-start-4 row-start-6 col-span-2 row-span-1 flex items-center prompt-template w-full">
            <div class="mr-2 text-white">Prompt Style Template:</div>
            <div class="w-full h-full  border-2 p-2 rounded text-white w-full break-words">
				{selected_drawing_style}.value
            </div>
        </div>

        <!-- Sketch Guidance  -->
        <div class="flex gap-4 rounded bg-gray-600 col-start-2 row-start-7 col-span-2 flex flex-col">
			 <div class ="flex gap-4"> 
				<label for="guidance_range" class="text-white mr-2">Sketch guidance:</label>
				<span data-testid="guidance_label" id="guidance_label" class="range-label text-white">{sketch_guidance}</span>
			</div> 
            
          <input type="range" id="guidance_range" bind:value={sketch_guidance}  min="0" max="1" step="0.01"> 
        </div>

        

        <!-- Seeding  -->
        <div class="bg-gray-600 rounded col-start-4 row-start-7 col-span-2 grid grid-cols-2 gap-4">
			<div class="flex flex-col gap-4">
				<div for="Seed" class="mr-2 text-white">Seed:</div>
		
				<input data-testid="seed_value" id="Seed" bind:value={seed_value} type="number">
			</div>
            <div class="py-8" >
				<button on:click={RandomCommand} class="active:scale-90 bg-gray-700 hover:bg-dark/90 text-white rounded active:transition-all">Random</button>
			</div>
			
        </div>




	</div>	
</main>

<style>
	main{
		background-color: #1a202c;
	}
	
</style>
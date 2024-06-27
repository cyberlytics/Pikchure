<script>
    import { onMount } from "svelte";
	import Tailwindcss from "./Tailwind.svelte";
    import Navbar from "./Navbar.svelte";

    let data = null;
    let username = document.data.username;
    const url = window.location.host;

    onMount(async () => {
        try 
        {
            console.log(url);
            const response = await fetch("/gallery", {
                headers: {"Content-Type": "application/json"},
                method: 'POST',
                body: JSON.stringify({
                    "username": username,
                })
            });

            if (response.ok) {
                data = await response.json();

                for (const dataElement of data)
                {
                    // Remove `b'` from start and `'` from end of string 
                    dataElement["input_image"] = dataElement["inputImage"];
                    dataElement["output_image"] = dataElement["outputImage"].slice(2, -1);                    
                }
            }
            
            else 
            {
                console.error('Error getting gallery images: ', response.status);
            }
        } 
        
        catch (error) 
        {
            console.error('Error getting gallery images: ', error);
        }
    });
</script>

<Tailwindcss/>

<main>
    <div class ="grid grid-cols-12 gap-4">
        <Navbar/>
        {#if data != null}
            {#each data as dataElement}
    		    <img src="data:image/png;base64,{dataElement["input_image"]}" class="styled-image rounded col-start-2 row-span-3 col-span-3" alt="User drawing"/>
                <div class="bg-gray-600 col-start-5 col-span-4">
                    <div class="p-4 space-y-4">
                        <div>
                            <h2 class="text-white">Prompt:</h2>
                            <p class="text-white">{dataElement["prompt"]}</p>
                        </div>
                        <div>
                            <h2 class="text-white">Style:</h2>
                            <p class="text-white">{dataElement["style"]}</p>
                        </div>
                        <div>
                            <h2 class="text-white">Prompt Style Template:</h2>
                            <p class="text-white">{dataElement["promptStyleTemplate"]}</p>
                        </div>
                        <div>
                            <h2 class="text-white">Sketch Guidance:</h2>
                            <p class="text-white">{dataElement["gamma"]}</p>
                        </div>
                        <div>
                            <h2 class="text-white">Seed:</h2>
                            <p class="text-white">{dataElement["seed"]}</p>
                        </div>
                    </div>
                </div>
    		    <img src="data:image/png;base64,{dataElement["output_image"]}" class="styled-image rounded col-start-9 row-span-3 col-span-3" alt="Generated drawing"/>
            {/each}
        {/if}
    </div>
</main>

<style>
	main{
		background-color: #1a202c;
	}
</style>
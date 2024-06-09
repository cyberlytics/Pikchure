<script>
	import UiSelection from "./UISelection.svelte";
	import {Button} from "bits-ui";
	import {Slider} from "bits-ui";


	///COMBOBOX_Drawingstyles
	const drawing_styles =[
		{value:"anime", label:"Anime"},
		{value:"movie", label:"Movie"}
	];

	let SliderValue = [0];

	import Drawing from './Drawing.svelte';

	export let name;
	let foo = 'baz'
	let bar = 'qux'
	let result = null
	const csrfToken = getCookie('csrftoken');
	
	function getCookie(name) {
  		const value = `; ${document.cookie}`;
  		const parts = value.split(`; ${name}=`);
  		if (parts.length === 2) return parts.pop().split(';').shift();
	}
	
	// async function doPost () {
	// 	console.log("Post worked");
	// 	console.log('http://127.0.0.1:8000');
	// 	//const res = await fetch('http://127.0.0.1:8000', {
	// 	// const res = await fetch('http://3.71.181.88:8000', {
	// 	const res = await fetch('http://127.0.0.1:8000', {
	// 		headers: new Headers({"content-type": "application/json", "X-CSRFToken": csrfToken}),
	// 		method: 'POST',
	// 		body: JSON.stringify({
	// 			foo,
	// 			bar
	// 		})
	// 	})
		
	// 	const json = await res.json()
	// 	result = JSON.stringify(json)
	// }

	function RunCommand(){

	}

	function RandomCommand(){

	}

</script>

<main>
	<Drawing />
	<p>TTT</p>
	<p>Visit the <a href="https://svelte.dev/tutorial">Svelte tutorial</a> to learn how to  be hello.</p>
	<p>Test</p>
	
	<UiSelection {drawing_styles}/>
	<Button.Root
  	class="inline-flex h-12 items-center justify-center rounded-input bg-dark
  	px-[21px] text-[15px] font-semibold text-background shadow-mini
  	hover:bg-dark/95 active:scale-98 active:transition-all"
	on:click={RunCommand}>
  	Run
	</Button.Root>

	<Button.Root
  	class="inline-flex h-12 items-center justify-center rounded-input bg-dark
  	px-[21px] text-[15px] font-semibold text-background shadow-mini
  	hover:bg-dark/95 active:scale-98 active:transition-all"
	on:click={RandomCommand}>
  	Random
	</Button.Root>

	<Slider.Root bind:SliderValue
    let:thumbs
    class="relative flex w-full touch-none select-none items-center">
    <span
      class="relative h-2 w-full grow overflow-hidden rounded-full bg-dark-10"
    >
      <Slider.Range class="absolute h-full bg-foreground" />
    </span>
    {#each thumbs as thumb}
      <Slider.Thumb
        {thumb}
        class="block size-[25px] cursor-pointer rounded-full border border-border-input bg-background shadow  transition-colors hover:border-dark-40 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-foreground focus-visible:ring-offset-2 active:scale-98 disabled:pointer-events-none disabled:opacity-50 dark:bg-foreground dark:shadow-card"
      />
    {/each}
  </Slider.Root>


	<form>
		<label for ="Prompt">Prompt</label>
		<input name="Prompt" type="text"/>
	</form>


	
</main>

<style>
	main {
		text-align: center;
		padding: 1em;
		max-width: 240px;
		margin: 0 auto;
	}


	@media (min-width: 640px) {
		main {
			max-width: none;
		}
	}
</style>
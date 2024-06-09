<script>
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
	
	async function doPost () {
		console.log("Post worked");
		console.log(FETCH_BASE_URL);
		// const res = await fetch('http://127.0.0.1:8000', {
		// const res = await fetch('http://3.71.181.88:8000', {
		const res = await fetch(FETCH_BASE_URL, {
			headers: new Headers({"content-type": "application/json", "X-CSRFToken": csrfToken}),
			method: 'POST',
			body: JSON.stringify({
				foo,
				bar
			})
		})
		
		const json = await res.json()
		result = JSON.stringify(json)
	}

</script>

<main>
	<Drawing />
	<p>TTT</p>
	<h1>Hello {name}!</h1>
	<p>Visit the <a href="https://svelte.dev/tutorial">Svelte tutorial</a> to learn how to build Svelte apps.</p>
	<p>Test</p>
	<input bind:value={foo} />
	<input bind:value={bar} />
	<button type="button" on:click={doPost}>
		Post it.
	</button>
	<p>
		Result:
	</p>
	<pre>
	{result}
	</pre>
</main>

<style>
	main {
		text-align: center;
		padding: 1em;
		max-width: 240px;
		margin: 0 auto;
	}

	h1 {
		color: #ff3e00;
		text-transform: uppercase;
		font-size: 4em;
		font-weight: 100;
	}

	@media (min-width: 640px) {
		main {
			max-width: none;
		}
	}
</style>
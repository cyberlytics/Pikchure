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

</script>

<main>
	<Drawing />
	<p>TTT</p>
	<h1>Hello {name}!</h1>
	<p>Visit the <a href="https://svelte.dev/tutorial">Svelte tutorial</a> to learn how to build Svelte apps.</p>
	<p>Test</p>
	<input bind:value={foo} />
	<input bind:value={bar} />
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
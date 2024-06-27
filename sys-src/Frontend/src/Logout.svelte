<script>
	import Tailwindcss from "./Tailwind.svelte";
</script>

<Tailwindcss/>

<main>
    <div class="h-screen flex items-center justify-center">
        <div class="bg-white shadow-md rounded px-8 pt-6 pb-8 mb-4 space-y-4"> 
            <h1 class="text-2xl">Logged out</h1>
            <div class="flex items-center justify-between space-x-4">
                <a href="/login" class="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline">
                    Login
                </a>
                <a href="/signup" class="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline">
                    Sign Up 
                </a>
            </div>
        </div>
    </div>
</main>

<style>
	main{
		background-color: #1a202c;
	}
</style>
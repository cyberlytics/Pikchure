<script>
	import Tailwindcss from "./Tailwind.svelte";
    export let error = document.data.login_error;
</script>

<Tailwindcss/>

<main>
    <div class="h-screen flex items-center justify-center">
        <form class="bg-white shadow-md rounded px-8 pt-6 pb-8 mb-4" action="#" method="post">
            {#if error != null}
                <h1 class="text-2xl text-red-500">{error}</h1>
            {/if}
            <h1 data-testid= "LoginHeader" class="text-2xl">Login to your account</h1>
            <div class="mb-4">
                <label class="block text-gray-700 text-sm font-bold mb-2" for="username">
                    Username
                </label>
                <input name="username" class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline" id="username" type="text" placeholder="Username">
            </div>
            <div class="mb-6">
                <label class="block text-gray-700 text-sm font-bold mb-2" for="password">
                    Password
                </label>
                <input name="password" class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 mb-3 leading-tight focus:outline-none focus:shadow-outline" id="password" type="password" placeholder="******************">
            </div>
            <div class="flex items-center justify-between">
                <button class="bg-green-500 hover:bg-green-700 text-white font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline" type="submit">
                    Login
                </button>
                <a href="/signup" data-testid="signup-link" class="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline">
                    Sign Up 
                </a>
            </div>
        </form>
    </div>
</main>

<style>
	main{
		background-color: #1a202c;
	}
</style>
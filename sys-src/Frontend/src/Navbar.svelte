<script>
    import Tailwindcss from "./Tailwind.svelte";
</script>

<Tailwindcss/>

<main>
    <nav class="dark:bg-gray-900 fixed w-full z-20 top-0 start-0 border-b border-gray-200 dark:border-gray-600">
        <div class="max-w-screen-xl flex flex-wrap items-center justify-between mx-auto p-4">
            <h2 class="text-white text-2xl">Pikchure</h2>
            <div class="items-center justify-between hidden w-full md:flex md:w-auto md:order-1" id="navbar-sticky">
                <ul class="flex flex-col p-4 md:p-0 mt-4 font-medium border border-gray-100 rounded-lg bg-gray-50 md:space-x-8 md:flex-row md:mt-0 md:border-0 md:bg-white dark:bg-gray-800 md:dark:bg-gray-900 dark:border-gray-700">
                    <li>
                        <a href="/" class="block py-2 px-3 text-white bg-blue-700 rounded md:text-blue-700 md:p-0 md:dark:text-blue-500" aria-current="page">Home</a>
                    </li>
                    <li>
                        <a href="/gallery" class="block py-2 px-3 text-white bg-blue-700 rounded md:text-blue-700 md:p-0 md:dark:text-blue-500" aria-current="page">Gallery</a>
                    </li>
                    <li>
                        <a href="/logout" class="block py-2 px-3 text-white bg-red-700 rounded md:text-red-700 md:p-0 md:dark:text-red-500" aria-current="page">Logout</a>
                    </li>
                </ul>
            </div>
        </div>
    </nav>
</main>

<style>
    main{
		background-color: #1a202c;
    }
</style>
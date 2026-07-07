<script lang="ts">
	import worker from '$lib/client.svelte';

	let result = $state({});
	let numbers = $state([1, 2, 3, 4, 5]);

	const run_code = async () => {
		result = await worker.summarize(numbers);
	};
</script>

<h1>Same <code>core</code>, running in the browser</h1>
<p>
	This page never contains your logic. It loads the wheel into a Pyodide worker and calls <code
		>core.calc.summarize</code
	> — the same function the desktop app calls.
</p>

<p>
	<input id="nums" value="4, 8, 15, 16, 23, 42" size="30" />
	<button id="run" disabled={worker.initializing} onclick={run_code}>summarize</button>
</p>
<pre id="out">{JSON.stringify(result, null, 2)}</pre>

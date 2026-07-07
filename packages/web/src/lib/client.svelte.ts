import summarize from './workers/actions/summarize';
import init from './workers/actions/init';

export default (() => {
	let worker: Worker;
	let initializing = $state(true);

	init().then((w) => {
		worker = w;
		initializing = false;
	});

	return {
		get initializing() {
			return initializing;
		},
		summarize(numbers: number[]): Promise<{
			sum: number;
		}> {
			return summarize(worker, { numbers: $state.snapshot(numbers) });
		}
	};
})();

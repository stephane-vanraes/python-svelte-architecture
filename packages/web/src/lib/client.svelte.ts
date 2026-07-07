import summarize from './workers/actions/summarize';
import init from './workers/actions/init';
import type { SummarizeOutput } from './workers/actions/types';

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
		summarize(numbers: number[]): Promise<SummarizeOutput> {
			return summarize(worker, { numbers: $state.snapshot(numbers) });
		}
	};
})();

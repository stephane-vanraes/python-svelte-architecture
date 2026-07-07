import type { WorkerMessage, WorkerMessageEvent } from './types';

export default () =>
	new Promise<Worker>((resolve) => {
		const job_id = crypto.randomUUID();
		const worker = new Worker(new URL('../worker.ts', import.meta.url), {
			type: 'module'
		});

		const handler = (ev: WorkerMessageEvent) => {
			if (ev.data.type == 'READY') {
				worker.removeEventListener('message', handler);
				resolve(worker);
			}
		};

		worker.addEventListener('message', handler);
		worker.postMessage({ type: 'INIT', job_id } satisfies WorkerMessage);
	});

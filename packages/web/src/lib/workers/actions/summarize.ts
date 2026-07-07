import type { SummarizeOutput, SummarizeInput, WorkerMessage, WorkerMessageEvent } from './types';

export default (worker: Worker, options: SummarizeInput) =>
	new Promise<SummarizeOutput>((resolve) => {
		const job_id = crypto.randomUUID();
		const handler = (ev: WorkerMessageEvent<SummarizeOutput>) => {
			if (ev.data?.type === 'RESULT' && ev.data?.job_id === job_id) {
				worker.removeEventListener('message', handler);
				resolve(ev.data.data!);
			}
		};

		worker.addEventListener('message', handler);

		worker.postMessage(
			{
				type: 'SUMMARIZE',
				data: options,
				job_id
			} as WorkerMessage<SummarizeInput>,
			[]
		);
	});

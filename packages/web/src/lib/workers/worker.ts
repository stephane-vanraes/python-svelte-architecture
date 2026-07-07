/// <reference lib="webworker" />
import { loadPyodide, type PyodideAPI } from 'pyodide';
import type { SummarizeInput, SummarizeOutput, WorkerMessage } from './actions/types';

declare const self: DedicatedWorkerGlobalScope;

let pyodide: PyodideAPI;
let runSummarize: (numbers: number[]) => string;

self.onmessage = async (e) => {
	if (e.data?.type === 'INIT') {
		try {
			pyodide = await loadPyodide({ indexURL: '/pyodide/' });
			await pyodide.loadPackage('micropip');
			const micropip = pyodide.pyimport('micropip');
			await micropip.install(`/wheels/${import.meta.env.VITE_CORE_WHEEL}`);

			pyodide.runPython(`
import json
from dataclasses import asdict
from app_core import summarize, SummarizeRequest

def run_summarize(numbers):
    return json.dumps(asdict(summarize(SummarizeRequest(numbers))))
`);

			runSummarize = pyodide.globals.get('run_summarize');
			self.postMessage({ type: 'READY' });
		} catch (err) {
			self.postMessage({ type: 'ERROR', error: String(err) });
		}
		return;
	}

	if (e.data?.type === 'SUMMARIZE') {
		const data = e.data as WorkerMessage<SummarizeInput>;
		if (!runSummarize) {
			self.postMessage({ type: 'ERROR', error: 'worker not ready', job_id: data.job_id });
			return;
		}
		try {
			const resultJson = runSummarize(data.data?.numbers ?? []);
			self.postMessage(
				{
					type: 'RESULT',
					data: JSON.parse(resultJson),
					job_id: data.job_id
				} as WorkerMessage<SummarizeOutput>,
				[]
			);
		} catch (err) {
			self.postMessage({ type: 'ERROR', error: String(err), job_id: data.job_id });
		}
	}
};

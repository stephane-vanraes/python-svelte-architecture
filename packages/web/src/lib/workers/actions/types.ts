import type { SummarizeRequest, Summary } from '$lib/generated/core';

export type WorkerMessage<T = never> = {
	job_id: string;
	type: string;
	data?: T;
};

export type WorkerMessageEvent<T = never> = MessageEvent<WorkerMessage<T>>;

export type SummarizeInput = SummarizeRequest;
export type SummarizeOutput = Summary;

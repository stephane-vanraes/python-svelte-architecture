export type WorkerMessage<T = never> = {
	job_id: string;
	type: string;
	data?: T;
};

export type WorkerMessageEvent<T = never> = MessageEvent<WorkerMessage<T>>;

export type SummarizeInput = {
	numbers: number[];
};

export type SummarizeOutput = {
	count: number;
	total: number;
	mean: number;
	min: number;
	max: number;
};

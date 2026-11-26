import { z } from "zod";

export const ResultSchema = z.object({
  task: z.string(),
  candidate: z.string(),
  result: z.object({
    passed: z.number().int(),
    failed: z.number().int(),
    errors: z.array(z.string()),
    duration_s: z.number(),
    timed_out: z.boolean(),
    score: z.number().min(0).max(1).optional(),
    diagnosis: z.array(z.object({ mode: z.string(), explanation: z.string() })).optional(),
  }).optional(),
  error: z.string().optional(),
});

export const ResultsSchema = z.array(ResultSchema);

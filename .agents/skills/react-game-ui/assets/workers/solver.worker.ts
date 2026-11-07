// Runs heavy engine work off the main thread.
// No "webworker" lib reference is needed: under the DOM lib, self.postMessage(data) type-checks.
import type { Analysis } from "../engine/types";
import type { WorkerRequest, WorkerResponse } from "./protocol";

// Replace with the real engine call (for example, enumerate the solutions still consistent with the clues).
function analyze(_request: WorkerRequest): Analysis {
  return { ok: true };
}

self.addEventListener("message", (event: MessageEvent<WorkerRequest>) => {
  const request = event.data;
  let response: WorkerResponse;
  try {
    response = { id: request.id, ok: true, result: analyze(request) };
  } catch (error) {
    response = {
      id: request.id,
      ok: false,
      message: error instanceof Error ? error.message : "Unknown solver error",
    };
  }
  self.postMessage(response);
});

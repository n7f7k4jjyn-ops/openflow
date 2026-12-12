// n8n Code node, Run Once for All Items. Input from POST /studio/claim.
const job = $input.first().json;
if (!job || Object.keys(job).length === 0) return [];
if (job.task !== "validate_canvas_v1" || !/^[a-f0-9]{32}$/.test(job.id) ||
    !/^[a-f0-9]{32}$/.test(job.lease)) throw Error("Invalid job");
const { count, edges } = job.canvas;
if (!Number.isInteger(count) || count < 1 || count > 500 ||
    !Array.isArray(edges) || edges.length > 2000) throw Error("Invalid canvas");
const degree = Array(count).fill(0);
const targets = Array.from({ length: count }, () => []);
for (const pair of edges) {
  if (!Array.isArray(pair) || pair.length !== 2 ||
      !pair.every(n => Number.isInteger(n) && n >= 0 && n < count)) throw Error("Invalid edge");
  const [a, b] = pair;
  targets[a].push(b);
  degree[b]++;
}
const ready = degree.flatMap((d, i) => d === 0 ? [i] : []);
let visited = 0;
while (ready.length) {
  visited++;
  for (const n of targets[ready.pop()]) if (--degree[n] === 0) ready.push(n);
}
return [{ json: { id: job.id, lease: job.lease, acyclic: visited === count } }];

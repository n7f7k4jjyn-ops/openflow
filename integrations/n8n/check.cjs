// Local adapter for the Code node. Only the fixed adjacent source is executed.
const fs = require("node:fs");
const assert = require("node:assert/strict");
const run = new Function("$input", fs.readFileSync(__dirname + "/validate.js", "utf8"));
const consume = json => run({ first: () => ({ json }) });
const sample = { task: "validate_canvas_v1", id: "a".repeat(32), lease: "b".repeat(32) };
assert.deepEqual(consume({}), []);
for (const [edges, expected] of [[[], true], [[[1,0]], true], [[[0,1],[1,0]], false]]) {
  assert.equal(consume({...sample, canvas: {count: 2, edges}})[0].json.acyclic, expected);
}
assert.throws(() => consume({...sample, canvas: {count: 1, edges: [[0,1]]}}));
if (process.argv.includes("--stdin")) {
  const {lease, acyclic} = consume(JSON.parse(fs.readFileSync(0, "utf8")))[0].json;
  process.stdout.write(JSON.stringify({lease, acyclic}));
}

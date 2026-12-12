import parser from "@typescript-eslint/parser";

export default [
  {
    files: ["src/**/*.{ts,tsx,js}"],
    languageOptions: { parser, ecmaVersion: "latest", sourceType: "module" },
    rules: {
      "no-dupe-keys": "error",
      "no-duplicate-case": "error",
      "no-func-assign": "error",
      "no-import-assign": "error",
      "no-invalid-regexp": "error",
      "no-self-assign": "error",
      "no-unreachable": "error",
      "no-unsafe-finally": "error",
      "no-eval": "error",
      "no-new-func": "error",
      "no-debugger": "error",
      "use-isnan": "error",
      "valid-typeof": "error",
    },
  },
];

import js from "@eslint/js";

export default [
  js.configs.recommended,
  {
    // Skeleton parameters and test imports are unused until the exercise fills them in.
    rules: { "no-unused-vars": "off" },
  },
];

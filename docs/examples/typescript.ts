/*
 * Examples in TypeScript block comments are executed.
 *
 * ts> function double(value: number): number {
 * ...   return value * 2;
 * ... }
 * undefined
 *
 * ts> double(21)
 * 42
 */

// Examples outside block comments must not be executed.
// ts> 1 + 1
// wrong

const text = `
ts> 2 + 2
wrong
`;

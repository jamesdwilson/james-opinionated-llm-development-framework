// Quality-gate environment-isolation regression (template).
//
// Installed by quality-gate/install. Adapt the marked lines to this project,
// then keep this test green in the normal frontend test run.
//
// What it must prove for this project:
//   1. A sentinel planted in the parent environment does NOT leak into the
//      test worker (the Makefile/test runner must use an explicit child env).
//   2. .env, .env.local, .env.test and .env.test.local files cannot alter the
//      controlled test result (Vite `envDir: false`, Bun `--no-env-file`).
//   3. The intended runtime is the one actually executing the tests.
//
// Failure-propagation check (do once when adapting this template, not as a
// tautological test): temporarily flip one assertion above, run the project's
// native test command, confirm a non-zero exit, then restore it.
//
// If any of these cannot be made true yet, keep the test and fix the wiring,
// not the assertion.
//
// Refs: P-04 (STACK.md)

import { describe, it, expect } from 'vitest'

describe('quality gate environment isolation', () => {
  it('does not leak the planted parent sentinel into the worker', () => {
    // The parent runner plants GATE_PARENT_SENTINEL before spawning workers.
    // Wire the sentinel into the parent invocation in gate.py/scripts.
    expect(process.env.GATE_PARENT_SENTINEL).toBeUndefined()
  })

  it('does not expose ambient env-file values', () => {
    // Create throwaway .env* fixtures with a known key in a focused fixture
    // test, or plant VITE_AMBIENT_LEAK_PROBE in the parent and confirm absence.
    expect(import.meta.env.VITE_AMBIENT_LEAK_PROBE).toBeUndefined()
  })

  it('runs under the declared runtime', () => {
    // quality-gate/install only installs this template for Bun-owned Vitest.
    // If this project deliberately runs Vitest under Node instead, replace this
    // single assertion with expect(process.versions.node).toBeTruthy().
    expect(typeof (globalThis as { Bun?: unknown }).Bun).not.toBe('undefined')
  })
})

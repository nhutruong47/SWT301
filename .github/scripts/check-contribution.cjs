const { execFileSync } = require('node:child_process');

const {
  CONTRIBUTION_BRANCH: branch,
  CONTRIBUTION_BASE: base,
  CONTRIBUTION_HEAD: head,
} = process.env;

const branchPrefix = 'feature/';
const subjectPattern = /^\[(FEAT|FIX|DOCS|TEST|REFACTOR|CHORE)\][ \t]+\S/u;

if (!branch?.startsWith(branchPrefix) || branch === branchPrefix) {
  console.error('Use a branch named feature/<task-name>.');
  process.exit(1);
}

function git(args) {
  return execFileSync('git', args, { encoding: 'utf8' }).trimEnd();
}

const commits = git(['log', '--no-merges', '--format=%H%x09%s', `${base}..${head}`, '--']);

if (!commits) {
  console.log('No contribution commits to check.');
}

for (const entry of commits ? commits.split(/\r?\n/u) : []) {
  const separator = entry.indexOf('\t');
  const hash = entry.slice(0, separator);
  const subject = entry.slice(separator + 1);
  console.log(`${hash.slice(0, 7)} ${subject}`);

  const files = git([
    '-c', 'core.quotepath=false', 'diff-tree', '--root',
    '--no-commit-id', '--name-status', '-r', hash, '--',
  ]);
  if (files) {
    console.log(files);
  }

  if (!subjectPattern.test(subject)) {
    console.error('Use [FEAT], [FIX], [DOCS], [TEST], [REFACTOR] or [CHORE], followed by a description.');
    process.exitCode = 1;
  }
}

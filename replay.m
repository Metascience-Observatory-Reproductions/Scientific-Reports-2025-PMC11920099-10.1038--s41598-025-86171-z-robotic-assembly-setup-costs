% Regenerate the 'Setup cost' columns of Table 2 (Naresh et al., Sci Rep 2025, 15:9367).
% Runs in MATLAB and in GNU Octave. MATLAB's default generator (fresh session or rng('default'))
% is the Mersenne Twister seeded with 5489; Octave loads the same state from
% mt19937_seed5489_state.txt (624 words plus the position word).
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
rand(3949, 1);                     % stream positions 0..3948 (zero-based): not matched to anything published
u = rand(10, 3);                   % positions 3949..3978 (zero-based): columns r1, r2, r3 (10 tasks each)
gen = 50000 + 50000 * u;

T = dlmread('table2_case_study_problem_1.csv', ',', 1, 0);   % Tasks, then (Task Time, Setup cost) x 3
pub = T(:, [3 5 7]);
ok = round(gen) == pub;
for k = 1:3
  fprintf('Table 2, r%d Setup cost: %d of %d cells equal 50000 + 50000*u rounded\n', k, nnz(ok(:, k)), size(ok, 1));
end
fprintf('\n%d of %d published Table 2 setup-cost cells reproduced (MATLAB/Octave, seed 5489, draws 3949-3978).\n', nnz(ok), numel(ok));

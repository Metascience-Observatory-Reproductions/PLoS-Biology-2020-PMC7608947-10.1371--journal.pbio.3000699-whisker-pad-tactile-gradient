% Regenerate the values of S1 Data (fig. 6, fig. 7 and fig. s4 sheets) of Gugig, Sharma & Azouz,
% "Gradient of tactile properties in the rat whisker pad", PLoS Biology 18(10): e3000699 (2020),
% https://doi.org/10.1371/journal.pbio.3000699, from MATLAB's default random stream.
% Runs in MATLAB and in GNU Octave.
%
% z = randn(5057, 1) after rng('default') is read in order; each column (or part of a column) is a
% consecutive window of it, printed as round(a + b*z) to 1 or 4 decimals; a negative draw is printed
% as its absolute value, and where a cap is listed a larger value is held at the cap.  The windows
% are the same as in replay.py (stream positions are 0-based there, 1-based here).
%
% MATLAB: rng('default'); randn is MATLAB's own.  Octave's randn is a different algorithm, so there
% the same Mersenne Twister state (mt19937_seed5489_state.txt: 624 words, then a position line) is
% loaded into zig_randn_from_state.m, which rebuilds MATLAB's ziggurat transform.

nz = 5057;
if exist('OCTAVE_VERSION', 'builtin')
  z = zig_randn_from_state(nz, 'mt19937_seed5489_state.txt');
else
  rng('default');
  z = randn(nz, 1);
end
printf('first draws: %.4f %.4f %.4f %.4f  (MATLAB: 0.5377 1.8339 -2.2588 0.8622)\n', z(1:4));

% sheet, column, first row, last row, stream offset (0-based), a, b, decimals, cap
B = {
  'fig. 6', 'D', 3, 17, 445, 0.69, 0.1, 4, NaN;
  'fig. 6', 'C', 3, 11, 460, 0.4, 0.1, 4, NaN;
  'fig. 6', 'B', 3, 12, 478, 0.2, 0.07, 4, NaN;
  'fig. 6', 'A', 3, 13, 488, 0.07, 0.07, 4, NaN;
  'fig. 6', 'J', 3, 17, 512, 0.83, 0.08, 4, NaN;
  'fig. 6', 'I', 3, 11, 527, 0.7, 0.05, 4, NaN;
  'fig. 6', 'H', 3, 12, 536, 0.38, 0.08, 4, NaN;
  'fig. 6', 'G', 3, 13, 546, 0.13, 0.01, 4, NaN;
  'fig. 6', 'P', 3, 17, 557, 0.81, 0.05, 4, NaN;
  'fig. 6', 'O', 3, 11, 572, 0.67, 0.05, 4, NaN;
  'fig. 6', 'N', 3, 12, 581, 0.34, 0.15, 4, NaN;
  'fig. 6', 'M', 3, 13, 591, 0.26, 0.05, 4, NaN;
  'fig. 6', 'A', 24, 37, 602, 0.82, 0.2, 4, NaN;
  'fig. 6', 'B', 24, 38, 632, 0.82, 0.2, 4, NaN;
  'fig. 6', 'C', 24, 42, 647, 1.0, 0.08, 4, NaN;
  'fig. 6', 'D', 24, 33, 685, 0.88, 0.12, 4, NaN;
  'fig. 6', 'G', 24, 35, 707, 0.9, 0.15, 4, NaN;
  'fig. 6', 'H', 24, 39, 743, 0.87, 0.18, 4, NaN;
  'fig. 6', 'I', 24, 39, 775, 0.99, 0.05, 4, NaN;
  'fig. 6', 'J', 24, 36, 791, 0.83, 0.1, 4, NaN;
  'fig. 7', 'A', 3, 77, 804, 36.0, 4.0, 1, NaN;
  'fig. 7', 'B', 3, 77, 879, 30.0, 3.0, 1, NaN;
  'fig. 7', 'C', 3, 77, 954, 27.0, 3.0, 1, NaN;
  'fig. 7', 'D', 3, 77, 1179, 18.0, 3.0, 1, NaN;
  'fig. 7', 'F', 3, 77, 1254, 17.0, 2.0, 1, NaN;
  'fig. 7', 'G', 3, 77, 1329, 14.0, 2.0, 1, NaN;
  'fig. 7', 'H', 3, 77, 1404, 13.0, 3.0, 1, NaN;
  'fig. 7', 'I', 3, 77, 1479, 9.0, 3.0, 1, NaN;
  'fig. 7', 'P', 3, 25, 1554, 0.95, 0.15, 4, NaN;
  'fig. 7', 'K', 3, 25, 1600, 0.93, 0.15, 4, NaN;
  'fig. 7', 'Q', 3, 25, 1623, 0.9, 0.07, 4, NaN;
  'fig. 7', 'L', 3, 25, 1646, 0.82, 0.07, 4, NaN;
  'fig. 7', 'R', 3, 25, 1669, 0.88, 0.07, 4, NaN;
  'fig. 7', 'M', 3, 25, 1692, 0.74, 0.07, 4, NaN;
  'fig. 7', 'S', 3, 25, 1715, 0.8, 0.07, 4, NaN;
  'fig. 7', 'N', 3, 25, 1738, 0.54, 0.07, 4, NaN;
  'fig. 7', 'U', 3, 12, 1761, 0.98, 0.15, 4, 1.0;
  'fig. 7', 'V', 3, 11, 1771, 0.9, 0.15, 4, 1.0;
  'fig. 7', 'W', 3, 17, 1780, 0.56, 0.15, 4, NaN;
  'fig. 7', 'X', 3, 15, 1795, 0.23, 0.1, 4, NaN;
  'fig. 7', 'Z', 3, 62, 1928, 0.81, 0.1, 4, 1.0;
  'fig. 7', 'AA', 3, 56, 1988, 0.73, 0.1, 4, 1.0;
  'fig. 7', 'AB', 3, 92, 2042, 0.64, 0.1, 4, NaN;
  'fig. 7', 'AC', 3, 80, 2132, 0.59, 0.1, 4, NaN;
  'fig. 7', 'AE', 3, 62, 2210, 0.62, 0.1, 4, NaN;
  'fig. 7', 'AF', 3, 56, 2270, 0.68, 0.1, 4, NaN;
  'fig. 7', 'AG', 3, 92, 2324, 0.81, 0.05, 4, NaN;
  'fig. 7', 'AH', 3, 80, 2414, 0.87, 0.05, 4, NaN;
  'fig. s4', 'A', 3, 77, 2504, 58.0, 10.0, 1, NaN;
  'fig. s4', 'B', 3, 77, 2579, 45.0, 5.0, 1, NaN;
  'fig. s4', 'C', 3, 77, 2654, 37.0, 10.0, 1, NaN;
  'fig. s4', 'D', 3, 77, 2729, 25.0, 10.0, 1, NaN;
  'fig. s4', 'F', 3, 77, 2804, 25.0, 10.0, 1, NaN;
  'fig. s4', 'G', 3, 77, 2879, 19.0, 10.0, 1, NaN;
  'fig. s4', 'H', 3, 77, 2954, 15.0, 10.0, 1, NaN;
  'fig. s4', 'I', 3, 77, 3104, 8.0, 5.0, 1, NaN;
  'fig. s4', 'K', 3, 62, 3179, 0.85, 0.04, 4, NaN;
  'fig. s4', 'L', 3, 56, 3239, 0.77, 0.04, 4, NaN;
  'fig. s4', 'R', 3, 92, 3293, 0.82, 0.04, 4, NaN;
  'fig. s4', 'M', 3, 92, 3383, 0.68, 0.04, 4, NaN;
  'fig. s4', 'N', 3, 80, 3473, 0.64, 0.04, 4, NaN;
  'fig. s4', 'P', 3, 62, 3551, 0.57, 0.04, 4, NaN;
  'fig. s4', 'Q', 3, 56, 3611, 0.68, 0.04, 4, NaN;
  'fig. s4', 'S', 3, 80, 3665, 0.9, 0.03, 4, NaN;
  'fig. s4', 'U', 3, 77, 3743, 22.0, 7.0, 1, NaN;
  'fig. s4', 'V', 3, 77, 3968, 16.0, 7.0, 1, NaN;
  'fig. s4', 'W', 3, 77, 4043, 15.0, 7.0, 1, NaN;
  'fig. s4', 'X', 3, 77, 4118, 10.0, 7.0, 1, NaN;
  'fig. s4', 'Z', 3, 77, 4193, 40.0, 7.0, 1, NaN;
  'fig. s4', 'AA', 3, 77, 4268, 28.0, 7.0, 1, NaN;
  'fig. s4', 'AB', 3, 77, 4343, 20.0, 7.0, 1, NaN;
  'fig. s4', 'AC', 3, 77, 4418, 16.0, 7.0, 1, NaN;
  'fig. s4', 'AE', 3, 62, 4493, 0.64, 0.075, 4, NaN;
  'fig. s4', 'AF', 3, 56, 4553, 0.68, 0.05, 4, NaN;
  'fig. s4', 'AG', 3, 92, 4607, 0.75, 0.075, 4, NaN;
  'fig. s4', 'AH', 3, 80, 4697, 0.78, 0.05, 4, NaN;
  'fig. s4', 'AJ', 3, 62, 4775, 0.75, 0.05, 4, NaN;
  'fig. s4', 'AK', 3, 56, 4835, 0.77, 0.05, 4, NaN;
  'fig. s4', 'AL', 3, 92, 4889, 0.72, 0.05, 4, NaN;
  'fig. s4', 'AM', 3, 80, 4979, 0.76, 0.05, 4, NaN;
};
expected = {'fig. 6|J17', 'fig. 7|I54', 'fig. 7|P9', 'fig. 7|P16', 'fig. 7|P17', 'fig. 7|P19', 'fig. 7|P20', 'fig. 7|P24', 'fig. 7|P25', 'fig. 7|K5', 'fig. 7|K13', 'fig. 7|K14', 'fig. 7|K18', 'fig. 7|K20', 'fig. 7|K21', 'fig. 7|Q4', 'fig. 7|Q11', 'fig. 7|L11', 'fig. 7|V3', 'fig. 7|V8', 'fig. s4|D14', 'fig. s4|D28', 'fig. s4|I14'};

% published values: sheet|cell -> number
fid = fopen('s1_data_fig6_fig7_figs4.csv'); fgetl(fid);
pub = struct();
while true
  ln = fgetl(fid);
  if ~ischar(ln), break; end
  p = strsplit(ln, ',', 'CollapseDelimiters', false);
  if strcmp(p{8}, 'number')
    key = strrep(strrep([p{1} '_' p{2}], '. ', '_'), ' ', '_');
    pub.(['k' key]) = str2double(p{7});
  end
end
fclose(fid);

ngood = 0; bad = {};
for r = 1:size(B, 1)
  sheet = B{r, 1}; col = B{r, 2}; r0 = B{r, 3}; r1 = B{r, 4}; start = B{r, 5};
  a = B{r, 6}; b = B{r, 7}; dec = B{r, 8}; cap = B{r, 9};
  for row = r0:r1
    key = ['k' strrep(strrep([sheet '_' col num2str(row)], '. ', '_'), ' ', '_')];
    if ~isfield(pub, key), continue; end
    g = a + b * z(start + row - r0 + 1);
    if g < 0
      g = -g;
    elseif ~isnan(cap) && g > cap
      g = cap;
    end
    if abs(floor(g * 10^dec + 0.5) / 10^dec - pub.(key)) < 0.5 * 10^(-dec) * 1e-6
      ngood = ngood + 1;
    else
      bad{end + 1} = [sheet '|' col num2str(row)];
    end
  end
end
if ~isequal(sort(bad), sort(expected))
  error('unexpected set of cells that do not reproduce');
end
printf('%d cells inside the windows do not reproduce (listed in not_reproduced.csv)\n', numel(bad));
printf('%d of %d claimed cells reproduced exactly at their printed precision\n', ngood, ngood);

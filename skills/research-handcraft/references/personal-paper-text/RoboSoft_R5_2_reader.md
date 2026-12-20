> Private local reading snapshot; captured 2026-12-20.
> Source: `/Users/dujiayi/code/predictive-risk-recording-decisions/06_ROBOSOFT2027/投稿稿件/main.tex`
> Source SHA-256: `d776ec68e25630561fe1a2774ad1798b4614a0beb88b69f42f78dcff2830ffc5`
> Status: R5.2 manuscript source at capture, with eight reviewed local TeX includes (figure captions, tables and result definitions) expanded. Reader copy; exact typesetting and cross-reference rendering remain with TeX. Not proof of author approval or submission.
> Reading aid only. Current project records govern edits and scientific facts.

---

# Predictive Risk and Recording Decisions in Partially Observed Neural Networks for Soft Actuation {#predictive-risk-and-recording-decisions-in-partially-observed-neural-networks-for-soft-actuation .unnumbered}

Anonymous authors

# Abstract {#abstract .unnumbered}

Limited neural recordings must support prediction at the outputs a downstream task depends on. We examine recording decisions in known-connectivity recurrent networks with uncertain gains, then test how the selected recordings affect open-loop motion forecasts in a Cosserat-rod simulation driven by a prescribed neural-to-moment map. Under a five-site budget, recording the stimulation site and three readouts reduced held-out integrated-response MSE by 98.13% in an independent 40-network validation relative to five nonendpoint recordings. Precision interventions and an exact finite-response decomposition attribute the largest error contractions to stimulus entry and readout. A fifth-site policy reduced recurrent-combination estimation MSE by 31.07%, while its response-MSE change remained uncertain (+13.50%; 95% CI, -37.19% to +89.23%). The tested risk-based selectors showed no consistent advantage over endpoint coverage. In 40 fresh networks, endpoint coverage reduced normalized tip-trajectory MSE by 99.35% relative to uniform five-site sampling (Uniform5; 95% CI, 99.01--99.64%); 38/40 Uniform5 allocations covered no task endpoint. These simulations suggest that task-endpoint coverage is an informative baseline for evaluating recording strategies, and that better estimation of response-relevant parameters need not translate into better prediction.

[Figure source: endpoint_compact.pdf](</Users/dujiayi/code/predictive-risk-recording-decisions/06_ROBOSOFT2027/投稿稿件/figures/endpoint_compact.pdf>)

**Source caption.** Recording allocation and held-out response prediction. (a) Task schematic. Gold marks the stimulation site and pink the three readouts. (b,c) Every allocation uses five recordings, filling remaining slots with internal sites. Dots show all network means, pale lines pair networks, and black bars show arithmetic means with bootstrap 95% intervals. Symbols below each allocation indicate the recorded endpoint groups.

[]{#fig:endpoints label="fig:endpoints"}

[Figure source: mechanism_compact.pdf](</Users/dujiayi/code/predictive-risk-recording-decisions/06_ROBOSOFT2027/投稿稿件/figures/mechanism_compact.pdf>)

**Source caption.** Information underlying the endpoint effect. (a) Squared feasible response-range widths for 40 paired networks; diagonal: equality. (b) Response MSE at baseline, fourfold, and sixteenfold endpoint noise SD, with internal recordings as reference. (c) Changes in squared error contributions, endpoints versus internal sites. (d) Revealing four recurrent combinations versus four ordinary gains, with endpoint gains known in both groups. Open: added first-cohort comparison; filled: independent confirmation. Thick intervals: pointwise 95%; thin interval in (d): three-comparison adjustment.

[]{#fig:mechanism label="fig:mechanism"}

[Figure source: fifth_compact.pdf](</Users/dujiayi/code/predictive-risk-recording-decisions/06_ROBOSOFT2027/投稿稿件/figures/fifth_compact.pdf>)

**Source caption.** Acquiring information with a fifth recording. (a) All 80 network means, averaging three noise draws each; paired lines and mean intervals follow Fig. [\[fig:endpoints\]](#fig:endpoints){reference-type="ref" reference="fig:endpoints"}. (b) Both targeting policies versus a random fifth site, evaluated on combination and response MSE. The filled marker denotes the primary response comparison; open markers denote secondary or diagnostic comparisons. Intervals are paired-network 95% intervals. The last row compares different recording budgets.

[]{#fig:fifth label="fig:fifth"}

[Figure source: structure_robustness.pdf](</Users/dujiayi/code/predictive-risk-recording-decisions/06_ROBOSOFT2027/投稿稿件/figures/structure_robustness.pdf>)

**Source caption.** Structural scope of endpoint coverage. Each condition compares joint endpoints with five internal recordings on 40 paired base seeds. Thick intervals are pointwise 95%; thin intervals adjust for six comparisons. The filled marker identifies the primary rank-six augmentation. "Improved" counts networks with lower response MSE. Independently generated rank-six networks and positive gains expose uncertainty across model families.

[]{#fig:robustness label="fig:robustness"}

[Figure source: arm_results.pdf](</Users/dujiayi/code/predictive-risk-recording-decisions/06_ROBOSOFT2027/投稿稿件/figures/arm_results.pdf>)

**Source caption.** Propagation to a fixed soft-arm model. (a) Normalized trajectory MSE for all 40 fresh networks, endpoint coverage versus unrestricted uniform recording; diagonal: equality. (b,c) Tip errors and projected paths for the first prespecified network, including the internal-only comparator. Curves share generating mechanics and the moment map. Panel (c) projects three-dimensional motion; reported errors use all three coordinates.

[]{#fig:arm label="fig:arm"}

# Introduction

A recording set should be judged by how well its data support the intended prediction. Neural interfaces combine patterned stimulation and population recording to connect neural activity with an external task. In-vitro networks have been used to encode visual inputs as spatiotemporal pulse sequences and decode evoked activity, while cultured networks have also interacted with simulated bodies [@ref03; @ref28]. Biohybrid platforms extend this link to mechanical output through living cells and neuromuscular actuation [@ref26].

Soft robotics brings the downstream prediction problem into view. Compliant bodies deform under distributed actuation and require models that account for continuum mechanics [@rusTolley2015; @gazzola2018]. Muscle-architected soft arms show how actuator topology shapes three-dimensional motion [@tekinalp2024]. Neural-reservoir work has used a simulated biohybrid soft arm to study control and self-modeling [@naughton2026]. These studies connect neural or muscle activity to mechanical output. We examine the calibration stage that supplies a predicted neural response to a prescribed mechanical model.

Known connectivity constrains neural dynamics but does not determine neuronal physiology. Distinct circuit parameters can produce similar activity [@ref04], and models can exhibit sloppy parameter sensitivities [@ref29]. Identifiability analyses distinguish uncertainty in individual parameters from uncertainty in model predictions [@ref23]. Connectome-constrained networks use structural information to predict activity from partial recordings [@ref05; @ref06], while low-rank recurrent models relate connectivity structure to population dynamics [@ref44]. For a fixed stimulus and designated readouts, the stimulation site and readout sites define the task endpoints. The prediction target is the stimulus-evoked response at those readouts.

Recording-site selection is an established problem. Brain--computer interfaces select channels for decoding, and high-density probes create more candidate sites than can be read simultaneously [@ref30; @ref31]. Nonlinear-network sensor selection addresses which observations support recovery of system behavior [@ref07]; sensor-placement guarantees have been derived for specific objectives, including Gaussian-process settings [@ref25]. Functional-observability theory in linear systems distinguishes a target function from the full state [@zhangFunctional2025]. These lines of work make the choice of measurement set dependent on the intended output.

Bayesian experimental design formalizes the value of observations for a specified inference task [@ref20]. Goal-oriented criteria target a quantity of interest, while trajectory-oriented design compares predictive objectives with parameter-focused criteria [@ref11; @ref40]. Related studies select readout and intervention sites to reduce uncertainty in model predictions [@ref42], and optimize sensor placement for response prediction at locations of interest [@faridSolav2023]. Optimal perturbation design chooses what to stimulate; here the stimulus protocol is fixed and the design decision concerns where to record [@ref09]. Prediction-oriented measurement design is well established. The question addressed here is how a transparent endpoint allocation compares with risk-based selection in a recurrent neural model, and whether its effect carries through a neural-to-mechanical interface.

Here, we evaluate a five-site recording budget in two stages. We first ask, in 12-unit softplus networks, whether averaging the response-risk criterion over a gain prior changes the recordings it selects. Holding that criterion fixed, we then ask in a 100-unit rank-two recurrent network how a transparent endpoint allocation compares with risk-based selection, and examine response ambiguity, finite-response factors and fifth-site acquisition. Complete predicted traces are passed through a prescribed neural-to-moment map to a Cosserat rod. Endpoint coverage improves integrated-response prediction in independent network cohorts and lowers tip-trajectory error in a fresh 40-network mechanical cohort, linking neural recording design to downstream soft-arm motion prediction.

# Methods

## Neural model and prediction task

We use a 100-unit rank-two rate network with known connectivity $J=LR$ [@ref05; @ref44], $$\begin{equation}
\tau\dot{\boldsymbol{x}}=-\boldsymbol{x}+J\boldsymbol{r}+\boldsymbol{u}(t),
\qquad r_i=g_i\tanh x_i .
\label{eq:model}
\end{equation}$$ The time constant is $\tau=0.5$, biases are zero, and signed gains are drawn as $g_i\sim\mathcal{N}(1,0.9^2)$. Connectivity and initial states are known to the fitted model; initial-state entries are drawn from $\mathcal{N}(0,0.1^2)$ and the same state is used across calibration, stimulated and control trials. Two calibration trials of duration six stimulate three known channels with $u_{c_j}^{(k)}(t)=0.4\sin[(0.6+0.3j)t+0.7k]$, $j=0,1,2$, $k=0,1$. Each recorded neuron supplies 30 samples per trial with independent Gaussian noise of standard deviation 0.05; inputs are held on a 0.05 grid and the reduced dynamics are integrated by RK4 with 0.025 substeps.

A held-out pulse of amplitude 0.6 is applied at site $s$ for $1\leq t<2$. Three distinct readouts $j_k\ne s$ define $$\begin{equation}
d_k(t)=r_{j_k}(t;\boldsymbol{u}_*)-r_{j_k}(t;0),
\qquad q_k=\int_0^6d_k(t)\,dt .
\label{eq:response}
\end{equation}$$ The four task endpoints are $s$ and the three readouts, selected by structural reachability before gains and observation noise are generated; calibration channels may overlap them. Only calibration observations are fitted. The neural outcome is integrated-response MSE, $\|\hat{\boldsymbol q}-\boldsymbol q\|^2/3$, which summarizes the three time-integrated responses.

## Earlier 12-unit risk-criterion comparison

An earlier comparison isolates the risk criterion from the task geometry. It uses 12-unit softplus networks, $r_i=e^{g_i}\operatorname{softplus}(x_i+b_i)$, with the same recurrent form and uncertain gains and biases. Forty connection matrices (IDs 5000--5039) each carry one truth, one target and nested noise draws, so the matrix is the independent unit and repeats are not independent networks. Budgets $M=3$ and $M=6$ cross with all sites or all sites except the endpoints, and four rules cross the criterion, nominal or prior-averaged, with one designated response or a shared three-response vector; activity and random selection complete the set. All rules share the prior, pool, observation count and MAP estimator, and no fit failed. Effects are within-network averages with $97.5\%$ paired network-cluster bootstrap intervals over 10,000 replicates, a two-comparison family over the broad prior with endpoints excluded at $M=3$. A follow-up on 40 new networks (IDs 6000--6039) asks whether the prior-averaged criterion forecasts its own realised error better.

## Recording policies and inference

The neural analyses and the mechanical extension use separate network sets. At a fixed five-site budget, the endpoint experiment compares five nonendpoint sites, stimulation-only coverage, readout-only coverage, and joint coverage of all four endpoints plus one internal site. The 100-unit risk confirmation and first endpoint-allocation experiment share 40 base networks (IDs 20000--20039), with two gain draws and two noise draws per network. The risk confirmation uses budgets of five and ten. The independent endpoint validation uses 40 networks (IDs 30000--30039), with two gain draws, two noise draws and three allocation repeats per network. Response ambiguity and endpoint-gain oracles share networks 40000--40039. The finite-response decomposition and structural perturbations share networks 50000--50039. The dimension-matched oracle and first fifth-site acquisition share networks 60000--60039. The independent fifth-site follow-up uses 80 networks (IDs 61000--61079), and the mechanical experiment uses 40 fresh networks (IDs 110000--110039). Reusing a cohort is not a replication. Comparisons are paired within network using common inputs, physiology, noise and fitting rules. Nested draws and allocation repeats are averaged within network. Gains are fitted in prior-standardized coordinates $z_i=(g_i-1)/0.9$ by minimizing $$\begin{equation}
\mathcal L(\boldsymbol z)=\frac12\sum_{k,t}\sum_{i\in S}
\left[\frac{r_i(t;1+0.9\boldsymbol z,\boldsymbol u^{(k)})-y_{kti}}
{\sigma_i}\right]^2+\frac12\|\boldsymbol z\|^2 .
\label{eq:map}
\end{equation}$$ For recording set $S$, the local covariance and target-risk proxy are $$\begin{align}
C_{S,\ell}&=\Big(I+\sum_{i\in S}F_{i,\ell}^{\mathsf T}F_{i,\ell}\Big)^{-1},\notag\\
R_G(S)&=\frac{1}{Kd_G}\sum_{\ell=1}^{K}
\operatorname{tr}(G_\ell C_{S,\ell}G_\ell^{\mathsf T}),
\label{eq:risk}
\end{align}$$ where $F$ and $G$ are the whitened observation and target Jacobians and $d_G$ is the target dimension. Nominal selection evaluates the local risk at the prior mean; prior-averaged selection averages 32 local delta-method risks. Both use greedy forward selection with the same public model, prior and task information. The 80-network fifth-site follow-up and the 40-network mechanical cohort are independent of the others.

## Mechanistic and fifth-site analyses

Response ambiguity is measured on networks 40000--40039 (one gain and one noise draw per network) by the minimum and maximum integrated response at each readout within the MAP sublevel set $\mathcal L\leq\mathcal L_{\min}+2$. Squared marginal widths are averaged across readouts. These are numerical feasible ranges under a common data-and-prior constraint, rather than calibrated confidence intervals [@ref12]. Endpoint-noise interventions multiply the observation-noise standard deviation by four and sixteen. For the finite-response decomposition, the diagonal secant matrix has entries $D_{ii}(t)=g_i[\tanh x_i^1(t)-\tanh x_i^0(t)]/[x_i^1(t)-x_i^0(t)]$, with the derivative limit at equality, where superscripts 1 and 0 denote stimulated and control trajectories. It gives $$\begin{equation}
\tau\dot{\delta h}=(-I+A)\delta h+b,\qquad
q=\int_0^6 C\delta h\,dt,
\label{eq:factor}
\end{equation}$$ where $A=RDL$, $b=R_{:s}D_{ss}\delta v_s$, and $C=D_{\mathcal R\mathcal R}L_{\mathcal R:}$. A three-factor Shapley analysis evaluates all eight hybrids of fitted and reference input, recurrent-propagation and readout factors. Squared contributions retain cross terms, so they are attribution terms.

In the small-activity limit, $A_0=R\operatorname{diag}(g)L$ defines four recurrent gain combinations with sensitivity entries $A_{ab,i}=0.9R_{ai}L_{ib}$. After zeroing endpoint columns, an orthonormal basis $B$ for the remaining row space defines the target $Bz$, with combination MSE $\|B(\hat z-z)\|^2/4$; the combination-directed fifth-site policy minimizes $\frac{1}{32}\sum_{\ell=1}^{32}\operatorname{tr}(BC_{S,\ell}B^{\mathsf T})/4$ [@ref21]. Oracle values diagnose information content; the selectors use only public information. Endpoint-gain oracles retain five nonendpoint recordings and reveal the stimulation gain, readout gains or all four endpoint gains before refitting. The dimension-matched recurrent-combination oracle instead retains five ordinary recordings and fixes the same four endpoint gains in both groups, so the revealed values are recurrent combinations or ordinary gains.

Two acquisition cohorts then test whether those oracle values are reachable from calibration data. The 40-network fifth-site cohort uses one gain and one noise draw per network and chooses a random internal site, a combination-targeted site or a response-risk-targeted site. The independent 80-network follow-up uses one gain and three paired noise draws per network, with response-directed versus random fifth-site selection as its prespecified primary contrast. Structural tests on the 50000--50039 cohort compare rank-six augmentation, independent Gaussian rank-six connectivity, a 10% unmodeled connectivity term, an initial-state offset (SD 0.03) and positive lognormal gains, with one gain and noise draw per network and rank-six augmentation as the primary perturbation.

## Soft-arm simulation and statistics

Forty fresh networks (one gain and one observation-noise draw per network) are coupled to a clamped Cosserat rod [@gazzola2018]. The rod has length $L_0=1$ m, radius 0.02 m, density 600 kg m$^{-3}$, Young's modulus 125 kPa and Poisson ratio 0.5; it starts straight and at rest with a clamped base, without gravity or tonic actuation. The solver uses damping 0.01, 80 elements and a Position-Verlet step of $5\times10^{-5}$ s. Complete neural traces drive bounded internal moments through $$\begin{equation}
\boldsymbol M(s,t)=\sum_{k=1}^{3}0.05\tanh[d_k(t)/0.10]\,
\phi_k(s)\boldsymbol e_k \quad \mathrm{N\,m},
\label{eq:moment}
\end{equation}$$ where $s\in[0,1]$ is normalized arclength and $\phi_k(s)\propto\sin(\pi s)\exp[-(s-c_k)^2/(2\cdot0.18^2)]$ are normalized profiles centered at $c_k=0.2,0.5,0.8$, and $\boldsymbol e_k$ are fixed directions $(1,0,0)$, $(0,0,1)$ and $(1,0,1)/\sqrt2$. Physical time is 0.20 s per neural time unit, with each neural sample held for 0.025 units. The map is synthetic, and generating and fitted forecasts share the same mechanics and interface.

Endpoint5 records the four task endpoints plus one randomly selected internal site; Uniform5 samples five unrestricted sites; Nonendpoint5 samples five internal sites. All policies share calibration trials and observation noise within network. Each network supplies one generating rollout and three fitted forecasts. Fits use nine common starts and a 400-evaluation cap. One network (110032) needed a matched extension for all three policies, with a shared calibration-only screen and a 2,000-evaluation cap. Generating parameters were not used as initial values or selection inputs.

Outcomes are normalized tip-trajectory MSE over 240 times and normalized terminal-position MSE, defined as the squared final-time tip error divided by $L_0^2$. Networks are the independent units; nested truths and noise draws are averaged within network. Effects are ratios of cohort means and intervals use paired network bootstrap resampling (10,000 resamples for neural cohorts; 30,000 for the 80-network and mechanical cohorts) [@ref39]. Time-step/spatial refinements use two networks. Interface sensitivity varies physical time scale $\alpha$ (seconds per neural time unit) and moment-map saturation scale $\beta$ around the baseline $\alpha=0.20$ s and $\beta=0.10$, using a fixed eight-network subset.

# Results

## Prior averaging did not establish a selection improvement

Prior averaging changed integrated-response MSE by $-3.74\%$ relative to the nominal criterion for the single-response objective ($97.5\%$ CI, $-18.48\%$ to $+12.12\%$) and by $+2.69\%$ for the three-response objective ($97.5\%$ CI, $-2.95\%$ to $+11.51\%$); both intervals include zero. The criteria selected identical recordings in 82 of 120 single-response designs and 26 of 40 three-response designs. Raw RMSE was 0.008312 for nominal single-response selection, 0.008155 for its prior-averaged counterpart, 0.008451 and 0.008564 for the three-response rules, 0.008641 for activity and 0.010606 for random selection. The prior-averaged criterion also failed to forecast its own realised error better on the independent follow-up (score difference $-0.46$; $95\%$ CI, $-1.16$ to $+0.02$).

## Endpoint coverage constrains the intended neural response

When all sites were available, both the nominal and prior-averaged selectors recorded the stimulation site in all 40 networks; they also included all three readouts in 30 and 38 networks, respectively. Joint endpoint recording reduced integrated-response MSE by 96.44% in the first cohort (95% CI, 92.52--98.38% reduction) and by 98.13% in an independent 40-network validation (93.94--99.19%), with lower error in 37/40 networks. Whole-network activity error under other held-out inputs changed by +5.36% and +8.05%; both intervals spanned zero.

Endpoint coverage reduced mean squared response-range width by 99.08% (95% CI, 96.10--99.62%). Fourfold and sixteenfold increases in endpoint-noise standard deviation raised the range metric by 471.43% and 3384.93%, respectively. Response MSE increased by 156.17% and 570.70%. An endpoint-gain oracle on the same 40000--40039 cohort reduced response MSE by 98.03% when all four endpoint gains were revealed, relative to revealing four ordinary gains. This oracle contrast isolates the contribution of task-site gain information from the five nonendpoint observations. This response-specific effect motivates examining which parts of the stimulus-to-readout pathway are constrained by the recordings.

## Recurrent-combination estimates and fifth-site selection

The exact finite-response decomposition attributed the largest endpoint-related contractions to the input and readout factors, at -98.69% and -98.79%. The recurrent contribution changed by +16.53%, with an interval spanning zero. In the 40-network fifth-site acquisition cohort, combination targeting narrowed the squared feasible width along a prior-fixed recurrent direction by 27.15% relative to random selection. Its response-MSE change was -8.95%, with an interval spanning zero. The prespecified dimension-matched oracle confirmation in the same 60000--60039 cohort gave a 68.41% response-MSE reduction (95% CI, 10.68--94.86%). Its three-comparison-adjusted interval included an increase of up to 4.51%. The independent 80-network follow-up then tested actual site acquisition from calibration data. Combination-targeted recording reduced recurrent-combination estimation MSE by 31.07% (95% CI, 19.81--42.35%). Its response-MSE change was +13.50% (95% CI, -37.19% to +89.23%). The prespecified response-directed-versus-random fifth-site contrast was +0.24% (95% CI, -41.36% to +74.08%). Adding a random fifth site to the four endpoints reduced response MSE by 30.25% (95% CI, 5.98--56.29% reduction), a secondary larger-budget comparison.

## Structural perturbations and risk-based selection

Endpoint allocation retained value under rank-six augmentation (-92.08%), an unmodeled connectivity term (-87.83%) and an initial-state offset (-95.85%). The six-comparison-adjusted intervals for these contrasts remained below zero. Independently generated Gaussian rank-six networks gave a -61.35% change, with an adjusted interval spanning zero. Positive lognormal gains gave a -98.70% point estimate with a wide pointwise interval (-99.96% to +68.88%). Against endpoint coverage, nominal selection changed response MSE by +23.64% (95% CI, -41.31% to +161.94%). Prior-averaged selection changed it by +260.80% (95% CI, -56.39% to +1250.22%). In the independent 100-unit confirmation, the prior-averaged-versus-nominal contrast was +7.95% (95% CI, -23.59% to +20.95%).

## Endpoint coverage improves simulated soft-arm motion prediction

In the fresh mechanical cohort, Endpoint5 reduced integrated-response MSE by 95.11% relative to Uniform5 (95% CI, 91.32--99.60% reduction). The reduction relative to Nonendpoint5 was 95.48% (95% CI, 91.93--99.63%). The primary mechanical contrast was a 99.35% reduction in normalized tip-trajectory MSE versus Uniform5 (95% CI, 99.01--99.64%). The reduction versus Nonendpoint5 was 99.46% (95% CI, 99.09--99.72%). Endpoint5 had lower trajectory error in all 40 paired networks against both comparators. Terminal-position MSE reductions were 99.15% and 99.27%, with wins in 38/40 and 39/40 networks.

The Uniform5 allocation pattern explains the scale of this contrast. Thirty-eight of 40 allocations contained no task endpoint, and the remaining two contained one. Restricting the comparison to the 38 zero-coverage networks left the cohort-mean contrast essentially unchanged. All 160 rollouts completed. Time-step and spatial refinement changed tip position by at most $1.51\times10^{-6}L_0$ and $8.91\times10^{-4}L_0$ on two diagnostic networks; the paired advantage remained in five interface settings on the fixed eight-network subset (Tables [1](#tab:arm){reference-type="ref" reference="tab:arm"} and [2](#tab:sensitivity){reference-type="ref" reference="tab:sensitivity"}).

**Source caption.** Fresh mechanical prediction errors ($n=40$). Entries are dimensionless normalized MSE ($\times10^{-7}$); for each policy, the first row reports the cohort mean and the second the per-network median $[Q1,Q3]$

[]{#tab:arm label="tab:arm"}

::: {#tab:arm}
  Policy            Tip-trajectory MSE   Terminal-position MSE
  -------------- --------------------- -----------------------
  Endpoint5                       3.57                    8.88
                   1.03 \[0.33, 2.91\]     2.93 \[0.44, 6.55\]
  Uniform5                         551                    1041
                       351 \[69, 860\]        206 \[67, 1049\]
  Nonendpoint5                     662                    1219
                       398 \[83, 927\]         242 \[69, 923\]
:::

**Source caption.** Interface sensitivity on the fixed eight-network subset. Entries are Endpoint5-versus-Uniform5 changes in normalized tip-trajectory MSE (paired pointwise 95% CIs); $\alpha$ is physical seconds per neural time unit and $\beta$ is the moment-map saturation scale

[]{#tab:sensitivity label="tab:sensitivity"}

::: {#tab:sensitivity}
   $\alpha$   $\beta$    Change (%)           95% CI (%)  Better
  ---------- --------- ------------ -------------------- --------
     0.20      0.10          -98.94   $[-99.77, -98.47]$   8/8
     0.08      0.10          -99.29   $[-99.87, -99.04]$   8/8
     0.40      0.10          -97.38   $[-99.72, -92.25]$   8/8
     0.20      0.05          -99.02   $[-99.77, -98.46]$   8/8
     0.20      0.20          -98.96   $[-99.78, -98.49]$   8/8
:::

# Discussion

What a recording set contains relative to the task drives the result, whereas the criterion used to rank candidate sets does not. Composition accounts for the mechanical contrast: Endpoint5 includes the stimulation site and all three readouts, whereas 38 of 40 Uniform5 allocations contain none of these sites. Its 99.35% cohort-mean reduction and 40/40 trajectory wins are consistent with a strong benefit from covering the neural pathway that defines the task response. Terminal-position results follow the same direction, with Endpoint5 winning in 38/40 networks against Uniform5 and 39/40 against Nonendpoint5. This comparison provides a clear reference for evaluating recording strategies under the same budget.

Neural analyses explain the endpoint advantage and show where additional information enters. Endpoint observations reduce ambiguity in the stimulus-to-readout response, and the finite-response decomposition assigns the largest error contractions to stimulus entry and readout. Recurrent combinations carry complementary information. A prespecified dimension-matched oracle comparison favored them before multiplicity adjustment; its adjusted interval included zero. A fifth-site follow-up asks whether that complementary information is reachable from calibration data. Combination-targeted recording improved the recurrent-combination estimate without lowering error at the designated readouts. The prespecified response-directed policy showed no clear response-MSE difference from random fifth-site selection.

Risk-based comparisons place endpoint coverage within the established literature on goal-oriented measurement design. Prior averaging usually left the 12-unit recordings unchanged and moved realised response error by a few percent. Neither nominal nor prior-averaged selection showed a consistent improvement over endpoint coverage under the tested prior and greedy procedure. This contrast highlights the difference between the local covariance proxy used for selection and the realised nonlinear response error used to evaluate the fitted network. Endpoint allocation also retained its advantage under rank-six augmentation, an unmodeled connectivity term and an initial-state offset. Independently generated Gaussian rank-six and positive-lognormal cases were less decisive, identifying distributional departures as an area for further testing.

In the soft-arm extension, the recording comparison reaches a downstream mechanical output. Complete predicted neural traces drive a prescribed neural-to-moment map and a fixed Cosserat rod. Under this common forward model, endpoint-based calibration yields markedly lower tip-trajectory error than unrestricted or nonendpoint sampling. Neural-reservoir studies have used simulated soft arms to examine control and self-modeling [@naughton2026]. This result adds a complementary question about how neural calibration choices shape a motion forecast. Because generating and fitted forecasts share the prescribed interface and rod mechanics, the comparison isolates the recording-policy effect within this open-loop model.

Saved traces provide a direct next analysis. After confirming that network, policy, readout and time indices are aligned, full-trace neural error can be compared with tip-trajectory error to test which aspects of temporal prediction matter most for the mechanical forecast. A subsequent model can incorporate uncertainty in the neural-to-moment map and rod parameters, then select an additional recording against trajectory risk under the same five-site budget. Calibrating that interface against a physical arm would provide the next test of whether the simulated relationship carries to hardware.

# Conclusion

Under a fixed five-site budget, task-endpoint coverage improved prediction of the specified neural response and the open-loop tip trajectory of a simulated soft arm, whereas the choice of risk criterion did not. In these simulations, selection turned on what a recording set contained rather than on how the criterion ranked candidate sets.

## Reference-key source

Citation keys above map to this original BibTeX source. No fresh citation validation was performed.

```bibtex
% Bibliography for the current manuscript. Keys match the Markdown reference IDs.

@article{ref01,
  author = {Kim, Yongdeok and Yang, Yiyuan and Zhang, Xiaotian and Li, Zhengwei and Vázquez-Guardado, Abraham and Park, Insu and Wang, Jiaojiao and Efimov, Andrew I. and Dou, Zhi and Wang, Yue and Park, Junehu and Luan, Haiwen and Ni, Xinchen and Kim, Yun Seong and Baek, Janice and Park, Joshua Jaehyung and Xie, Zhaoqian and Zhao, Hangbo and Gazzola, Mattia and Rogers, John A. and Bashir, Rashid},
  title = {{Remote control of muscle-driven miniature robots with battery-free wireless optoelectronics}},
  journal = {Science Robotics},
  volume = {8},
  number = {74},
  pages = {eadd1053},
  year = {2023},
  doi = {10.1126/scirobotics.add1053}
}

@article{ref02,
  author = {Min, Hyegi and Wang, Yue and Wang, Jiaojiao and Li, Xiuyuan and Kim, Woong and Aydin, Onur and Kang, Sehong and You, Jae-Sung and Lim, Jongwon and Wolhaupter, Katy and Xu, Yikang and Zhu, Zhengguang and Gu, Jianyu and Li, Xinming and Kim, Yongdeok and Rao, Tarun and Kong, Hyun Joon and Saif, Taher A. and Huang, Yonggang and Rogers, John A. and Bashir, Rashid},
  title = {{Optogenetic neuromuscular actuation of a miniature electronic biohybrid robot}},
  journal = {Science Robotics},
  volume = {10},
  number = {106},
  pages = {eadu5830},
  year = {2025},
  doi = {10.1126/scirobotics.adu5830}
}

@article{ref03,
  author = {Wang, Xingchen and Lv, Bo and Tang, Fengzhen and Wang, Yukai and Liu, Bin and Liu, Lianqing},
  title = {{Biomimetic Visual Information Spatiotemporal Encoding Method for In Vitro Biological Neural Networks}},
  journal = {Biomimetics},
  volume = {10},
  number = {6},
  pages = {359},
  year = {2025},
  doi = {10.3390/biomimetics10060359}
}

@article{ref04,
  author = {Prinz, Astrid A and Bucher, Dirk and Marder, Eve},
  title = {{Similar network activity from disparate circuit parameters}},
  journal = {Nature Neuroscience},
  volume = {7},
  number = {12},
  pages = {1345--1352},
  year = {2004},
  doi = {10.1038/nn1352}
}

@article{ref05,
  author = {Beiran, Manuel and Litwin-Kumar, Ashok},
  title = {{Prediction of neural activity in connectome-constrained recurrent networks}},
  journal = {Nature Neuroscience},
  volume = {28},
  number = {12},
  pages = {2561--2574},
  year = {2025},
  doi = {10.1038/s41593-025-02080-4},
}

@article{ref06,
  author = {Lappalainen, Janne K. and Tschopp, Fabian D. and Prakhya, Sridhama and McGill, Mason and Nern, Aljoscha and Shinomiya, Kazunori and Takemura, Shin-ya and Gruntman, Eyal and Macke, Jakob H. and Turaga, Srinivas C.},
  title = {{Connectome-constrained networks predict neural activity across the fly visual system}},
  journal = {Nature},
  volume = {634},
  number = {8036},
  pages = {1132--1140},
  year = {2024},
  doi = {10.1038/s41586-024-07939-3}
}

@article{ref07,
  author = {Haber, Aleksandar and Molnar, Ferenc and Motter, Adilson E.},
  title = {{State Observation and Sensor Selection for Nonlinear Networks}},
  journal = {IEEE Transactions on Control of Network Systems},
  volume = {5},
  number = {2},
  pages = {694--708},
  year = {2018},
  doi = {10.1109/TCNS.2017.2728201}
}

@article{ref08,
  author = {Sourmpis, Christos and Petersen, Carl CH and Gerstner, Wulfram and Bellec, Guillaume},
  title = {{Biologically informed cortical models predict optogenetic perturbations}},
  journal = {eLife},
  volume = {14},
  pages = {RP106827},
  year = {2026},
  doi = {10.7554/eLife.106827.3},
}

@article{ref09,
  author = {Ogino, Mikito and Sekizawa, Daiki and Kitazono, Jun and Oizumi, Masafumi},
  title = {{Designing optimal perturbation inputs for system identification in neuroscience}},
  journal = {eLife},
  volume = {15},
  pages = {RP110030},
  year = {2026},
  doi = {10.7554/eLife.110030.3},
}

@article{ref10,
  author = {Attia, Ahmed and Alexanderian, Alen and Saibaba, Arvind K},
  title = {{Goal-oriented optimal design of experiments for large-scale Bayesian linear inverse problems}},
  journal = {Inverse Problems},
  volume = {34},
  number = {9},
  pages = {095009},
  year = {2018},
  doi = {10.1088/1361-6420/aad210}
}

@article{ref11,
  author = {Zhong, Shijie and Shen, Wanggang and Catanach, Tommie and Huan, Xun},
  title = {{Goal-Oriented Bayesian Optimal Experimental Design for Nonlinear Models Using Markov Chain Monte Carlo}},
  journal = {SIAM/ASA Journal on Uncertainty Quantification},
  volume = {14},
  number = {1},
  pages = {19--47},
  year = {2026},
  doi = {10.1137/24M1649344}
}

@article{ref12,
  author = {Kreutz, Clemens and Raue, Andreas and Timmer, Jens},
  title = {{Likelihood based observability analysis and confidence intervals for predictions of dynamic models}},
  journal = {BMC Systems Biology},
  volume = {6},
  number = {1},
  pages = {120},
  year = {2012},
  doi = {10.1186/1752-0509-6-120}
}

@article{ref13,
  author = {White, Andrew and Tolman, Malachi and Thames, Howard D. and Withers, Hubert Rodney and Mason, Kathy A. and Transtrum, Mark K.},
  title = {{The Limitations of Model-Based Experimental Design and Parameter Estimation in Sloppy Systems}},
  journal = {PLOS Computational Biology},
  volume = {12},
  number = {12},
  pages = {e1005227},
  year = {2016},
  doi = {10.1371/journal.pcbi.1005227}
}

@article{ref14,
  author = {Gneiting, Tilmann and Raftery, Adrian E},
  title = {{Strictly Proper Scoring Rules, Prediction, and Estimation}},
  journal = {Journal of the American Statistical Association},
  volume = {102},
  number = {477},
  pages = {359--378},
  year = {2007},
  doi = {10.1198/016214506000001437}
}

@article{ref15,
  author = {Waltemath, Dagmar and Adams, Richard and Beard, Daniel A. and Bergmann, Frank T. and Bhalla, Upinder S. and Britten, Randall and Chelliah, Vijayalakshmi and Cooling, Michael T. and Cooper, Jonathan and Crampin, Edmund J. and Garny, Alan and Hoops, Stefan and Hucka, Michael and Hunter, Peter and Klipp, Edda and Laibe, Camille and Miller, Andrew K. and Moraru, Ion and Nickerson, David and Nielsen, Poul and Nikolski, Macha and Sahle, Sven and Sauro, Herbert M. and Schmidt, Henning and Snoep, Jacky L. and Tolle, Dominic and Wolkenhauer, Olaf and Le Novère, Nicolas},
  title = {{Minimum Information About a Simulation Experiment (MIASE)}},
  journal = {PLoS Computational Biology},
  volume = {7},
  number = {4},
  pages = {e1001122},
  year = {2011},
  doi = {10.1371/journal.pcbi.1001122},
}

@article{ref16,
  author = {Walsh, Ian and Fishman, Dmytro and Garcia-Gasulla, Dario and Titma, Tiina and Pollastri, Gianluca and {ELIXIR Machine Learning Focus Group} and Capriotti, Emidio and Casadio, Rita and Capella-Gutierrez, Salvador and Cirillo, Davide and Del Conte, Alessio and Dimopoulos, Alexandros C. and Del Angel, Victoria Dominguez and Dopazo, Joaquin and Fariselli, Piero and Fernández, José Maria and Huber, Florian and Kreshuk, Anna and Lenaerts, Tom and Martelli, Pier Luigi and Navarro, Arcadi and Ó Broin, Pilib and Piñero, Janet and Piovesan, Damiano and Reczko, Martin and Ronzano, Francesco and Satagopam, Venkata and Savojardo, Castrense and Spiwok, Vojtech and Tangaro, Marco Antonio and Tartari, Giacomo and Salgado, David and Valencia, Alfonso and Zambelli, Federico and Harrow, Jennifer and Psomopoulos, Fotis E. and Tosatto, Silvio C. E.},
  title = {{DOME: recommendations for supervised machine learning validation in biology}},
  journal = {Nature Methods},
  volume = {18},
  number = {10},
  pages = {1122--1127},
  year = {2021},
  doi = {10.1038/s41592-021-01205-4},
}

@article{ref17,
  author = {Macleod, Malcolm and Collings, Andrew M. and Graf, Chris and Kiermer, Veronique and Mellor, David and Swaminathan, Sowmya and Sweet, Deborah and Vinson, Valda},
  title = {{The MDAR (Materials Design Analysis Reporting) Framework for transparent reporting in the life sciences}},
  journal = {Proceedings of the National Academy of Sciences},
  volume = {118},
  number = {17},
  pages = {e2103238118},
  year = {2021},
  doi = {10.1073/pnas.2103238118},
}

@article{ref18,
  author = {Chaloner, Kathryn and Verdinelli, Isabella},
  title = {{Bayesian Experimental Design: A Review}},
  journal = {Statistical Science},
  volume = {10},
  number = {3},
  pages = {273--304},
  year = {1995},
  doi = {10.1214/ss/1177009939},
}

@article{ref19,
  author = {Ryan, Elizabeth G. and Drovandi, Christopher C. and McGree, James M. and Pettitt, Anthony N.},
  title = {{A Review of Modern Computational Algorithms for Bayesian Optimal Design}},
  journal = {International Statistical Review},
  volume = {84},
  number = {1},
  pages = {128--154},
  year = {2016},
  doi = {10.1111/insr.12107},
}

@article{ref20,
  author = {Rainforth, Tom and Foster, Adam and Ivanova, Desi R. and Bickford Smith, Freddie},
  title = {{Modern Bayesian Experimental Design}},
  journal = {Statistical Science},
  volume = {39},
  number = {1},
  pages = {100--114},
  year = {2024},
  doi = {10.1214/23-STS915},
}

@article{ref21,
  author = {Alexanderian, Alen and Petra, Noemi and Stadler, Georg and Ghattas, Omar},
  title = {{A Fast and Scalable Method for A-Optimal Design of Experiments for Infinite-dimensional Bayesian Nonlinear Inverse Problems}},
  journal = {SIAM Journal on Scientific Computing},
  volume = {38},
  number = {1},
  pages = {A243--A272},
  year = {2016},
  doi = {10.1137/140992564},
}

@article{ref22,
  author = {Huan, Xun and Marzouk, Youssef M.},
  title = {{Simulation-based optimal Bayesian experimental design for nonlinear systems}},
  journal = {Journal of Computational Physics},
  volume = {232},
  number = {1},
  pages = {288--317},
  year = {2013},
  doi = {10.1016/j.jcp.2012.08.013},
}

@article{ref23,
  author = {Raue, A. and Kreutz, C. and Maiwald, T. and Bachmann, J. and Schilling, M. and Klingmüller, U. and Timmer, J.},
  title = {{Structural and practical identifiability analysis of partially observed dynamical models by exploiting the profile likelihood}},
  journal = {Bioinformatics},
  volume = {25},
  number = {15},
  pages = {1923--1929},
  year = {2009},
  doi = {10.1093/bioinformatics/btp358},
}

@article{ref24,
  author = {Lindley, D. V.},
  title = {{On a Measure of the Information Provided by an Experiment}},
  journal = {The Annals of Mathematical Statistics},
  volume = {27},
  number = {4},
  pages = {986--1005},
  year = {1956},
  doi = {10.1214/aoms/1177728069},
}

@article{ref25,
  author = {Krause, Andreas and Singh, Ajit and Guestrin, Carlos},
  title = {{Near-Optimal Sensor Placements in Gaussian Processes: Theory, Efficient Algorithms and Empirical Studies}},
  journal = {Journal of Machine Learning Research},
  volume = {9},
  number = {8},
  pages = {235--284},
  year = {2008},
  url = {https://jmlr.org/papers/v9/krause08a.html},
}


@article{ref26,
  author = {Ricotti, Leonardo and Trimmer, Barry and Feinberg, Adam W. and Raman, Ritu and Parker, Kevin K. and Bashir, Rashid and Sitti, Metin and Martel, Sylvain and Dario, Paolo and Menciassi, Arianna},
  title = {{Biohybrid actuators for robotics: A review of devices actuated by living cells}},
  journal = {Science Robotics},
  volume = {2},
  number = {12},
  pages = {eaaq0495},
  year = {2017},
  doi = {10.1126/scirobotics.aaq0495},
}

@article{ref27,
  author = {Aydin, Onur and Zhang, Xiaotian and Nuethong, Sittinon and Pagan-Diaz, Gelson J. and Bashir, Rashid and Gazzola, Mattia and Saif, M. Taher A.},
  title = {{Neuromuscular actuation of biohybrid motile bots}},
  journal = {Proceedings of the National Academy of Sciences},
  volume = {116},
  number = {40},
  pages = {19841--19847},
  year = {2019},
  doi = {10.1073/pnas.1907051116},
}

@article{ref28,
  author = {DeMarse, Thomas B. and Wagenaar, Daniel A. and Blau, Axel W. and Potter, Steve M.},
  title = {{The Neurally Controlled Animat: Biological Brains Acting with Simulated Bodies}},
  journal = {Autonomous Robots},
  volume = {11},
  number = {3},
  pages = {305--310},
  year = {2001},
  doi = {10.1023/A:1012407611130},
}

@article{ref29,
  author = {Gutenkunst, Ryan N. and Waterfall, Joshua J. and Casey, Fergal P. and Brown, Kevin S. and Myers, Christopher R. and Sethna, James P.},
  title = {{Universally Sloppy Parameter Sensitivities in Systems Biology Models}},
  journal = {PLoS Computational Biology},
  volume = {3},
  number = {10},
  pages = {e189},
  year = {2007},
  doi = {10.1371/journal.pcbi.0030189},
}

@article{ref30,
  author = {Lal, Thomas Navin and Schr{\"o}der, Michael and Hinterberger, Thilo and Weston, Jason and Bogdan, Martin and Birbaumer, Niels and Sch{\"o}lkopf, Bernhard},
  title = {{Support Vector Channel Selection in BCI}},
  journal = {IEEE Transactions on Biomedical Engineering},
  volume = {51},
  number = {6},
  pages = {1003--1010},
  year = {2004},
  doi = {10.1109/TBME.2004.827827},
}

@article{ref31,
  author = {Jun, James J. and Steinmetz, Nicholas A. and Siegle, Joshua H. and Denman, Daniel J. and Bauza, Marius and Barbarits, Brian and Lee, Albert K. and Anastassiou, Costas A. and Andrei, Alexandru and Ayd{\i}n, {\c{C}}a{\u{g}}atay and Barbic, Mladen and Blanche, Timothy J. and Bonin, Vincent and Couto, Jo{\~a}o and Dutta, Barundeb and Gratiy, Sergey L. and Gutnisky, Diego A. and H{\"a}usser, Michael and Karsh, Bill and Ledochowitsch, Peter and Lopez, Carolina Mora and Mitelut, Catalin and Musa, Silke and Okun, Michael and Pachitariu, Marius and Putzeys, Jan and Rich, P. Dylan and Rossant, Cyrille and Sun, Wei-lung and Svoboda, Karel and Carandini, Matteo and Harris, Kenneth D. and Koch, Christof and O'Keefe, John and Harris, Timothy D.},
  title = {{Fully integrated silicon probes for high-density recording of neural activity}},
  journal = {Nature},
  volume = {551},
  number = {7679},
  pages = {232--236},
  year = {2017},
  doi = {10.1038/nature24636},
}

@article{ref32,
  author = {Lewi, Jeremy and Butera, Robert and Paninski, Liam},
  title = {{Sequential Optimal Design of Neurophysiology Experiments}},
  journal = {Neural Computation},
  volume = {21},
  number = {3},
  pages = {619--687},
  year = {2009},
  doi = {10.1162/neco.2008.08-07-594},
}

@article{ref33,
  author = {Gneiting, Tilmann and Katzfuss, Matthias},
  title = {{Probabilistic Forecasting}},
  journal = {Annual Review of Statistics and Its Application},
  volume = {1},
  number = {1},
  pages = {125--151},
  year = {2014},
  doi = {10.1146/annurev-statistics-062713-085831},
}

@article{ref34,
  author = {Gneiting, Tilmann and Balabdaoui, Fadoua and Raftery, Adrian E.},
  title = {{Probabilistic Forecasts, Calibration and Sharpness}},
  journal = {Journal of the Royal Statistical Society Series B: Statistical Methodology},
  volume = {69},
  number = {2},
  pages = {243--268},
  year = {2007},
  doi = {10.1111/j.1467-9868.2007.00587.x},
}

@article{ref35,
  author = {Dawid, A. P.},
  title = {{The Well-Calibrated Bayesian}},
  journal = {Journal of the American Statistical Association},
  volume = {77},
  number = {379},
  pages = {605--610},
  year = {1982},
  doi = {10.1080/01621459.1982.10477856},
}

@article{ref36,
  author = {Amrhein, Valentin and Greenland, Sander and McShane, Blake},
  title = {{Scientists rise up against statistical significance}},
  journal = {Nature},
  volume = {567},
  number = {7748},
  pages = {305--307},
  year = {2019},
  doi = {10.1038/d41586-019-00857-9},
}

@article{ref37,
  author = {Altman, Douglas G. and Bland, J. Martin},
  title = {{Statistics notes: Absence of evidence is not evidence of absence}},
  journal = {BMJ},
  volume = {311},
  number = {7003},
  pages = {485},
  year = {1995},
  doi = {10.1136/bmj.311.7003.485},
}

@article{ref38,
  author = {Efron, B.},
  title = {{Bootstrap Methods: Another Look at the Jackknife}},
  journal = {The Annals of Statistics},
  volume = {7},
  number = {1},
  pages = {1--26},
  year = {1979},
  doi = {10.1214/aos/1176344552}
}

@article{ref39,
  author = {Field, C. A. and Welsh, A. H.},
  title = {{Bootstrapping Clustered Data}},
  journal = {Journal of the Royal Statistical Society Series B: Statistical Methodology},
  volume = {69},
  number = {3},
  pages = {369--390},
  year = {2007},
  doi = {10.1111/j.1467-9868.2007.00593.x},
}

% Additional references for the endpoint and mechanism extension.
@article{ref40,
  author = {Weber, P. and Kramer, A. and Dingler, C. and Radde, N.},
  title = {Trajectory-oriented Bayesian experiment design versus Fisher A-optimal design: an in depth comparison study},
  journal = {Bioinformatics},
  year = {2012},
  volume = {28},
  number = {18},
  pages = {i535--i541},
  doi = {10.1093/bioinformatics/bts377},
  url = {https://doi.org/10.1093/bioinformatics/bts377}
}

% Author spelling follows the published correction: 10.1371/annotation/ea0193d8-1f7f-492a-b0b7-d877629fdcee.
@article{ref41,
  author = {Raue, Andreas and Schilling, Marcel and Bachmann, Julie and Matteson, Andrew and Schelker, Max and Kaschek, Daniel and Hug, Sabine and Kreutz, Clemens and Harms, Brian D. and Theis, Fabian J. and Klingmüller, Ursula and Timmer, Jens},
  title = {Lessons Learned from Quantitative Dynamical Modeling in Systems Biology},
  journal = {PLOS ONE},
  year = {2013},
  volume = {8},
  number = {9},
  pages = {e74335},
  doi = {10.1371/journal.pone.0074335},
  url = {https://doi.org/10.1371/journal.pone.0074335}
}

@article{ref42,
  author = {Flassig, R. J. and Migal, I. and van der Zalm, E. and Rihko-Struckmann, L. and Sundmacher, K.},
  title = {Rational selection of experimental readout and intervention sites for reducing uncertainties in computational model predictions},
  journal = {BMC Bioinformatics},
  year = {2015},
  volume = {16},
  number = {1},
  pages = {13},
  doi = {10.1186/s12859-014-0436-5},
  url = {https://doi.org/10.1186/s12859-014-0436-5}
}

@article{ref43,
  author = {Thibaut, R. and Compaire, N. and Lesparre, N. and Ramgraber, M. and Laloy, E. and Hermans, T.},
  title = {Comparing Well and Geophysical Data for Temperature Monitoring Within a Bayesian Experimental Design Framework},
  journal = {Water Resources Research},
  year = {2022},
  volume = {58},
  number = {11},
  pages = {e2022WR033045},
  doi = {10.1029/2022WR033045},
  url = {https://doi.org/10.1029/2022WR033045}
}

@article{ref44,
 author = {Mastrogiuseppe, Francesca and Ostojic, Srdjan},
 title = {{Linking Connectivity, Dynamics, and Computations in Low-Rank Recurrent Neural Networks}},
 journal = {Neuron}, year = {2018}, volume = {99}, number = {3}, pages = {609--623.e29},
 doi = {10.1016/j.neuron.2018.07.003}
}
@article{ref45,
 author = {Jagalur-Mohan, Jayanth and Marzouk, Youssef},
 title = {{Batch greedy maximization of non-submodular functions: Guarantees and applications to experimental design}},
 journal = {Journal of Machine Learning Research}, year = {2021}, volume = {22}, number = {252}, pages = {1--62},
 url = {https://jmlr.org/papers/v22/20-1023.html}
}

@inproceedings{ref46,
  author = {Wagenmaker, Andrew and Mi, Lu and Rozsa, Marton and Bull, Matthew S. and Svoboda, Karel and Daie, Kayvon and Golub, Matthew D. and Jamieson, Kevin},
  title = {Active learning of neural population dynamics using two-photon holographic optogenetics},
  booktitle = {Advances in Neural Information Processing Systems},
  volume = {37},
  pages = {31659--31687},
  year = {2024},
  doi = {10.52202/079017-0994},
  url = {https://proceedings.neurips.cc/paper_files/paper/2024/file/381efefc0d765e680451978c0392f637-Paper-Conference.pdf}
}

@article{naughton2026,
 author={Naughton, N. and Tekinalp, A. and Shivam, K. and Kim, S. H. and Khairnar, A. and Kindratenko, V. and Gazzola, M.},
 title={Neural reservoir control of a bio-hybrid soft arm},
 journal={Proceedings of the National Academy of Sciences},
 volume={123}, number={17}, pages={e2522094123}, year={2026}, doi={10.1073/pnas.2522094123}}
@article{gazzola2018,
 author={Gazzola, M. and Dudte, L. H. and McCormick, A. G. and Mahadevan, L.},
 title={Forward and inverse problems in the mechanics of soft filaments},
 journal={Royal Society Open Science}, volume={5}, pages={171628}, year={2018}, doi={10.1098/rsos.171628}}

@article{rusTolley2015,
  author  = {Rus, Daniela and Tolley, Michael T.},
  title   = {Design, Fabrication and Control of Soft Robots},
  journal = {Nature},
  volume  = {521},
  number  = {7553},
  pages   = {467--475},
  year    = {2015},
  doi     = {10.1038/nature14543}
}

@article{tekinalp2024,
  author  = {Tekinalp, Arman and Naughton, Noel and Kim, Seung Hyun and
             Halder, Udit and Gillette, Rhanor and Mehta, Prashant G. and
             Kier, William and Gazzola, Mattia},
  title   = {Topology, Dynamics, and Control of a Muscle-Architected Soft Arm},
  journal = {Proceedings of the National Academy of Sciences},
  volume  = {121},
  number  = {41},
  pages   = {e2318769121},
  year    = {2024},
  doi     = {10.1073/pnas.2318769121}
}

@article{faridSolav2023,
  author  = {Farid, Maor and Solav, Dana},
  title   = {Data-Driven Sensor Placement Optimization for Accurate and Early Prediction of Stochastic Complex Systems},
  journal = {Journal of Sound and Vibration},
  volume  = {543},
  pages   = {117317},
  year    = {2023},
  doi     = {10.1016/j.jsv.2022.117317}
}

@article{zhangFunctional2025,
  author  = {Zhang, Yuan and Fernando, Tyrone and Darouach, Mohamed},
  title   = {Functional Observability, Structural Functional Observability, and Optimal Sensor Placement},
  journal = {IEEE Transactions on Automatic Control},
  volume  = {70},
  number  = {3},
  pages   = {1592--1607},
  year    = {2025},
  doi     = {10.1109/TAC.2024.3462558}
}
```

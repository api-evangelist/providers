---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: D-Wave Agentic Access
  operation_count: 6
  slug: d-wave-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 4
apis:
- baseURL: https://cloud.dwavesys.com/leap/api
  baseurl_source: contract
  description: The Account API from D-Wave — 3 operation(s) for account.
  name: D-Wave Account API
  phrasing_intents:
  - id: getActiveProject
    intent: Get the active Leap project
    question: Which Leap project is my user account currently active on?
  - id: listProjects
    intent: List Leap projects I can access
    question: What Leap projects can I access with my account?
  - id: getProjectToken
    intent: Get a SAPI token for a Leap project
    question: How do I get a SAPI token for a specific Leap project?
  phrasing_ops: 3
  slug: d-wave-account-api
- baseURL: https://cloud.dwavesys.com/sapi/v2
  baseurl_source: declared
  description: The Hybrid API from D-Wave — 1 operation(s) for hybrid.
  name: D-Wave Hybrid API
  phrasing_intents:
  - id: submitHybridProblem
    intent: Submit a hybrid quantum-classical problem
    question: How do I send a large-scale CQM or BQM to a Leap hybrid solver?
  phrasing_ops: 1
  slug: d-wave-hybrid-api
- baseURL: https://api.dwavesys.com/metadata/v1
  baseurl_source: contract
  description: The Regions API from D-Wave — 2 operation(s) for regions.
  name: D-Wave Regions API
  phrasing_intents:
  - id: listRegions
    intent: List Leap regions and SAPI endpoints
    question: Which Leap regions are available for submitting problems?
  - id: getRegion
    intent: Get a Leap region's SAPI endpoint
    question: What SAPI endpoint does a specific Leap region use?
  phrasing_ops: 2
  slug: d-wave-regions-api
artifact_total: 74
collections:
- collection_type: postman
  name: D-Wave Leap Hybrid Solvers Account API
  slug: postman-d-wave-account-api
- collection_type: postman
  name: D-Wave Leap Solvers Account Hybrid API
  slug: postman-d-wave-hybrid-api
- collection_type: postman
  name: D-Wave Leap Hybrid Solvers Account Problems API
  slug: postman-d-wave-problems-api
- collection_type: postman
  name: D-Wave Leap Hybrid Solvers Account QPU API
  slug: postman-d-wave-qpu-api
- collection_type: postman
  name: D-Wave Leap Hybrid Solvers Account Regions API
  slug: postman-d-wave-regions-api
- collection_type: postman
  name: D-Wave Leap Hybrid Account Solvers API
  slug: postman-d-wave-solvers-api
- collection_type: open
  name: D-Wave Leap Hybrid Solvers Account API
  slug: open-d-wave-account-api
- collection_type: open
  name: D-Wave Leap Solvers Account Hybrid API
  slug: open-d-wave-hybrid-api
- collection_type: open
  name: D-Wave Leap Hybrid Solvers
  slug: open-d-wave-hybrid-solvers
- collection_type: open
  name: D-Wave Leap Account API
  slug: open-d-wave-leap-account-api
- collection_type: open
  name: D-Wave Metadata API
  slug: open-d-wave-metadata-api
- collection_type: open
  name: D-Wave Leap Hybrid Solvers Account Problems API
  slug: open-d-wave-problems-api
- collection_type: open
  name: D-Wave Leap Hybrid Solvers Account QPU API
  slug: open-d-wave-qpu-api
- collection_type: open
  name: D-Wave QPU Samplers (Advantage / Advantage2)
  slug: open-d-wave-qpu-samplers
- collection_type: open
  name: D-Wave Leap Hybrid Solvers Account Regions API
  slug: open-d-wave-regions-api
- collection_type: open
  name: D-Wave Leap Hybrid Account Solvers API
  slug: open-d-wave-solvers-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.dwavequantum.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/d-wave/overview
- group: agent
  href: https://artifacts.apis.io/d-wave/agentic-access/d-wave-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/d-wave-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/d-wave/security/d-wave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/d-wave-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/d-wave/authentication/d-wave-authentication.yml
  title: ''
  type: Authentication
  url: authentication/d-wave-authentication.yml
- group: auth
  href: https://artifacts.apis.io/d-wave/scopes/d-wave-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/d-wave-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://www.dwavequantum.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dwavequantum.com/en/latest/
- group: docs
  title: Industrial Optimization Getting Started
  type: Documentation
  url: https://docs.dwavequantum.com/en/industrial_optimization/index_get_started.html
- group: docs
  title: Quantum Research Getting Started
  type: Documentation
  url: https://docs.dwavequantum.com/en/quantum_research/index_get_started.html
- group: docs
  title: Concepts and Terminology
  type: Documentation
  url: https://docs.dwavequantum.com/en/concepts/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dwavequantum.com/build/getting-started/
- group: start
  title: ''
  type: Signup
  url: https://www.dwavequantum.com/get-started-with-d-wave/
- group: start
  title: Leap Sign Up
  type: Signup
  url: https://cloud.dwavesys.com/leap/signup/
- group: start
  title: Leap Cloud Service
  type: Sandbox
  url: https://cloud.dwavesys.com/leap/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dwavesystems
- group: build
  title: D-Wave Examples
  type: GitHubOrganization
  url: https://github.com/dwave-examples
- group: build
  title: Ocean SDK
  type: SDKs
  url: https://github.com/dwavesystems/dwave-ocean-sdk
- group: build
  title: D-Wave Cloud Client (SAPI REST)
  type: SDKs
  url: https://github.com/dwavesystems/dwave-cloud-client
- group: build
  title: dwave-system (sampler composites)
  type: SDKs
  url: https://github.com/dwavesystems/dwave-system
- group: build
  title: dimod (QUBO/Ising sampler API)
  type: SDKs
  url: https://github.com/dwavesystems/dimod
- group: build
  title: dwave-hybrid (decomposition framework)
  type: SDKs
  url: https://github.com/dwavesystems/dwave-hybrid
- group: build
  title: dwave-samplers (classical solvers)
  type: SDKs
  url: https://github.com/dwavesystems/dwave-samplers
- group: build
  title: dwave-optimization (nonlinear models)
  type: SDKs
  url: https://github.com/dwavesystems/dwave-optimization
- group: build
  title: dwave-neal (simulated annealing)
  type: SDKs
  url: https://github.com/dwavesystems/dwave-neal
- group: build
  title: dwave-tabu (tabu solver)
  type: SDKs
  url: https://github.com/dwavesystems/dwave-tabu
- group: build
  title: dwave-greedy (steepest-descent)
  type: SDKs
  url: https://github.com/dwavesystems/dwave-greedy
- group: build
  title: dwave-preprocessing
  type: SDKs
  url: https://github.com/dwavesystems/dwave-preprocessing
- group: build
  title: D-Wave Problem Inspector
  type: Tools
  url: https://github.com/dwavesystems/dwave-inspector
- group: build
  title: minorminer (minor-embedding)
  type: SDKs
  url: https://github.com/dwavesystems/minorminer
- group: build
  title: dwave-graphs (Chimera/Pegasus/Zephyr graphs)
  type: SDKs
  url: https://github.com/dwavesystems/dwave-graphs
- group: build
  title: dwave-gate (gate-model simulator)
  type: SDKs
  url: https://github.com/dwavesystems/dwave-gate
- group: build
  title: penaltymodel
  type: SDKs
  url: https://github.com/dwavesystems/penaltymodel
- group: build
  title: D-Wave PyTorch Plugin
  type: Plugins
  url: https://github.com/dwavesystems/dwave-pytorch-plugin
- group: build
  title: D-Wave scikit-learn Plugin
  type: Plugins
  url: https://github.com/dwavesystems/dwave-scikit-learn-plugin
- group: build
  title: D-Wave Qiskit Plugin
  type: Plugins
  url: https://github.com/dwavesystems/dwave-qiskit-plugin
- group: build
  title: Ocean Docker Images
  type: Tools
  url: https://github.com/dwavesystems/ocean-docker
- group: build
  title: Ocean Devcontainer
  type: Tools
  url: https://github.com/dwavesystems/ocean-devcontainer
- group: docs
  title: Leap IDE Documentation
  type: Documentation
  url: https://github.com/dwavesystems/leapide-docs
- group: build
  title: D-Wave Examples (60+ reference projects)
  type: CodeExamples
  url: https://github.com/dwave-examples
- group: build
  title: D-Wave Example Template
  type: CodeExamples
  url: https://github.com/dwave-examples/template
- group: build
  title: Simple Ocean Programs (intro)
  type: CodeExamples
  url: https://github.com/dwave-examples/simple-ocean-programs
- group: build
  title: Hybrid Computing Notebook
  type: CodeExamples
  url: https://github.com/dwave-examples/hybrid-computing-notebook
- group: build
  title: Pegasus Notebook
  type: CodeExamples
  url: https://github.com/dwave-examples/pegasus-notebook
- group: build
  title: Reverse Annealing Notebook
  type: CodeExamples
  url: https://github.com/dwave-examples/reverse-annealing-notebook
- group: build
  title: Factoring Notebook
  type: CodeExamples
  url: https://github.com/dwave-examples/factoring-notebook
- group: build
  title: Feature Selection Notebook
  type: CodeExamples
  url: https://github.com/dwave-examples/feature-selection-notebook
- group: build
  title: Ocean SDK on PyPI
  type: SDKs
  url: https://pypi.org/project/dwave-ocean-sdk/
- group: build
  title: dwave-cloud-client on PyPI
  type: SDKs
  url: https://pypi.org/project/dwave-cloud-client/
- group: build
  title: dwave-system on PyPI
  type: SDKs
  url: https://pypi.org/project/dwave-system/
- group: build
  title: dimod on PyPI
  type: SDKs
  url: https://pypi.org/project/dimod/
- group: start
  title: Leap Quantum Cloud Service
  type: Portal
  url: https://www.dwavequantum.com/solutions-and-products/cloud-platform/
- group: start
  title: Advantage / Advantage2 Quantum Systems
  type: Portal
  url: https://www.dwavequantum.com/solutions-and-products/systems/
- group: start
  title: D-Wave Launch Program
  type: Portal
  url: https://www.dwavequantum.com/solutions-and-products/professional-services/
- group: company
  title: ''
  type: Blog
  url: https://www.dwavequantum.com/learn/blog/
- group: docs
  title: Resource Library
  type: Documentation
  url: https://www.dwavequantum.com/learn/resource-library/
- group: docs
  title: Featured Applications
  type: Documentation
  url: https://www.dwavequantum.com/learn/featured-applications/
- group: operate
  title: D-Wave Community Forums
  type: Forums
  url: https://support.dwavesys.com/hc/en-us/community/topics
- group: operate
  title: D-Wave Support Center
  type: Support
  url: https://support.dwavesys.com/hc/en-us
- group: operate
  title: Contact D-Wave
  type: Support
  url: https://www.dwavequantum.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dwavequantum.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dwavequantum.com/legal/terms/
- group: docs
  title: Patent Notice
  type: Documentation
  url: https://www.dwavequantum.com/legal/patent-notice/
- group: docs
  title: Investor Relations (NYSE QBTS)
  type: Documentation
  url: https://investor.dwavequantum.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/d-wave-systems
- group: company
  title: ''
  type: Twitter
  url: https://x.com/dwavequantum
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@dwavequantum
- group: commercial
  title: ''
  type: Plans
  url: https://plans/d-wave-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://rate-limits/d-wave-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://finops/d-wave-finops.yml
- group: design
  href: https://artifacts.apis.io/d-wave/vocabulary/d-wave-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/d-wave-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/d-wave/rules/d-wave-rules.yml
  title: ''
  type: SpectralRules
  url: rules/d-wave-rules.yml
created: '2026-05-25T00:00:00.000Z'
description: 'D-Wave Quantum Inc. (NYSE: QBTS) is the leader in commercial quantum annealing computing and developer of the Advantage and Advantage2 quantum systems. D-Wave''s Leap quantum cloud service provides real-time access to D-Wave QPUs and to the Leap hybrid solver family (BQM, CQM, DQM, NL) capable of solving industrial optimization problems with up to ~2 million variables and constraints. The open-source Ocean SDK — dimod, dwave-system, dwave-cloud-client, dwave-hybrid, dwave-samplers, dwave-optimization, minorminer, dwave-inspector, and 40+ companion packages — provides the canonical developer experience, with the underlying Solver API (SAPI) exposed as a versioned REST interface for solver discovery, problem submission, status polling, answer retrieval, and cancellation. Companion APIs include the Metadata API for region discovery and the Leap Account API for OAuth-based project and token management.'
examples:
- key_count: 2
  name: D-Wave Cqm Problem Example
  slug: d-wave-cqm-problem-example
- key_count: 2
  name: D-Wave Leap Projects Example
  slug: d-wave-leap-projects-example
- key_count: 2
  name: D-Wave List Regions Example
  slug: d-wave-list-regions-example
- key_count: 2
  name: D-Wave List Solvers Example
  slug: d-wave-list-solvers-example
- key_count: 2
  name: D-Wave Problem Status Example
  slug: d-wave-problem-status-example
- key_count: 2
  name: D-Wave Qpu Ising Example
  slug: d-wave-qpu-ising-example
- key_count: 2
  name: D-Wave Submit Problem Example
  slug: d-wave-submit-problem-example
features:
- Advantage2 — next-generation annealing quantum computer with Zephyr topology and improved coherence
- Advantage — 5,000+ qubit Pegasus-topology annealing QPU available via Leap cloud
- Leap quantum cloud service — real-time access, 99.9% uptime, subsecond response for many workloads
- Hybrid solvers — BQM, CQM, DQM, NL families supporting up to ~2 million variables and constraints
- NL (Nonlinear) solver — flagship Industrial Optimization solver for general nonlinear formulations
- CQM (Constrained Quadratic Model) solver — equality and inequality constraints, mixed integer support
- Direct QPU access — Ising / QUBO sampling with annealing schedule, num_reads, reverse annealing, h_gain
- Solver API (SAPI) — REST interface for solver discovery, problem submission, status, answer retrieval
- Metadata API — region discovery for routing to correct regional SAPI cluster (na-west, eu-central, etc.)
- Leap Account API — OAuth-based project listing and SAPI token retrieval
- Ocean SDK — Python open-source SDK covering dimod, dwave-system, dwave-cloud-client, hybrid, samplers
- dwave-cloud-client — low-level SAPI REST client; submit_problem, list_solvers, regions, account
- dimod — shared API and data model for QUBO / Ising / CQM / DQM / NL samplers
- dwave-system — DWaveSampler, EmbeddingComposite, LeapHybridSampler family for application code
- dwave-hybrid — asynchronous decomposition framework for building hybrid quantum-classical workflows
- dwave-samplers / dwave-neal / dwave-tabu / dwave-greedy — classical reference solvers and baselines
- dwave-optimization — C++ engine for nonlinear models powering the NL solver workflow
- dwave-preprocessing — common BQM preprocessing techniques (roof duality, fix variables, scale, normalize)
- dwave-inspector — interactive problem inspector for visualizing embeddings and chains
- minorminer — heuristic minor-embedding from logical to physical qubit graph (Pegasus / Zephyr / Chimera)
- dwave-graphs — Chimera, Pegasus, and Zephyr graph generators and algorithms
- dwave-gate — gate-model quantum circuit construction and state-vector simulator
- PyTorch plugin — quantum-classical hybrid ML with PyTorch
- scikit-learn plugin — quantum-classical hybrid solving plugged into scikit-learn pipelines
- Qiskit plugin — D-Wave Ocean plugin for IBM Qiskit interoperability
- Leap IDE — browser-based Jupyter / VS Code environment preconfigured for Ocean development
- 60+ reference applications at github.com/dwave-examples (scheduling, routing, packing, ML, finance, science)
- Five problem types — ising, qubo, bqm, cqm, dqm, nl — with qp / bq / ref encoding formats
- Problem lifecycle — PENDING > IN_PROGRESS > COMPLETED | FAILED | CANCELLED with bulk status polling
- Binary-ref answer downloads using SAPI-token auth for large hybrid answers
- Versioned vendor media types (`application/vnd.dwave.sapi.*+json;version~=3.0`) for API evolution
- D-Wave Launch Program — professional services for quantum onboarding
- Publicly traded as NYSE: QBTS
finops:
- has_sources: true
  method: generated
  name: D-Wave Finops
  primary_unit: ''
  service_category: ''
  slug: d-wave-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/d-wave.png
json_schemas:
- name: D-Wave Constrained Quadratic Model (CQM)
  property_count: 3
  slug: d-wave-cqm-model
- name: D-Wave Problem Answer
  property_count: 9
  slug: d-wave-problem-answer
- name: D-Wave Problem Job
  property_count: 5
  slug: d-wave-problem
- name: D-Wave QPU Properties
  property_count: 16
  slug: d-wave-qpu-properties
- name: D-Wave Solver Configuration
  property_count: 5
  slug: d-wave-solver-configuration
jsonld:
- class_count: 36
  name: D Wave Context
  property_count: 0
  slug: d-wave-context
layout: provider
modified: '2026-05-25'
name: D-Wave
nav: Providers
network: true
overview: 'D-Wave publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Hybrid API, and Regions API. Tagged areas include Quantum Computing, Quantum Annealing, Optimization, Hybrid Quantum-Classical, and Ising.


  The D-Wave catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  D-Wave''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, sandbox, tooling, and 65 more developer resources.'
plans:
- name: D-Wave Plans Pricing
  plan_count: 3
  slug: d-wave-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: D-Wave Rate Limits
  slug: d-wave-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: D-Wave — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: d-wave-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: D-Wave API Rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 6
  slug: d-wave-rules
scopes:
- name: D-Wave Scopes
  scope_count: 1
  slug: d-wave-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.2
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 27.3
    contract_quality: 66.0
    developer_ergonomics: 73.3
    discoverability: 78.6
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 66.7
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/d-wave/d-wave-2026-06-20T175418.png
security:
- kind: authentication
  name: D-Wave Authentication
  slug: d-wave-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: D-Wave Domain Security
  slug: d-wave-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: d-wave
tags:
- Quantum Computing
- Quantum Annealing
- Optimization
- Hybrid Quantum-Classical
- Ising
- QUBO
- Industrial Optimization
- Sampling
- Leap
- Ocean SDK
- SAPI
website: https://www.dwavequantum.com/
---

---
access_model:
  confidence: medium
  label: Public API, undisclosed pricing
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - https://api.cloud.quandela.com/openapi.json
  - https://www.quandela.com/products-and-services/cloud/
  - https://cloud.quandela.com/pricing
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 3
  name: Quandela Agentic Access
  operation_count: 59
  slug: quandela-agentic-access
  summary_line: 59 operations · 31 acting · 3 human-in-the-loop
api_count: 8
apis:
- baseURL: https://api.cloud.quandela.com/
  baseurl_source: declared
  description: APIs related to job token
  name: Quandela Api - Job Token API
  phrasing_intents:
  - id: postApiAuthTokenGenerate
    intent: 'DEPRECATED: Generate a job token (legacy)'
    question: Can I still generate a job token with the older generate endpoint?
  - id: postApiAuthTokenRevoke
    intent: 'DEPRECATED: Revoke a job token (legacy)'
    question: Can I still revoke a job token with the older revoke endpoint?
  - id: getApiAuthTokenByTokenId
    intent: 'DEPRECATED: Get a job token (legacy)'
    question: Can I still fetch a job token with the older get endpoint?
  - id: getApiAuthTokens
    intent: List job tokens
    question: Which job tokens does a user have?
  - id: postApiAuthTokens
    intent: Generate a job token
    question: How do I generate a job token for a user?
  - id: postApiAuthTokensDeleteByIds
    intent: Delete job tokens by ID
    question: How do I delete several job tokens at once?
  - id: postApiAuthTokensReopen
    intent: Reopen a revoked job token
    question: Can I undo a revoked job token?
  - id: postApiAuthTokensRevoke
    intent: Revoke a job token
    question: How do I revoke a job token?
  phrasing_ops: 10
  slug: quandela-api-job-token-api
- baseURL: https://api.cloud.quandela.com/
  baseurl_source: declared
  description: Operations about job - Authenticate by `Cloud Job Token`
  name: Quandela Api - Perceval Job API
  phrasing_intents:
  - id: postApiJob
    intent: 'DEPRECATED: Create a Perceval job (legacy)'
    question: How do I create a Perceval job with the older /api/job endpoint?
  - id: postApiJobCancelByJobId
    intent: 'DEPRECATED: Cancel a Perceval job (legacy)'
    question: How do I cancel a Perceval job with the older /api/job endpoint?
  - id: postApiJobRerunByJobId
    intent: 'DEPRECATED: Rerun a Perceval job (legacy)'
    question: How do I rerun a Perceval job with the older /api/job endpoint?
  - id: getApiJobResultByJobId
    intent: 'DEPRECATED: Get a Perceval job result (legacy)'
    question: How do I fetch the result of a Perceval job with the older /api/job endpoint?
  - id: getApiJobStatusByJobId
    intent: 'DEPRECATED: Get a Perceval job status (legacy)'
    question: How do I check the status of a Perceval job with the older /api/job endpoint?
  - id: postApiJobs
    intent: Submit a new Perceval job
    question: How do I submit a Perceval job to run on Quandela Cloud?
  - id: getApiJobsAvailability
    intent: Check Perceval job availability
    question: Which Perceval job types are currently available?
  - id: postApiJobsByJobIdCancel
    intent: Cancel a Perceval job
    question: How do I cancel a Perceval job on the /api/jobs endpoint?
  phrasing_ops: 12
  slug: quandela-api-perceval-job-api
- baseURL: https://api.cloud.quandela.com/
  baseurl_source: declared
  description: Operations about job token - Authenticate by `Cloud Job Token`
  name: Quandela Api - Perceval Job Token API
  phrasing_intents:
  - id: postApiAuthTokenDelete
    intent: Delete job tokens by key (deprecated)
    question: How do I delete a job token by its key using the deprecated endpoint?
  - id: postApiAuthTokensDelete
    intent: Delete Cloud Job tokens by key (deprecated)
    question: Can I still delete job tokens by keys through the deprecated tokens endpoint?
  - id: getApiTokens
    intent: List job tokens
    question: Which job tokens have I generated?
  - id: postApiTokens
    intent: Generate a job token
    question: How do I generate a job token for a user?
  - id: postApiTokensDelete
    intent: Delete job tokens by key
    question: How do I delete job tokens by key?
  - id: postApiTokensDeleteByIds
    intent: Delete job tokens by id
    question: How do I delete job tokens by their ids?
  - id: postApiTokensReopen
    intent: Reopen a revoked job token
    question: How do I reopen a job token I revoked earlier?
  - id: postApiTokensRevoke
    intent: Revoke a job token
    question: How do I revoke a job token by key?
  phrasing_ops: 11
  slug: quandela-api-perceval-job-token-api
- baseURL: https://api.cloud.quandela.com/
  baseurl_source: declared
  description: Quantum Random Number generation
  name: Quandela QRNG API
  phrasing_intents:
  - id: getQtQrngBytes
    intent: Get random bytes from the quantum random number generator
    question: How do I get raw random bytes from the quantum random number generator?
  - id: getQtQrngInts
    intent: Get random integers from the quantum random number generator
    question: How do I get random integers from the quantum random number generator?
  phrasing_ops: 2
  slug: quandela-qrng-api
- baseURL: https://api.cloud.quandela.com/
  baseurl_source: declared
  description: Quantum Toolbox entrypoints
  name: Quandela Quantum Toolbox API
  phrasing_intents:
  - id: postQtChemistryvqe
    intent: Run a VQE calculation on a molecule
    question: How do I run a variational quantum eigensolver on a molecule's geometry?
  - id: postQtChemistryvqeEstimate
    intent: Estimate a chemistry VQE job
    question: How long would a variational quantum eigensolver on a molecule take?
  - id: getQtChemistryvqeByJobIdResults
    intent: Get results of a chemistry VQE job
    question: Did my variational quantum eigensolver job finish?
  - id: getQtChemistryvqeByJobIdStatus
    intent: Check a chemistry VQE job
    question: Is my variational quantum eigensolver job still running?
  - id: postQtCustomvqe
    intent: Run a custom VQE on a Hamiltonian
    question: How do I run a variational quantum eigensolver on my own Hamiltonian?
  - id: postQtCustomvqeEstimate
    intent: Estimate a custom VQE job
    question: How long would a custom variational quantum eigensolver take?
  - id: getQtCustomvqeByJobIdResults
    intent: Get results of a custom VQE job
    question: How do I retrieve the final answer of a custom VQE job?
  - id: getQtCustomvqeByJobIdStatus
    intent: Check the status of a custom VQE job
    question: Has my custom VQE job finished running yet?
  phrasing_ops: 20
  slug: quandela-quantumtoolbox-api
- baseURL: https://api.cloud.quandela.com/
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Quandela — 1 operation(s) for health.
  name: Quandela Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the service health
    question: Is the Quandela Cloud service up and responding?
  phrasing_ops: 1
  slug: quandela-health-api
- baseURL: https://api.cloud.quandela.com/
  baseurl_source: declared
  conformant_ops: 0
  description: The Openapi.json API from Quandela — 1 operation(s) for openapi.json.
  name: Quandela Openapi.json API
  phrasing_intents:
  - id: getOpenapiJson
    intent: Get the OpenAPI JSON documentation
    question: Where is the OpenAPI JSON file for the Quandela Cloud API?
  phrasing_ops: 1
  slug: quandela-openapi-json-api
- baseURL: https://api.cloud.quandela.com/
  baseurl_source: declared
  conformant_ops: 0
  description: The Qt Openapi.json API from Quandela — 1 operation(s) for qt openapi.json.
  name: Quandela Qt Openapi.json API
  phrasing_intents:
  - id: getQtOpenapiJson
    intent: Get the Qt OpenAPI document
    question: Where is the Qt OpenAPI document served?
  phrasing_ops: 1
  slug: quandela-qt-openapi-json-api
- baseURL: https://api.cloud.quandela.com/
  baseurl_source: declared
  description: The Quandela Cloud Api API from Quandela — 1 operation(s) for quandela cloud api.
  name: Quandela Quandela Cloud API
  phrasing_intents:
  - id: getRoot
    intent: Get the API home page
    question: What does the root of the Quandela Cloud API return?
  phrasing_ops: 1
  slug: quandela-quandela-cloud-api-api
arazzos:
- description: Price a Chemistry VQE workload with the estimator before committing credits, check the Quantum Toolbox concurrency ceiling, submit, poll and collect.
  name: Estimate then run a Chemistry VQE workload on Quandela Quantum Toolbox
  slug: quandela-estimate-and-run-chemistry-vqe
- description: Mint a replacement Cloud Job Token, read the outgoing token's per-platform consumption ledger, then revoke and delete it — the full credential rotation Quandela supports entirely over the API.
  name: Rotate and audit a Quandela Cloud Job Token
  slug: quandela-rotate-and-audit-job-token
- description: Mint a Cloud Job Token, verify account capacity, submit a photonic-circuit job, poll to completion, then retrieve the result and the submission record.
  name: Submit a Perceval job to Quandela Cloud and collect the result
  slug: quandela-submit-and-collect-perceval-job
artifact_total: 23
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Quandela/Perceval/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Quandela/Perceval/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Quandela/Perceval/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/quandela/agentic-access/quandela-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quandela-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/quandela/authentication/quandela-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quandela-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quandela/security/quandela-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quandela-domain-security.yml
- group: design
  href: https://artifacts.apis.io/quandela/conventions/quandela-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quandela-conventions.yml
- group: design
  href: https://artifacts.apis.io/quandela/errors/quandela-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quandela-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quandela/data-model/quandela-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quandela-data-model.yml
- group: design
  href: https://artifacts.apis.io/quandela/conformance/quandela-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quandela-conformance.yml
- group: design
  href: https://artifacts.apis.io/quandela/lifecycle/quandela-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quandela-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.cloud.quandela.com/api/platforms/public
- group: operate
  href: https://artifacts.apis.io/quandela/changelog/quandela-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quandela-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Quandela/Perceval/releases
- group: start
  href: https://artifacts.apis.io/quandela/sandbox/quandela-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/quandela-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/quandela/plans/quandela-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quandela-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quandela/rate-limits/quandela-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quandela-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/quandela/packages/quandela-packages.yml
  title: ''
  type: Packages
  url: packages/quandela-packages.yml
- group: other
  href: https://artifacts.apis.io/quandela/overlays/quandela-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/quandela-cloud-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/quandela/well-known/quandela-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/quandela-well-known.yml
- group: agent
  href: https://artifacts.apis.io/quandela/mcp/quandela-mcp.yml
  title: ''
  type: MCPCandidate
  url: mcp/quandela-mcp.yml
- group: agent
  href: https://artifacts.apis.io/quandela/llms/quandela-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quandela-llms.txt
- group: agent
  href: https://artifacts.apis.io/quandela/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/quandela/skills/quandela-submit-perceval-job.md
  title: Submit a Perceval job to a Quandela QPU and collect the result
  type: AgentSkill
  url: skills/quandela-submit-perceval-job.md
- group: agent
  href: https://artifacts.apis.io/quandela/skills/quandela-run-quantum-toolbox-algorithm.md
  title: Estimate then run a Quandela Quantum Toolbox algorithm
  type: AgentSkill
  url: skills/quandela-run-quantum-toolbox-algorithm.md
- group: agent
  href: https://artifacts.apis.io/quandela/skills/quandela-manage-cloud-job-tokens.md
  title: Mint, rotate, audit and revoke Quandela Cloud Job Tokens
  type: AgentSkill
  url: skills/quandela-manage-cloud-job-tokens.md
- group: agent
  href: https://artifacts.apis.io/quandela/skills/quandela-draw-certified-quantum-randomness.md
  title: Draw certified quantum randomness from Quandela Entropy (QRNG)
  type: AgentSkill
  url: skills/quandela-draw-certified-quantum-randomness.md
- group: design
  href: https://artifacts.apis.io/quandela/arazzo/quandela-submit-and-collect-perceval-job.yml
  title: Submit a Perceval job to Quandela Cloud and collect the result
  type: Arazzo
  url: arazzo/quandela-submit-and-collect-perceval-job.yml
- group: design
  href: https://artifacts.apis.io/quandela/arazzo/quandela-estimate-and-run-chemistry-vqe.yml
  title: Estimate then run a Chemistry VQE workload on Quandela Quantum Toolbox
  type: Arazzo
  url: arazzo/quandela-estimate-and-run-chemistry-vqe.yml
- group: design
  href: https://artifacts.apis.io/quandela/arazzo/quandela-rotate-and-audit-job-token.yml
  title: Rotate and audit a Quandela Cloud Job Token
  type: Arazzo
  url: arazzo/quandela-rotate-and-audit-job-token.yml
- group: company
  title: ''
  type: Website
  url: https://www.quandela.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hub.quandela.com
- group: docs
  title: ''
  type: Documentation
  url: https://perceval.quandela.net/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://perceval.quandela.net/docs/v1.2/getting_started.html
- group: operate
  title: ''
  type: Support
  url: https://community.quandela.com
- group: operate
  title: ''
  type: Community
  url: https://community.quandela.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Quandela
- group: operate
  title: ''
  type: Roadmap
  url: https://www.quandela.com/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.quandela.com/pricing
- group: start
  title: ''
  type: Login
  url: https://account.quandela.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quandela.com/legal-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quandela.com/privacy-policy/
- group: other
  title: ''
  type: Cloud
  url: https://cloud.quandela.com
- group: other
  title: ''
  type: Hub
  url: https://hub.quandela.com
- group: other
  title: ''
  type: Perceval
  url: https://perceval.quandela.net
- group: learn
  title: ''
  type: Tutorials
  url: https://perceval.quandela.net/docs/v0.13/notebooks/Tutorial.html
- group: other
  title: ''
  type: PyPI
  url: https://pypi.org/project/perceval-quandela/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Quandela
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Quandela/Perceval
- group: build
  href: https://artifacts.apis.io/quandela/packages/quandela-packages.yml
  title: ''
  type: SDKs
  url: packages/quandela-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Quandela/Perceval
- group: other
  title: ''
  type: Interop
  url: https://github.com/Quandela/Perceval_Interop
- group: learn
  title: ''
  type: Training
  url: https://training.quandela.com
- group: other
  title: ''
  type: Products
  url: https://www.quandela.com/products-and-services/
- group: other
  title: ''
  type: CloudProduct
  url: https://www.quandela.com/products-and-services/cloud/
- group: other
  title: ''
  type: PercevalProduct
  url: https://www.quandela.com/products-and-services/perceval/
- group: other
  title: ''
  type: AccelerationProgram
  url: https://www.quandela.com/products-and-services/quantum-acceleration-program/
- group: company
  title: ''
  type: Blog
  url: https://www.quandela.com/resources/blog/
- group: company
  title: ''
  type: Careers
  url: https://www.quandela.com/about-us/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.quandela.com/about-us/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quandela
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Quandela_Quantum
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@quandela
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/quandela
- group: commercial
  href: https://artifacts.apis.io/quandela/terms/quandela-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quandela-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quandela/privacy/quandela-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quandela-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quandela/eligibility/quandela-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quandela-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/quandela/data-license/quandela-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quandela-data-license.yml
created: '2026-05-25'
description: 'Quandela is a Paris-region (Massy, France) photonic quantum computing company building modular, scalable, energy-efficient quantum systems driven by deterministic single-photon sources. Its hardware lineup includes Ascella (its first cloud-accessible system), Belenos (a 12-qubit second-generation machine), Canopus, and Mosaiq (its flagship prototyping platform), alongside Prometheus single-photon sources and the Entropy quantum random number generator. Quandela develops Perceval, the open-source Python framework for programming photonic quantum computers, distributed on PyPI as perceval-quandela with the perceval-interop bridges to Qiskit, QuTiP, cQASM and myQLM and the exqalibur native optimisation kernel. It operates Quandela Cloud, which — contrary to an earlier reading of this profile — DOES publish a real, anonymously readable REST contract: OpenAPI 3.0.3 at https://api.cloud.quandela.com/openapi.json, version v2.8.0-rc4, with 55 paths, 59 operations and 54 component schemas,
  plus a Quantum Toolbox sub-specification at /qt-openapi.json. The surface covers Perceval job submission (submit-then-poll, with the circuit carried as an SDK-serialised opaque payload), a self-service Cloud Job Token lifecycle with a per-platform credit ledger, five typed Quantum Toolbox primitives (Chemistry VQE, Custom VQE, CVaR VQE, Graph DSI, Graph Isomorphism) each with a paired cost estimator, and the Entropy QRNG, whose draws return CHSH and min-entropy certification. Authentication is a single declared bearer scheme covering two distinct credentials — an account token from account.quandela.com and a Cloud Job Token minted over the API. Quandela also runs a Quantum Acceleration Program for enterprise pilots in cybersecurity, pharma, chemistry, logistics, finance, energy and aerospace, and publishes a 2024-2030 roadmap to fault-tolerant quantum computing.'
finops:
- has_sources: true
  method: derived
  name: Quandela Finops
  primary_unit: job
  service_category: ''
  slug: quandela-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quandela.png
layout: provider
modified: '2026-08-17'
name: Quandela
nav: Providers
network: true
overview: 'Quandela publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Api - Job Token API, Api - Perceval Job API, Api - Perceval Job Token API, and 6 more. Tagged areas include Quantum Computing, Photonic Quantum, Photonics, Single Photon Sources, and Quantum Hardware.


  The Quandela catalog on APIs.io includes 1 Spectral governance ruleset.


  Quandela''s developer surface includes authentication, changelog, sandbox, documentation, getting-started guide, support, pricing, and 61 more developer resources.'
plans:
- name: Quandela Plans Pricing
  plan_count: 4
  slug: quandela-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 6
  name: Quandela Rate Limits
  slug: quandela-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Quandela API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 9
  slug: quandela-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.96
  coverage:
    artifact_dirs: 37
    catalog_earned: 71.5
    catalog_earned_first_party: 24.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 52.6
    developer_ergonomics: 59.9
    discoverability: 71.4
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quandela/quandela-2026-06-20T192405.png
security:
- kind: authentication
  name: Quandela Authentication
  slug: quandela-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Quandela Domain Security
  slug: quandela-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Draw certified quantum randomness from Quandela Entropy (QRNG)
  slug: quandela-draw-certified-quantum-randomness
  url: https://artifacts.apis.io/quandela/skills/quandela-draw-certified-quantum-randomness.md
- name: Mint, rotate, audit and revoke Quandela Cloud Job Tokens
  slug: quandela-manage-cloud-job-tokens
  url: https://artifacts.apis.io/quandela/skills/quandela-manage-cloud-job-tokens.md
- name: Estimate then run a Quandela Quantum Toolbox algorithm
  slug: quandela-run-quantum-toolbox-algorithm
  url: https://artifacts.apis.io/quandela/skills/quandela-run-quantum-toolbox-algorithm.md
- name: Submit a Perceval job to a Quandela QPU and collect the result
  slug: quandela-submit-perceval-job
  url: https://artifacts.apis.io/quandela/skills/quandela-submit-perceval-job.md
slug: quandela
tags:
- Quantum Computing
- Photonic Quantum
- Photonics
- Single Photon Sources
- Quantum Hardware
- Quantum Cloud
- QPU
- Perceval
- Python SDK
- Quantum Random Number Generation
- Quantum Simulation
- Variational Quantum Algorithms
- Quantum Chemistry
- Graph Algorithms
- Job Orchestration
- Open Source
- France
website: https://www.quandela.com
---

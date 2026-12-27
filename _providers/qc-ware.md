---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 31.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.promethium.qcware.com
  baseurl_source: declared
  description: The Files API from QC Ware — 4 operation(s) for files.
  name: QC Ware Files API
  phrasing_intents:
  - id: get_file
    intent: Get a file or folder
    question: How do I fetch the data for a file or folder by its ID?
  - id: delete_file
    intent: Delete a file or folder
    question: How do I delete a file or directory and everything in it?
  - id: update_file
    intent: Move a file or folder to another parent
    question: How do I move a file or folder under a different parent?
  - id: list_files
    intent: List files in a folder
    question: Which files are in a particular folder?
  - id: create_file
    intent: Create a file or folder
    question: How do I create a new file or folder?
  - id: download_file
    intent: Download a file or zip a folder
    question: How do I download a file?
  - id: create_file_batch
    intent: Create many files or folders at once
    question: Can I create a batch of files and folders in one request?
  phrasing_ops: 7
  slug: qc-ware-files-api
- baseURL: https://api.promethium.qcware.com
  baseurl_source: declared
  description: The Workflows API from QC Ware — 5 operation(s) for workflows.
  name: QC Ware Workflows API
  phrasing_intents:
  - id: list_workflows
    intent: List quantum workflows
    question: Which torsion scans or conformer searches have I submitted?
  - id: create_workflow
    intent: Create a quantum workflow
    question: How do I submit a geometry optimization workflow?
  - id: get_workflow
    intent: Get a quantum workflow
    question: What is the status of one workflow?
  - id: stop_workflow
    intent: Stop a quantum workflow
    question: How do I cancel a workflow that is still running?
  - id: get_workflow_results_numeric
    intent: Get numeric results of a workflow
    question: Where do I get the numeric results of a finished workflow?
  - id: download_results
    intent: Download a workflow's results as a zip
    question: How do I download all the results of a workflow as a zip file?
  phrasing_ops: 6
  slug: qc-ware-workflows-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/qc-ware/overlays/qc-ware-promethium-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qc-ware-promethium-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/qc-ware/security/qc-ware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qc-ware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.qcware.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.promethium.qcware.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/qcware/promethium-examples
- group: docs
  title: ''
  type: APIReference
  url: https://app.promethium.qcware.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/qcware/promethium-examples#getting-started-with-the-promethium-api--software-development-kit-sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qcware
- group: company
  title: ''
  type: Blog
  url: https://www.promethium.qcware.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.promethium.qcware.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.promethium.qcware.com/pricing-details
- group: start
  title: ''
  type: SignUp
  url: https://app.promethium.qcware.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qcware.com/privacy/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://promethium-status.qcware.com/
- group: build
  href: https://artifacts.apis.io/qc-ware/packages/qc-ware-packages.yml
  title: ''
  type: Packages
  url: packages/qc-ware-packages.yml
- group: build
  href: https://artifacts.apis.io/qc-ware/packages/qc-ware-packages.yml
  title: ''
  type: SDKs
  url: packages/qc-ware-packages.yml
- group: build
  href: https://artifacts.apis.io/qc-ware/cli/qc-ware-cli.yml
  title: ''
  type: CLI
  url: cli/qc-ware-cli.yml
- group: auth
  href: https://artifacts.apis.io/qc-ware/authentication/qc-ware-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qc-ware-authentication.yml
- group: design
  href: https://artifacts.apis.io/qc-ware/conventions/qc-ware-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qc-ware-conventions.yml
- group: design
  href: https://artifacts.apis.io/qc-ware/lifecycle/qc-ware-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qc-ware-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/qc-ware/changelog/qc-ware-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qc-ware-changelog.yml
- group: design
  href: https://artifacts.apis.io/qc-ware/conformance/qc-ware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qc-ware-conformance.yml
- group: auth
  href: https://artifacts.apis.io/qc-ware/conformance/qc-ware-conformance.yml
  title: ''
  type: Compliance
  url: conformance/qc-ware-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/qc-ware/plans/qc-ware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qc-ware-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qc-ware/rate-limits/qc-ware-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qc-ware-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/qc-ware/llms/qc-ware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qc-ware-llms.txt
- group: agent
  href: https://artifacts.apis.io/qc-ware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qc-ware/data-model/qc-ware-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qc-ware-data-model.yml
- group: design
  href: https://artifacts.apis.io/qc-ware/errors/qc-ware-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qc-ware-problem-types.yml
created: '2026-08-26'
description: QC Ware is a quantum and GPU-accelerated computational chemistry company based in Palo Alto, California. Its commercial product is Promethium, a cloud-native quantum chemistry platform that runs ab initio DFT and TD-DFT calculations on NVIDIA A100/V100 GPUs for systems up to roughly 2,000 atoms, used by pharmaceutical and materials-science discovery teams. Promethium exposes a public REST API at api.promethium.qcware.com covering workflow submission (single point, geometry optimization, conformer search, torsion scan, interaction energy / F-SAPT, reaction path and transition state optimization) and a file/project store, plus a Python SDK and a `promethium`/`pm` command-line tool. QC Ware also ran Forge, an earlier quantum computing cloud service with a Python client library, and hosts the Q2B quantum computing conference series.
examples:
- key_count: 5
  name: QC Ware Conformer Search Request
  slug: qc-ware-conformer-search-request
- key_count: 5
  name: QC Ware Geometry Optimization Request
  slug: qc-ware-geometry-optimization-request
- key_count: 5
  name: QC Ware Single Point Calculation Request
  slug: qc-ware-single-point-calculation-request
finops:
- has_sources: true
  method: derived
  name: QC Ware Finops
  primary_unit: hour
  service_category: ''
  slug: qc-ware-finops
  template: false
image: https://cdn.prod.website-files.com/6422991955e15300c0604528/642fbef90d1ede08ed7eee51_openg.avif
layout: provider
modified: '2026-08-26'
name: QC Ware
nav: Providers
network: true
overview: 'QC Ware publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Files API and Workflows API. Tagged areas include Company, Quantum Computing, Computational Chemistry, Quantum Chemistry, and Drug Discovery.


  The QC Ware catalog on APIs.io includes 1 Spectral governance ruleset.


  QC Ware''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 22 more developer resources.'
plans:
- name: QC Ware Plans Pricing
  plan_count: 3
  slug: qc-ware-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: QC Ware Rate Limits
  slug: qc-ware-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: QC Ware API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: qc-ware-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 12.1
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.41
  coverage:
    artifact_dirs: 32
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 58.5
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 54.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qc-ware/qc-ware-2026-09-02T152422.png
security:
- kind: authentication
  name: QC Ware Authentication
  slug: qc-ware-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: QC Ware Domain Security
  slug: qc-ware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: qc-ware-manage-promethium-files
  slug: qc-ware-manage-promethium-files
  url: https://artifacts.apis.io/qc-ware/skills/qc-ware-manage-promethium-files.md
- name: qc-ware-submit-quantum-chemistry-workflow
  slug: qc-ware-submit-quantum-chemistry-workflow
  url: https://artifacts.apis.io/qc-ware/skills/qc-ware-submit-quantum-chemistry-workflow.md
slug: qc-ware
tags:
- Company
- Quantum Computing
- Computational Chemistry
- Quantum Chemistry
- Drug Discovery
- Materials Science
- Scientific Computing
- GPU Computing
- Life Sciences
- Simulation
website: https://www.qcware.com/
---

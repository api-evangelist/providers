---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: http://www.upmem.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sdk.upmem.com/stable/
- group: start
  title: ''
  type: GettingStarted
  url: https://sdk.upmem.com/stable/02_HelloWorld.html
- group: operate
  title: ''
  type: Support
  url: https://sdk.upmem.com/stable/ggg_ReportingErrors.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upmem
- group: build
  href: https://artifacts.apis.io/upmem/packages/upmem-packages.yml
  title: ''
  type: Packages
  url: packages/upmem-packages.yml
- group: build
  href: https://artifacts.apis.io/upmem/packages/upmem-packages.yml
  title: ''
  type: SDKs
  url: packages/upmem-packages.yml
- group: build
  href: https://artifacts.apis.io/upmem/cli/upmem-cli.yml
  title: ''
  type: CLI
  url: cli/upmem-cli.yml
- group: start
  href: https://artifacts.apis.io/upmem/sandbox/upmem-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/upmem-sandbox.yml
- group: design
  href: https://artifacts.apis.io/upmem/lifecycle/upmem-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/upmem-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/upmem/changelog/upmem-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/upmem-changelog.yml
- group: agent
  href: https://artifacts.apis.io/upmem/llms/upmem-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upmem-llms.txt
- group: auth
  href: https://artifacts.apis.io/upmem/security/upmem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upmem-domain-security.yml
created: '2026-07-17'
description: UPMEM is a French fabless semiconductor company pioneering Processing-In-Memory (PIM). Its Data Processing Units (DPUs) are embedded directly in DRAM on standard DIMM modules, putting thousands of programmable cores inside memory to accelerate data-intensive workloads such as analytics, genomics, and AI inference. Developers program DPUs in C using the UPMEM DPU SDK (LLVM-based compiler, DPU runtime, C/C++/Java/Python host libraries, dpu-lldb debugger, and a functional simulator), distributed from sdk.upmem.com and an APT PPA. UPMEM publishes no hosted web API; its developer surface is the SDK and an open-source GitHub organization. The corporate website (www.upmem.com) is offline as of 2026-07-21, while the SDK documentation and release archive remain live.
image: https://sdk.upmem.com/2025.1.0/_static/UPMEM.png
layout: provider
modified: '2026-07-21'
name: Upmem
nav: Providers
network: true
overview: 'Upmem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Processing In Memory, Hardware Acceleration, and Data Processing.


  Upmem''s developer surface includes documentation, getting-started guide, support, CLI, sandbox, changelog, and 7 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 17.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Upmem Domain Security
  slug: upmem-domain-security
  summary_line: no transport/DNS hardening detected
slug: upmem
tags:
- Company
- Semiconductors
- Processing In Memory
- Hardware Acceleration
- Data Processing
- Developer Tools
- SDK
website: http://www.upmem.com/
---

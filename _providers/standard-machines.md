---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted grading API for the FrontierChip chip physical-design benchmark. The FrontierChip README says the grader runs on this API and requires an API key (FC_API_KEY, sent as a Bearer token); the offic
  name: FrontierChip Hosted Grading API
  slug: frontierchip-hosted-grading-api
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/standard-machines/cli/standard-machines-cli.yml
  title: ''
  type: CLI
  url: cli/standard-machines-cli.yml
- group: design
  href: https://artifacts.apis.io/standard-machines/conventions/standard-machines-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/standard-machines-conventions.yml
- group: design
  href: https://artifacts.apis.io/standard-machines/conventions/standard-machines-conventions.yml
  title: ''
  type: Conventions
  url: conventions/standard-machines-conventions.yml
- group: auth
  href: https://artifacts.apis.io/standard-machines/authentication/standard-machines-authentication.yml
  title: ''
  type: Authentication
  url: authentication/standard-machines-authentication.yml
- group: design
  href: https://artifacts.apis.io/standard-machines/lifecycle/standard-machines-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/standard-machines-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/standard-machines/hosts/standard-machines-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/standard-machines-hosts.yml
- group: other
  href: https://artifacts.apis.io/standard-machines/vendors/standard-machines-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/standard-machines-vendors.yml
- group: build
  href: https://artifacts.apis.io/standard-machines/packages/standard-machines-packages.yml
  title: ''
  type: SDKs
  url: packages/standard-machines-packages.yml
- group: build
  href: https://artifacts.apis.io/standard-machines/packages/standard-machines-packages.yml
  title: ''
  type: Packages
  url: packages/standard-machines-packages.yml
- group: auth
  href: https://artifacts.apis.io/standard-machines/security/standard-machines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/standard-machines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://standardmachines.com
- group: other
  title: FrontierChip
  type: Benchmark
  url: https://standardmachines.com/fc
- group: other
  title: Launching Standard Machines
  type: Article
  url: https://standardmachines.com/launch
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/standardmachines
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/standardmachines/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/stanmachines
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/standard-machines
coverage:
  checked: '2026-12-23'
  detail: The FrontierChip hosted grading API is live (GET /v1/health and /v1/meta return 200 from service fc-grading-api) and its README documents only the base URL and FC_API_KEY, but no OpenAPI or other contract is published (the FastAPI /openapi.json, /docs and /redoc routes 404 at the root and under /v1, and the standardmachines/frontierchip repo holds no spec file).
  evidence:
  - status: 200
    url: https://api.frontierchip.standardmachines.com/v1/health
  - status: 200
    url: https://api.frontierchip.standardmachines.com/v1/meta
  - status: 404
    url: https://api.frontierchip.standardmachines.com/openapi.json
  - status: 404
    url: https://api.frontierchip.standardmachines.com/v1/openapi.json
  - status: 404
    url: https://api.frontierchip.standardmachines.com/docs
  - status: 200
    url: https://github.com/standardmachines/frontierchip
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Standard Machines is a Y Combinator-backed research company focused on automating advanced chip design. It builds reinforcement-learning environments for long-horizon chip design tasks, with the goal of letting small teams take advanced chips from architecture to tape-out in months rather than years. Its first public release is FrontierChip, a benchmark and leaderboard that measures how well frontier AI models perform end-to-end physical design. The company runs no developer portal; its only API is the key-gated FrontierChip hosted grading API (api.frontierchip.standardmachines.com), described in the FrontierChip GitHub README and used by the frontierchip CLI, with no published machine-readable contract.
examples:
- key_count: 10
  name: Standard Machines Frontierchip Meta Example
  slug: standard-machines-frontierchip-meta-example
image: https://standardmachines.com/favicon.png?v=2
layout: provider
modified: '2026-12-23'
name: Standard Machines
nav: Providers
network: true
overview: 'Standard Machines is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Chip Design, Semiconductors, and Electronic Design Automation.


  Standard Machines'' developer surface includes CLI, authentication, and 15 more developer resources.'
plans:
- name: Standard Machines Plans Pricing
  plan_count: 0
  slug: standard-machines-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Standard Machines Rate Limits
  slug: standard-machines-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 16.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.29
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Standard Machines Authentication
  slug: standard-machines-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Standard Machines Domain Security
  slug: standard-machines-domain-security
  summary_line: TLSv1.3 · HSTS
slug: standard-machines
tags:
- Company
- Artificial Intelligence
- Chip Design
- Semiconductors
- Electronic Design Automation
- Reinforcement Learning
- Benchmarks
website: https://standardmachines.com
---

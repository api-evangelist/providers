---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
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
    cli: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/blockspaces/llms/blockspaces-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blockspaces-llms.txt
- group: agent
  href: https://artifacts.apis.io/blockspaces/well-known/blockspaces-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blockspaces-well-known.yml
- group: other
  href: https://artifacts.apis.io/blockspaces/hosts/blockspaces-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blockspaces-hosts.yml
- group: other
  href: https://artifacts.apis.io/blockspaces/vendors/blockspaces-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blockspaces-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.blockspaces.com/public/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blockspaces.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BlockSpaces
- group: auth
  href: https://artifacts.apis.io/blockspaces/security/blockspaces-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockspaces-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blockspaces.com/
- group: company
  title: ''
  type: Blog
  url: https://www.blockspaces.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.blockspaces.com/contact-us
coverage:
  checked: '2026-10-12'
  detail: Documentation is served via Gitbook with heavy JavaScript and no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://docs.blockspaces.com/user-documentation
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-12'
description: BlockSpaces provides a Bitcoin-native collateral and risk management platform for financial institutions. It offers the ARCC infrastructure that automates contract enforcement, enabling banks and credit unions to offer Bitcoin-backed loans, forwards, and structured products with deterministic settlement. The platform includes APIs for digital asset readiness, collateral management, and integration with existing financial systems, targeting the institutional finance market.
image: https://cdn.prod.website-files.com/67c731a5cf016aa4d809c0c3/6835d95dbba7febf49980e5d_(W)%20BlockSpaces%20ARC%20Security%20%26%20Privacy%20(1200%20x%20630%20px).png
layout: provider
modified: '2026-10-12'
name: BlockSpaces
nav: Providers
network: true
overview: 'BlockSpaces is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bitcoin, Finance, Collateral, Institutional, and Risk Management.


  BlockSpaces'' developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blockspaces/blockspaces-2026-11-03T122014.png
security:
- kind: domain-security
  name: BlockSpaces Domain Security
  slug: blockspaces-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blockspaces
tags:
- Bitcoin
- Finance
- Collateral
- Institutional
- Risk Management
website: https://www.blockspaces.com/
---

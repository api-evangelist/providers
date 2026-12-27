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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/efginternational
- group: other
  href: https://artifacts.apis.io/efginternational/hosts/efginternational-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/efginternational-hosts.yml
- group: other
  href: https://artifacts.apis.io/efginternational/vendors/efginternational-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/efginternational-vendors.yml
- group: auth
  href: https://artifacts.apis.io/efginternational/security/efginternational-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/efginternational-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.efginternational.com
coverage:
  checked: '2026-12-21'
  detail: the provider's public website loads but no machine‑readable API specification (OpenAPI/GraphQL/AsyncAPI) could be found despite probing common spec URLs and the documentation page.
  evidence:
  - status: 200
    url: https://www.efginternational.com/us
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Efginternational is a company identified in the API Evangelist secondary‑market harvest. Public information about its operations, products, or services is not currently available online. No official website, documentation, or developer portal could be located despite attempts to access the listed equityzen.com stub page, which returned access‑denied responses. Consequently, details about its API offerings, authentication methods, or usage policies remain unknown at this time.
layout: provider
modified: '2026-11-30'
name: Efginternational
nav: Providers
network: true
overview: Efginternational is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Integration, Technology, and Private Banking.
random_paper: 26
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 20.4
      score: 2.7
      weight: 0.15
    base: 5.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.43
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Efginternational Domain Security
  slug: efginternational-domain-security
  summary_line: TLSv1.3 · DMARC
slug: efginternational
tags:
- Company
- Data
- Integration
- Technology
- Private Banking
- Asset Management
- Wealth Services
- Investment Solutions
- Institutional Clients
- Financial Services
website: https://www.efginternational.com
---

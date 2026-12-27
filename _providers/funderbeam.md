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
api_count: 1
apis:
- description: Funderbeam provides a secondary market platform for private company shares.
  name: Funderbeam API
  slug: funderbeam-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/funderbeam/hosts/funderbeam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/funderbeam-hosts.yml
- group: other
  href: https://artifacts.apis.io/funderbeam/vendors/funderbeam-vendors.yml
  title: ''
  type: Vendors
  url: vendors/funderbeam-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Funderbeam
- group: auth
  href: https://artifacts.apis.io/funderbeam/security/funderbeam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/funderbeam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://funderbeam.com
coverage:
  checked: '2026-12-02'
  detail: Docs page https://www.funderbeam.com/docs returns a JavaScript‑rendered SPA, no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://www.funderbeam.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Funderbeam is a global secondary market platform that enables investors to buy and sell shares of private companies, providing liquidity for startup equity. The service connects founders, investors, and secondary market participants through a digital marketplace, offering tools for valuation, compliance, and transaction management. It aims to democratize access to private company investments and streamline secondary trading processes.
layout: provider
modified: '2026-12-02'
name: Funderbeam
nav: Providers
network: true
overview: Funderbeam is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Finance, Investment, and Secondary Market.
random_paper: 9
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.21
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 4.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Funderbeam Domain Security
  slug: funderbeam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: funderbeam
tags:
- Company
- Marketplace
- Finance
- Investment
- Secondary Market
website: https://funderbeam.com
---

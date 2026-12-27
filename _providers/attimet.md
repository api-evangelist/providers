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
- group: other
  href: https://artifacts.apis.io/attimet/hosts/attimet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/attimet-hosts.yml
- group: other
  href: https://artifacts.apis.io/attimet/vendors/attimet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/attimet-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/attimet
- group: auth
  href: https://artifacts.apis.io/attimet/security/attimet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/attimet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://attimet.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/attimet/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@attimet.com
created: '2026-12-09'
description: 'attimet ("At Time T") is a San Francisco company founded in 2024 and backed by Y Combinator (Fall 2024 batch). It describes itself as "Building the Prime Radiant": a system for modeling one realized past and infinite possible futures, to be applied to financial markets and, ultimately, to managing the world''s assets. Its public site is a single landing page with contact and careers email addresses; it publishes no developer portal, API documentation, or public API.'
layout: provider
modified: '2026-12-09'
name: attimet
nav: Providers
network: true
overview: 'attimet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Trading, Artificial Intelligence, and Financial Markets.


  attimet''s developer surface includes support and 6 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.91
      facet: regulatory
      mean: 20.6
      score: 1.2
      weight: 0.15
    base: 6.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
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
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 1.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: attimet Domain Security
  slug: attimet-domain-security
  summary_line: TLSv1.3
slug: attimet
tags:
- Company
- Finance
- Trading
- Artificial Intelligence
- Financial Markets
- Forecasting
- Y Combinator
website: https://attimet.com/
---

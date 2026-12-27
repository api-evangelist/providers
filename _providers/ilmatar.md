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
  href: https://artifacts.apis.io/ilmatar/hosts/ilmatar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ilmatar-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ilmatar.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://ilmatar.com/contact-us/media/
- group: auth
  href: https://artifacts.apis.io/ilmatar/security/ilmatar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ilmatar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ilmatar.com
coverage:
  checked: '2026-12-14'
  detail: Ilmatar provides no public API documentation or machine-readable contracts.
  evidence:
  - status: 0
    url: https://api.ilmatar.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Ilmatar is a leading Independent Power Producer (IPP) and renewable energy developer in the Nordics. It generates clean electricity sustainably and efficiently from natural sources such as wind and sun, and incorporates energy storage to enhance a flexible energy ecosystem. The company focuses on sustainable power generation and innovative renewable solutions across the region.
image: https://ilmatar.com/wp-content/uploads/2024/06/Website-front-page-2.jpg
layout: provider
modified: '2026-12-13'
name: Ilmatar
nav: Providers
network: true
overview: Ilmatar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Renewable Energy, IPP, Scandinavia, and Cleantech.
random_paper: 26
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 13.2
      score: 5.5
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ilmatar Domain Security
  slug: ilmatar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ilmatar
tags:
- Company
- Renewable Energy
- IPP
- Scandinavia
- Cleantech
website: https://ilmatar.com
---

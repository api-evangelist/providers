---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: Provides information about Metalink services and offerings.
  name: Metalink API
  slug: metalink-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/metalink/plans/metalink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metalink-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/metalink/hosts/metalink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metalink-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.metalink.net/index.php/support/
- group: company
  title: ''
  type: Blog
  url: https://www.metalink.net/index.php/blog/
- group: auth
  href: https://artifacts.apis.io/metalink/security/metalink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metalink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.metalink.net/
coverage:
  checked: '2026-12-16'
  detail: Provider's documentation site renders content via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://www.metalink.net/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: MetaLINK Technologies provides high-speed internet, phone, TV, and email services to residential customers in Ohio, Indiana, and Michigan. Built by locals for locals, the company offers unlimited fiber and wireless plans with no contracts, free installation, and promotional credits. It emphasizes reliable connectivity, local support, and community-focused service, aiming to bridge the digital divide in rural areas.
image: https://www.metalink.net/wp-content/uploads/2025/10/Header-Section-Images.png
layout: provider
modified: '2026-12-15'
name: Metalink
nav: Providers
network: true
overview: 'Metalink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Internet, Telecommunications, Ohio, Indiana, and Michigan.


  Metalink''s developer surface includes support, engineering blog, and 4 more developer resources.'
plans:
- name: Metalink Plans Pricing
  plan_count: 3
  slug: metalink-plans-pricing
random_paper: 13
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 20.4
      score: 3.6
      weight: 0.15
    base: 12.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Metalink Domain Security
  slug: metalink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metalink
tags:
- Internet
- Telecommunications
- Ohio
- Indiana
- Michigan
- Residential
website: https://www.metalink.net/
---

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
  href: https://artifacts.apis.io/isric-world-soil-information/hosts/isric-world-soil-information-hosts.yml
  title: ''
  type: Hosts
  url: hosts/isric-world-soil-information-hosts.yml
- group: other
  href: https://artifacts.apis.io/isric-world-soil-information/vendors/isric-world-soil-information-vendors.yml
  title: ''
  type: Vendors
  url: vendors/isric-world-soil-information-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://isric.org/privacy-and-personal-data/
- group: company
  title: ''
  type: Newsroom
  url: https://isric.org/news/
- group: auth
  href: https://artifacts.apis.io/isric-world-soil-information/security/isric-world-soil-information-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isric-world-soil-information-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.isric.org
- group: other
  href: https://artifacts.apis.io/isric-world-soil-information/privacy/isric-world-soil-information-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/isric-world-soil-information-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://www.isric.org
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: ISRIC – World Soil Information is the global reference centre for trusted soil data and knowledge. Since 1966 it provides quality‑assessed soil information, standards, tools and capacity‑strengthening services to researchers, policymakers and practitioners worldwide to address environmental and societal challenges.
image: https://isric.org//media/x3wdi4gc/01.jpg?width=1200&height=630&quality=80&format=jpg&rmode=crop&rxy=0.5,0.5
layout: provider
modified: '2026-10-23'
name: ISRIC - World Soil Information
nav: Providers
network: true
overview: ISRIC - World Soil Information is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Soil Data, soil standards, Research Support, policy support, and environmental information.
random_paper: 14
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.51
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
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
  previous_composite: 6.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/isric-world-soil-information/isric-world-soil-information-2026-11-03T134044.png
security:
- kind: domain-security
  name: ISRIC - World Soil Information Domain Security
  slug: isric-world-soil-information-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: isric-world-soil-information
tags:
- Soil Data
- soil standards
- Research Support
- policy support
- environmental information
- Land Management
website: http://www.isric.org
---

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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/d2-solutions/llms/d2-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/d2-solutions-llms.txt
- group: other
  href: https://artifacts.apis.io/d2-solutions/hosts/d2-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/d2-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/d2-solutions/vendors/d2-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/d2-solutions-vendors.yml
- group: auth
  href: https://artifacts.apis.io/d2-solutions/security/d2-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/d2-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://d2groups.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://d2groups.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-11-30'
description: D2 Groups is a design and branding consultancy that creates meaningful environments and brand experiences for businesses and institutions. Their services span architecture, interior design, branding, and construction coordination, focusing on sustainability, LEED certification, and user‑centered design. They partner with clients to deliver strategic, high‑impact spaces that support productivity, wellbeing, and brand growth.
layout: provider
modified: '2026-11-30'
name: D2 Groups
nav: Providers
network: true
overview: D2 Groups is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Design, Branding, Architecture, Interior Design, and Sustainability.
random_paper: 3
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.25
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.2
  provenance: null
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
security:
- kind: domain-security
  name: D2 Groups Domain Security
  slug: d2-solutions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: d2-solutions
tags:
- Design
- Branding
- Architecture
- Interior Design
- Sustainability
website: https://d2groups.com/
---

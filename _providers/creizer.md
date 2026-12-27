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
  href: https://artifacts.apis.io/creizer/hosts/creizer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/creizer-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://creizer.com/terminos-y-condiciones-embajadores/
- group: company
  title: ''
  type: Blog
  url: https://creizer.com/blog/
- group: auth
  href: https://artifacts.apis.io/creizer/security/creizer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creizer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.creizer.com/
coverage:
  checked: '2026-12-15'
  detail: Provider's website hosts no machine‑readable API specification and attempts to fetch common spec URLs return 404.
  evidence:
  - status: 200
    url: https://www.creizer.com/
  - status: 0
    url: https://api.creizer.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Creizer provides flexible credit solutions tailored for e‑commerce merchants in Mexico, offering financing from 100,000 to 4,000,000 MXN with repayment terms aligned to sales performance and rapid response times under 72 hours. The platform aims to empower online sellers to scale their businesses by accessing capital without traditional banking hurdles, emphasizing quick approval, adaptable payment schedules, and support throughout the growth journey.
image: https://i0.wp.com/creizer.com/wp-content/uploads/2026/08/cropped-creizer-favicon.png?fit=512%2C512&ssl=1
layout: provider
modified: '2026-12-14'
name: Creizer
nav: Providers
network: true
overview: 'Creizer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Credit and Marketplace Sellers.


  Creizer''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 6.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Creizer Domain Security
  slug: creizer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: creizer
tags:
- Credit
- Marketplace Sellers
website: https://www.creizer.com/
---

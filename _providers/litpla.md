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
  href: https://artifacts.apis.io/litpla/hosts/litpla-hosts.yml
  title: ''
  type: Hosts
  url: hosts/litpla-hosts.yml
- group: other
  href: https://artifacts.apis.io/litpla/vendors/litpla-vendors.yml
  title: ''
  type: Vendors
  url: vendors/litpla-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://litpla.com/terms/
- group: company
  title: ''
  type: Newsroom
  url: https://litpla.com/news/
- group: auth
  href: https://artifacts.apis.io/litpla/security/litpla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/litpla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://litpla.com
coverage:
  checked: '2026-12-06'
  detail: No machine‑readable API specification was found despite the public website being accessible.
  evidence:
  - status: 200
    url: https://litpla.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Litpla Inc. operates LittlePlanet, a next‑generation indoor kids theme park in Japan that blends digital interactive experiences with physical play. The venue offers attractions such as AR sand play, digital ball pools, 3D racing, and creative workshops, aiming to stimulate children’s imagination and curiosity. Visitors can purchase tickets online, join group bookings, and access multilingual guides. The company also provides corporate and educational partnership programs, and maintains an official app for reservations and promotions.
image: https://cdn.getshifter.co/535015a65d959a2497c16a96b24160c47bc105c9/uploads/2023/08/ad855ce0dc1b1da81f95962fbabf37c2.jpg
layout: provider
modified: '2026-12-05'
name: Litpla
nav: Providers
network: true
overview: Litpla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Kids, Theme Park, Japan, and Entertainment.
random_paper: 6
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.32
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/litpla/litpla-2026-12-08T224938.png
security:
- kind: domain-security
  name: Litpla Domain Security
  slug: litpla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: litpla
tags:
- Company
- Kids
- Theme Park
- Japan
- Entertainment
website: https://litpla.com
---

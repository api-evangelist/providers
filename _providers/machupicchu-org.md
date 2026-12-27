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
api_count: 1
apis:
- description: API reference not publicly available; no machine-readable spec discovered.
  name: Machu Picchu API
  slug: machu-picchu-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/machupicchu-org/hosts/machupicchu-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/machupicchu-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/machupicchu-org/vendors/machupicchu-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/machupicchu-org-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.machupicchu.org/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/machupicchu-org/security/machupicchu-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/machupicchu-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://machupicchu.org/
coverage:
  checked: '2026-11-17'
  detail: Machu Picchu provides travel information and booking assistance, not a software product with a public API.
  evidence:
  - status: 200
    url: https://www.machupicchu.org/
  reason: not-a-software-company
  state: none
created: '2026-11-17'
description: Machupicchu.org is a travel companion website founded in 1997, offering expert guides, travel tips, and comprehensive information on Machu Picchu and World Heritage sites worldwide. It provides detailed itineraries, ticket options, cultural insights, and booking assistance for destinations such as Machu Picchu, Chichen Itza, the Great Wall of China, and many others, serving travelers seeking heritage experiences.
image: https://www.machupicchu.org/wp-content/uploads/frontpage1080c.jpg
layout: provider
modified: '2026-11-17'
name: Machu Picchu
nav: Providers
network: true
overview: Machu Picchu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Heritage, Guides, Tourism, and Peru.
random_paper: 15
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - peru
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/machupicchu-org/machupicchu-org-2026-12-08T225703.png
security:
- kind: domain-security
  name: Machu Picchu Domain Security
  slug: machupicchu-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: machupicchu-org
tags:
- Travel
- Heritage
- Guides
- Tourism
- Peru
website: https://machupicchu.org/
---

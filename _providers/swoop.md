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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://swoop.com.ng/blog
- group: auth
  href: https://artifacts.apis.io/swoop/security/swoop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swoop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swoop.com.ng/
created: '2026-07-17'
description: Swoop (formerly Thumo) is an African super-app building toward a single consumer platform for everyday commerce, starting with same-day food delivery and online shopping in Lagos, Nigeria (Yaba, Surulere, Gbagada and surrounding areas) and Eswatini, where it launched in 2025 and became the country's largest ecommerce platform. The app offers real-time order tracking, transparent upfront pricing, in-app support, and payments via card, bank transfer and OPay, with plans to add a payments app and further services on the road to a pan-African super-app. Founded by Thiel Fellow Aubrey Niederhoffer and Edwin Ruiz, Swoop raised a $7.3M seed round in 2026 with participation from Version One Ventures, Long Journey, Variant, Soma Capital and Dune. Swoop is a consumer-facing mobile and web platform; it does not currently publish a public developer API, OpenAPI specification, SDKs, or developer documentation. This profile was surfaced as a Version One Ventures portfolio company and enriched
  as an identity-only lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swoop.png
layout: provider
modified: '2026-10-06'
name: Swoop
nav: Providers
network: true
overview: 'Swoop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Delivery, E-Commerce, Payments, and Africa.


  Swoop''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 6.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.1
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.4
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swoop/swoop-2026-09-02T161422.png
security:
- kind: domain-security
  name: Swoop Domain Security
  slug: swoop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swoop
tags:
- Company
- Food Delivery
- E-Commerce
- Payments
- Africa
- Nigeria
- Super App
- Mobile App
- Consumer
website: https://www.swoop.com.ng/
---

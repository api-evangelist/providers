---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: auth
  href: https://artifacts.apis.io/the-nudge/security/the-nudge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-nudge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nudgetext.com/
- group: operate
  title: ''
  type: Support
  url: https://www.nudgetext.com/contact
created: '2026-07-17'
description: The Nudge is a free consumer lifestyle app that texts its members short videos from locals recommending their favorite real-world things to do — secret hikes, date ideas, restaurants, and activities — a few "Nudges" each week to help people (primarily millennials) have more fun in real life and be more adventurous, romantic, and social. Founded in 2018 by siblings Sarah and John Peterson and based in San Francisco, The Nudge is available on iOS and Android and is backed by Lightspeed Venture Partners among other investors. It is a business-to-consumer product delivered over SMS and mobile apps, with no public API or developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-nudge.png
layout: provider
modified: '2026-07-21'
name: The Nudge
nav: Providers
network: true
overview: 'The Nudge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Lifestyle, Mobile App, and Recommendations.


  The Nudge''s developer surface includes support and 2 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.91
      facet: regulatory
      mean: 20.4
      score: 1.0
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.85
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-nudge/the-nudge-2026-09-02T163404.png
security:
- kind: domain-security
  name: The Nudge Domain Security
  slug: the-nudge-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the-nudge
tags:
- Company
- Consumer
- Lifestyle
- Mobile App
- Recommendations
- Local Discovery
- SMS
- Millennials
website: https://www.nudgetext.com/
---

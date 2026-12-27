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
- group: company
  title: ''
  type: Blog
  url: https://wearescouter.com/blog/
- group: auth
  href: https://artifacts.apis.io/scouter/security/scouter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scouter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wearescouter.com
- group: company
  title: ''
  type: About
  url: https://wearescouter.com/about
- group: operate
  title: ''
  type: Support
  url: https://wearescouter.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://wearescouter.com/signup
- group: start
  title: ''
  type: Login
  url: https://wearescouter.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wearescouter.com/privacy
- group: agent
  href: https://artifacts.apis.io/scouter/llms/scouter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scouter-llms.txt
- group: other
  href: https://artifacts.apis.io/scouter/privacy/scouter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scouter-privacy-policy.yml
created: '2026-07-17'
description: Scouter is a Mexican online marketplace, founded in 2021 in Guadalajara, for discovering and booking unique locations — houses, mansions, studios, terraces, haciendas, rooftops and more — for audiovisual productions, events, photo shoots and workshops across Mexico. It connects brands, agencies and production companies with the owners of over 1,500 spaces, handling quotes and reservations directly via WhatsApp (no public list prices, 8-hour minimum booking). Clients have included Netflix, HBO, Puma, Nike and Grupo Modelo. Backed by 500 Global (500 LatAm "Somos Lucha" Batch 16). The public product is a consumer/host web app at wearescouter.com; it exposes no public developer API. Added to the API Evangelist network as a portfolio lead and enriched.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/e68c34d3-f0f6-4771-a0ab-24b1f3744ef1/id-preview-ecc13c05--cf961fa6-6101-46c6-9a0b-622b064e7ca8.lovable.app-1771288857979.png
layout: provider
modified: '2026-10-06'
name: Scouter
nav: Providers
network: true
overview: 'Scouter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Media Production, Location Rental, and Event.


  Scouter''s developer surface includes engineering blog, support, signup flow, and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.76
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scouter/scouter-2026-09-02T154558.png
security:
- kind: domain-security
  name: Scouter Domain Security
  slug: scouter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scouter
tags:
- Company
- Marketplace
- Media Production
- Location Rental
- Event
- Real Estate
- Mexico
- Field Service Management
- IoT
- Asset Tracking
- Predictive Maintenance
website: https://wearescouter.com
---

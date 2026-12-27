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
- group: auth
  href: https://artifacts.apis.io/kavak/security/kavak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kavak-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kavak.com
- group: other
  title: ''
  type: Mexico
  url: https://www.kavak.com/mx
- group: other
  title: ''
  type: Argentina
  url: https://www.kavak.com/ar
- group: other
  title: ''
  type: Brazil
  url: https://www.kavak.com.br
- group: other
  title: ''
  type: Chile
  url: https://www.kavak.com/cl
- group: other
  title: ''
  type: UAE
  url: https://www.kavak.com/ae
- group: other
  title: ''
  type: Turkey
  url: https://www.kavak.com/tr
- group: other
  title: ''
  type: SellYourCar
  url: https://www.kavak.com/mx/vender
- group: other
  title: ''
  type: Financing
  url: https://www.kavak.com/mx/credito
- group: company
  title: ''
  type: Blog
  url: https://www.kavak.com/mx/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kavak.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/kavak_mx
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/kavak_mx
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@KavakMx
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Kavak.mx
created: '2026-05-24'
description: Kavak is a Mexico-founded digital marketplace for buying, selling, and financing pre-owned cars across Latin America, the Middle East, and Turkey. Founded in 2016 in Mexico City by Carlos Garcia Ottati, Loreanne Garcia Ottati, and Roger Laughlin, Kavak became Mexico's first unicorn in 2020 and reached an $8.7B valuation in 2021 with backing from SoftBank, Sea Ltd, and Founders Fund. The company operates an end-to-end consumer platform that combines an e-commerce site and mobile app, physical hubs, in-house vehicle reconditioning, and a financial-services arm (Kavak Capital, Kuna, and Kavak Credito). Internally, Kavak uses machine learning and proprietary pricing models to value, inspect, and route inventory across markets including Mexico, Argentina, Brazil, Chile, the United Arab Emirates, and Turkey, while sponsoring high-profile partners such as the NFL. Kavak's revenue comes from vehicle sales, financing margins, and after-sales services, and the company does not currently
  publish a public developer API, SDK, OpenAPI specification, or open-source GitHub organization. Customer-facing integrations are limited to the consumer web and mobile apps and partner financing channels.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kavak.png
layout: provider
modified: '2026-05-24'
name: Kavak
nav: Providers
network: true
overview: 'Kavak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Used Cars, Marketplace, E-Commerce, and Mobile Commerce.


  Kavak''s developer surface includes engineering blog, YouTube channel, and 14 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
    - mena
    - middle-east
  previous_composite: 3.3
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
  name: Kavak Domain Security
  slug: kavak-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kavak
tags:
- Automotive
- Used Cars
- Marketplace
- E-Commerce
- Mobile Commerce
- Consumer
- Financing
- Auto Loans
- Fintech
- Latin America
- Mexico
- Middle East
- Unicorn
website: https://www.kavak.com
---

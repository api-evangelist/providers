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
    consent_identity: false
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
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/a-frame/security/a-frame-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a-frame-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aframebrands.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aframebrands.com/policies/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/a-frame-brands
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/aframebrands/
created: '2026-07-17'
description: A-Frame Brands is a Los Angeles-based consumer brand incubator and product-development company founded in 2019 by entrepreneur Ari Bloom and actor Hill Harper. It partners with celebrities and cultural figures to build purpose-driven personal-care, beauty, fragrance, home-care, and pet-care brands, taking each from opportunity identification through product development, design, sourcing, production, and retail go-to-market. Brands in its portfolio include LOVED01 (John Legend), Kinlo (Naomi Osaka), Proudly (Gabrielle Union and Dwyane Wade), and Purrfect Paws, sold through retailers such as Target, Walmart, Amazon, CVS, JCPenney, QVC, and Bath & Body Works. Backed by Initialized Capital. This is a consumer company profile in the API Evangelist network; A-Frame publishes no public API or developer program.
image: https://cdn.prod.website-files.com/67ade13b03f6c4a50e99f097/6830cf770943bfffec2977a4_Opengraph.png
layout: provider
modified: '2026-07-17'
name: A-Frame
nav: Providers
network: true
overview: A-Frame is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Consumer Packaged Goods, Personal Care, and Beauty.
random_paper: 15
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.84
  coverage:
    artifact_dirs: 4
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/a-frame/a-frame-2026-07-25T181307.png
security:
- kind: domain-security
  name: A-Frame Domain Security
  slug: a-frame-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: a-frame
tags:
- Company
- Consumer
- Consumer Packaged Goods
- Personal Care
- Beauty
- Brand Incubator
- Retail
website: https://aframebrands.com/
---

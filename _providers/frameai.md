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
api_count: 1
apis:
- description: FrameAI provides an e-commerce API for custom license plate frames.
  name: FrameAI API
  slug: frameai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/frameai/hosts/frameai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frameai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.frameai.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.frameai.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/frameai/security/frameai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frameai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.frameai.com
created: '2026-12-02'
description: FrameAI sells custom personalized stainless steel license plate frames in the United States. The company offers a wide range of designs, including 2‑hole, 4‑hole, bottom‑cut, 3D lettering, and make‑specific frames for brands such as Buick, Cadillac, Chevrolet, and Tesla. Products are marketed as made in the USA with free worldwide shipping on orders over $25. The site provides contact information and social media links, and emphasizes premium quality, laser engraving, and a variety of automotive accessories.
image: https://www.frameai.com/wp-content/uploads/2019/06/info-icon-1.png
layout: provider
modified: '2026-12-02'
name: FrameAI
nav: Providers
network: true
overview: FrameAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Automotive, Customization, and USA.
random_paper: 5
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frameai/frameai-2026-12-08T210650.png
security:
- kind: domain-security
  name: FrameAI Domain Security
  slug: frameai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: frameai
tags:
- Company
- E-Commerce
- Automotive
- Customization
- USA
website: https://www.frameai.com
---

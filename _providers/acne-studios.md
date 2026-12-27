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
  href: https://artifacts.apis.io/acne-studios/security/acne-studios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acne-studios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acnestudios.com/
created: '2026-07-17'
description: 'Acne Studios is a Stockholm-based fashion house founded in 1996 as part of the creative collective ACNE (Ambition to Create Novel Expressions). The company designs and sells ready-to-wear womenswear and menswear, footwear, leather goods, denim, and accessories through its global network of retail stores and its official e-commerce site at acnestudios.com. Surfaced as a portfolio company of idg-capital and added to the API Evangelist network. Acne Studios publishes no public developer API program or developer portal; this profile captures its public web identity and live domain-security posture. Sector: consumer / fashion retail.'
image: https://cdn.acnestudios.com/static/fallback-image/AcneStudios.png
layout: provider
modified: '2026-07-17'
name: Acne Studios
nav: Providers
network: true
overview: Acne Studios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fashion, Retail, and Apparel.
random_paper: 31
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acne-studios/acne-studios-2026-07-25T181507.png
security:
- kind: domain-security
  name: Acne Studios Domain Security
  slug: acne-studios-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: acne-studios
tags:
- Company
- Consumer
- Fashion
- Retail
- Apparel
- E-Commerce
- Sweden
website: https://acnestudios.com/
---

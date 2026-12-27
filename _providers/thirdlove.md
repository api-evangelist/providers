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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.thirdlove.com/blogs/learn
- group: company
  title: ''
  type: BlogRSS
  url: https://www.thirdlove.com/blogs/learn.atom
- group: auth
  href: https://artifacts.apis.io/thirdlove/security/thirdlove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thirdlove-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thirdlove.com
created: '2026-07-17'
description: ThirdLove is a San Francisco-based direct-to-consumer women's intimate apparel brand best known for its online Fit Finder quiz and half-cup bra sizing, selling bras, underwear, and loungewear direct to consumers through its e-commerce site. It was surfaced in the API Evangelist network as a portfolio company of a16z and Felicis. An enrichment pass on 2026-07-21 found no public developer or API surface — no developer subdomain, no documented API, no /.well-known/ discovery documents, and no security.txt or trust-center program. Only a domain-security probe of thirdlove.com yielded real data (TLS 1.3, HSTS, SPF, DMARC).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thirdlove.png
layout: provider
modified: '2026-10-06'
name: ThirdLove
nav: Providers
network: true
overview: 'ThirdLove is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Apparel, and Direct to Consumer.


  ThirdLove''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.23
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.2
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
screenshot: https://apis.io/screenshots/thirdlove/thirdlove-2026-09-02T163551.png
security:
- kind: domain-security
  name: ThirdLove Domain Security
  slug: thirdlove-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thirdlove
tags:
- Company
- Retail
- E-Commerce
- Apparel
- Direct to Consumer
- Consumer Brand
website: https://thirdlove.com
---

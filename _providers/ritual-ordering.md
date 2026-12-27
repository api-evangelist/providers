---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:No Public API
  - description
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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://ritual.co/blog
- group: auth
  href: https://artifacts.apis.io/ritual-ordering/security/ritual-ordering-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ritual-ordering-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ritual-ordering/security/ritual-ordering-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ritual-ordering-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ritual.co
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/ritual-co
- group: docs
  title: ''
  type: Documentation
  url: https://partnersupport.ritual.co/hc/en-us/categories/360005652153-POS-Integrations
created: '2026-07-04'
description: Ritual is a Toronto-based restaurant order-ahead and "social ordering" platform (ritual.co, founded 2014) that lets consumers pre-order, pay, and skip the line at local restaurants and coffee shops, and lets colleagues pile onto a shared order for group pickup. For restaurants it offers Ritual ONE (online ordering, company/building perk programs, and Ritual for Coffee). Ritual does NOT publish a public or self-serve developer API - there is no developer portal, API reference, SDKs, or authentication documentation. Restaurant order injection into point-of-sale systems is handled through partner/POS integrations (documented on partnersupport.ritual.co) and third-party ordering aggregators such as Deliverect, not through a Ritual-published API. Operating status - Ritual continues to operate the consumer app and online-ordering platform, but the business is distressed and in transition - revenue fell from ~US$11M (2021) to ~US$3.9M (H1 2024) with repeated layoffs, and in January
  2025 Shopify "acqui-hired" the co-founders (CEO Ray Reddy became Shopify's VP of Retail/POS) and much of the R&D team while a separate process to sell the standalone Ritual business was underway. This entry is a documentation stub with no APIs modeled because none are publicly documented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ritual-ordering.png
layout: provider
modified: '2026-10-06'
name: Ritual
nav: Providers
network: true
overview: 'Ritual is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Order Ahead, Online Ordering, Food Ordering, and Social Ordering.


  Ritual''s developer surface includes engineering blog, documentation, and 4 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 19.5
      score: 14.2
      weight: 0.15
    base: 8.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.58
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ritual-ordering/ritual-ordering-2026-09-02T153911.png
security:
- kind: domain-security
  name: Ritual Domain Security
  slug: ritual-ordering-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ritual Vulnerability Disclosure
  slug: ritual-ordering-vulnerability-disclosure
  summary_line: no policy recorded
slug: ritual-ordering
tags:
- Restaurant
- Order Ahead
- Online Ordering
- Food Ordering
- Social Ordering
- Payments
- POS Integration
website: https://ritual.co
---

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
  url: https://www.jnj.com/latest-news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.jnj.com/latest-news.rss
- group: other
  title: Johnson & Johnson
  type: ParentCompany
  url: https://apis.io/providers/johnson-and-johnson/
- group: auth
  href: https://artifacts.apis.io/janssen/security/janssen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/janssen-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/janssen-pharmaceutical-companies-of-johnson-and-johnson
- group: company
  title: J&J Innovative Medicine
  type: Website
  url: https://www.jnj.com/innovative-medicine
- group: other
  title: Janssen Pharmaceuticals Wikipedia
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Janssen_Pharmaceuticals
created: '2026-03-16'
description: Janssen Pharmaceuticals was a Belgian pharmaceutical company founded in 1953 by Paul Janssen and acquired by Johnson & Johnson in 1961. The company specialized in psychiatry, neurology, oncology, immunology, and infectious disease medicines, developing approximately 70 new active pharmaceutical substances over its history. In 2024 the Janssen brand was retired and the pharmaceutical operations were rebranded as Johnson & Johnson Innovative Medicine. As such, Janssen no longer operates as a standalone brand and does not maintain its own public APIs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/janssen.png
layout: provider
modified: '2026-10-06'
name: Janssen Pharmaceuticals
nav: Providers
network: true
overview: 'Janssen Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Defunct Brand, Healthcare, Johnson & Johnson, and Pharmaceuticals.


  Janssen Pharmaceuticals'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.85
  coverage:
    artifact_dirs: 4
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/janssen/janssen-2026-06-20T183657.png
security:
- kind: domain-security
  name: Janssen Pharmaceuticals Domain Security
  slug: janssen-domain-security
  summary_line: TLSv1.3 · DMARC
slug: janssen
tags:
- Defunct Brand
- Healthcare
- Johnson & Johnson
- Pharmaceuticals
website: https://www.jnj.com/innovative-medicine
---

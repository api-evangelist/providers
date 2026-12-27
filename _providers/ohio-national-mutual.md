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
  href: https://artifacts.apis.io/ohio-national-mutual/security/ohio-national-mutual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohio-national-mutual-domain-security.yml
- group: company
  title: ''
  type: Legacy Website
  url: https://www.ohionational.com
- group: company
  title: ''
  type: Website
  url: https://www.welcometoaugustar.com
- group: other
  title: ''
  type: Parent Company
  url: https://constellationinsurance.com
- group: other
  title: ''
  type: Acquisition Announcement
  url: https://www.torys.com/en/work/2021/03/5756baf5-7f12-47b9-837e-80f71953e788
- group: other
  title: ''
  type: Rebrand Announcement
  url: https://constellationinsurance.com/news/ohio-nationals-life-insurance-business-repositioned-and-rebranded-to-augustar-life/
- group: operate
  title: ''
  type: Press Release
  url: https://www.prnewswire.com/news-releases/ohio-nationals-life-insurance-business-repositioned-and-rebranded-to-augustar-life-301878437.html
- group: other
  title: ''
  type: Owner CDPQ
  url: https://www.cdpq.com
- group: other
  title: ''
  type: Owner Ontario Teachers
  url: https://www.otpp.com
created: '2026-05-23'
description: Ohio National Financial Services was a Cincinnati-based mutual life insurance and annuities provider, historically operating through Ohio National Mutual Holdings, Inc. (ONMH). In March 2021 Constellation Insurance Holdings announced a sponsored demutualization of ONMH and Ohio National Financial Services for total consideration of approximately US$1 billion, including member consideration and new capital. The transaction closed on March 31, 2022, after a member vote on March 11, 2022, converting ONMH to a stock company renamed Ohio National Holdings, Inc. On July 17, 2023 Constellation repositioned and rebranded Ohio National's life insurance business as AuguStar Life, with the Ohio National Life Insurance Company and Ohio National Life Assurance Corporation expected to change their names to AuguStar Life Insurance Company and AuguStar Life Assurance Corporation in Q4 2023. Constellation Insurance is owned by long-term institutional investors CDPQ (Caisse de dépôt et placement
  du Québec) and Ontario Teachers' Pension Plan, and Constellation's family of insurance companies collectively held over US$34 billion in assets under management as of December 31, 2022. The product surface remains traditional life insurance, indexed life, and annuities distributed through agents and independent marketing organizations; no public developer APIs or OpenAPI specs are published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ohio-national-mutual.png
layout: provider
modified: '2026-05-23'
name: Ohio National
nav: Providers
network: true
overview: Ohio National is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Acquired, Annuities, Demutualization, Financial Services, and Indexed Life.
random_paper: 39
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 16.6
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.33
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
  previous_composite: 2.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ohio-national-mutual/ohio-national-mutual-2026-06-20T190641.png
security:
- kind: domain-security
  name: Ohio National Domain Security
  slug: ohio-national-mutual-domain-security
  summary_line: TLSv1.2
slug: ohio-national-mutual
tags:
- Acquired
- Annuities
- Demutualization
- Financial Services
- Indexed Life
- Insurance
- Life Insurance
- Rebrand
- Retirement
website: https://www.welcometoaugustar.com
---

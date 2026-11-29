---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://dewu.com/news/
- group: auth
  href: https://artifacts.apis.io/dewu-poizon/security/dewu-poizon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dewu-poizon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dewu-poizon/authentication/dewu-poizon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dewu-poizon-authentication.yml
- group: agent
  href: https://artifacts.apis.io/dewu-poizon/llms/dewu-poizon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dewu-poizon-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.poizon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://open.poizon.com/doc/list/documentationDetail/15
- group: docs
  title: ''
  type: APIReference
  url: https://open.poizon.com/doc/list/apiDetail/166?openKey=1
- group: company
  title: ''
  type: Website
  url: https://dewu.com
- group: company
  title: ''
  type: Website
  url: https://www.poizon.com/
created: '2026-07-17'
description: Dewu (POIZON) is a leading Chinese online marketplace for sneakers, streetwear, luxury goods, and collectibles, distinguished by its integrated product authentication (legit-check) service that verifies items before they ship to buyers. Operated by Shanghai-based Poizon and backed by Hongshan (formerly Sequoia China), it runs both the domestic Dewu (得物) app and the global POIZON marketplace. For developers it operates the POIZON / Dewu Open Platform (open.poizon.com and open.dewu.com), a partner program that lets sellers, ISVs, and ERP integrators connect to the marketplace over an app-key plus request-signature authenticated API covering product data, pricing, catalog search, delivery modes, and vendor information.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dewu-poizon.png
layout: provider
modified: '2026-10-06'
name: Dewu (POIZON)
nav: Providers
network: true
overview: 'Dewu (POIZON) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, E-Commerce, Marketplace, and Retail.


  Dewu (POIZON)''s developer surface includes engineering blog, authentication, documentation, API reference, and 5 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.02
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 14.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dewu-poizon/dewu-poizon-2026-07-25T211934.png
security:
- kind: authentication
  name: Dewu (POIZON) Authentication
  slug: dewu-poizon-authentication
  summary_line: apiKey/signature · 1 scheme
- kind: domain-security
  name: Dewu (POIZON) Domain Security
  slug: dewu-poizon-domain-security
  summary_line: TLSv1.2
slug: dewu-poizon
tags:
- Company
- Technology
- E-Commerce
- Marketplace
- Retail
- Sneakers
- Luxury Goods
- Authentication
- China
website: https://dewu.com
---

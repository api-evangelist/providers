---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/inventa/security/inventa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inventa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inventa.com.br/
- group: company
  title: ''
  type: About
  url: https://inventa.com.br/quem-somos
- group: company
  title: ''
  type: Blog
  url: https://inventa.com.br/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inventa.com.br/politica-de-privacidade
- group: company
  title: ''
  type: Careers
  url: https://inventaunlock.inhire.app/vagas
- group: other
  href: https://artifacts.apis.io/inventa/privacy/inventa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inventa-privacy-policy.yml
created: '2026-07-17'
description: Inventa is a Brazilian B2B commerce platform — a "B2B commerce cloud" — that integrates technology, credit, and logistics on a single platform so brands and distributors can scale wholesale sales in Brazil. Its products include a sales platform that syncs catalogs, orders, inventory, and prices across B2B e-commerce sites and marketplaces via ERP integrations; a field-sales mobile app for sellers; automated credit analysis and approval; shared distribution-center logistics (OMS/WMS/TMS) with fulfillment and 72-hour delivery in the São Paulo region; multichannel customer support; and business-intelligence dashboards. Solution packages span Fulfillment, Response, FullService, and a pay-per-use OnDemand model. The company is headquartered in São Paulo. Inventa configures the API and connector integrations for its customers rather than publishing a public developer portal, so it has no public API artifacts as of this enrichment pass.
image: https://inventa.com.br/logo.svg
layout: provider
modified: '2026-07-19'
name: Inventa
nav: Providers
network: true
overview: 'Inventa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Commerce, Marketplace, and Wholesale.


  Inventa''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.3
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inventa/inventa-2026-07-25T222733.png
security:
- kind: domain-security
  name: Inventa Domain Security
  slug: inventa-domain-security
  summary_line: TLSv1.3 · HSTS
slug: inventa
tags:
- Company
- B2B
- Commerce
- Marketplace
- Wholesale
- Logistics
- Fulfillment
- Credit
- Brazil
- E-Commerce
website: https://inventa.com.br/
---

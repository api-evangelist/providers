---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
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
api_count: 4
apis:
- description: Stere's API-as-a-Service lets an insurer or MGA either bring its own existing underwriting API ("Bring-your-own-API") or have Stere build one, with rate, quote, bind, policy issuance, data enrichment,
  name: Stere Underwriting API
  provenance: modeled
  slug: stere-underwriting-api
- description: Stere Distribution gives brokers, wholesalers, fintechs, and embedded partners "broad access to insurance products through a single API connection," delivered as an API, SDK, webhooks, and pre-built p
  name: Stere Distribution API
  provenance: modeled
  slug: stere-distribution-api
- description: Stere Claims covers First Notice of Loss (FNOL) intake with automated data enrichment today; claims processing against carrier-defined guidelines, automated assessment/decisioning, and resolution work
  name: Stere Claims API
  provenance: modeled
  slug: stere-claims-api
- description: Stere Pay Later is a buy-now-pay-later gateway that lets insurers and distribution partners offer policyholders installment payment plans for insurance premiums, integrated into the existing quote/bin
  name: Stere Pay Later API
  provenance: modeled
  slug: stere-pay-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/stere/security/stere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stere-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stereio
- group: company
  title: ''
  type: Website
  url: https://www.stere.io/
- group: commercial
  href: https://artifacts.apis.io/stere/plans/stere-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stere-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/stere/finops/stere-finops.yml
  title: ''
  type: FinOps
  url: finops/stere-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.stere.io/resources/blog
created: '2026-07-03'
description: Stere is a New York-based insurance infrastructure company (founded 2021) that lets insurers, MGAs, and distribution partners build and launch digital insurance products - rating, quoting, binding, policy issuance, claims, and premium payments - in weeks rather than years. Its core offering is a "Stere API-as-a-Service" underwriting API (insurers can bring their own API or have Stere build one) plus a separate Stere Unified API and Stere Distribution layer that let brokers, wholesalers, fintechs, and embedded partners reach multiple carriers/products through a single connection (API, SDK, and webhooks). Stere Claims handles FNOL and claims workflow (portions of claims assessment and resolution are marketed as in-development/coming soon), and Stere Pay / Stere Pay Later provides a buy-now-pay-later gateway for insurance premiums. There is no self-serve public developer portal, published API reference, OpenAPI/Swagger document, or sandbox signup on stere.io; the marketing site
  references a "Stere Docs," "API Changelog," and "API Status" area under /developer/, but those paths return 404 publicly and integration is provisioned per customer after a sales-led partner/insurer onboarding engagement. The APIs below are honestly modeled from Stere's own product marketing pages, not from a published API reference.
finops:
- has_sources: true
  method: generated
  name: Stere Finops
  primary_unit: ''
  service_category: Insurtech / Insurance Infrastructure
  slug: stere-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stere.png
layout: provider
modified: '2026-07-03'
name: Stere
nav: Providers
network: true
overview: 'Stere is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Insurtech, Embedded Insurance, API-as-a-Service, and MGA.


  Stere''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: Stere Plans Pricing
  plan_count: 1
  slug: stere-plans-pricing
random_paper: 27
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 8.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.78
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stere/stere-2026-09-02T160850.png
security:
- kind: domain-security
  name: Stere Domain Security
  slug: stere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stere
tags:
- Insurance
- Insurtech
- Embedded Insurance
- API-as-a-Service
- MGA
- Underwriting
- Distribution
website: https://www.stere.io/
---

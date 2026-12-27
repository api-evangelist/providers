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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for comparing carrier rates, creating shipments and shipping labels, and tracking parcels across Latin American carriers. Live, authenticated host at api.mienvio.mx/v2.
  name: Mienvío Shipping API
  slug: mienvío-shipping-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://mienvio.mx
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mienvio.mx/api
- group: docs
  title: ''
  type: Documentation
  url: https://mienvio.mx/api
- group: company
  title: ''
  type: Blog
  url: https://mienvio.mx/blog-mienvio
- group: start
  title: ''
  type: SignUp
  url: https://mienvio.mx/signup
- group: start
  title: ''
  type: Login
  url: https://app2.mienvio.mx/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mienvio.mx/terminos-y-condiciones-mienvio
- group: auth
  href: https://artifacts.apis.io/mienv-o/security/mienv-o-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mienv-o-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mienv-o/well-known/mienv-o-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mienv-o-well-known.yml
- group: agent
  href: https://artifacts.apis.io/mienv-o/llms/mienv-o-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mienv-o-llms.txt
created: '2026-07-17'
description: Mienvío is a Mexican logistics control-tower platform that unifies multiple parcel carriers behind a single multi-carrier shipping API and dashboard for e-commerce, retail, marketplace, and fintech shippers across Latin America. It compares carrier rates, automates routing by cost, SLA, and coverage zone, generates shipping labels, and provides real-time tracking, delivery-incident management, and post-purchase customer notifications. Merchants integrate through the REST API (api.mienvio.mx/v2) or prebuilt Shopify and WooCommerce connectors, shipping nationally, internationally, and locally across Mexico, Colombia, Chile, Costa Rica, Peru, Guatemala, and El Salvador.
image: https://cdn.prod.website-files.com/65b146ad7d71aced5d8ce108/66215bcd108d7fa4e58d0d3b_icono-256.jpg
layout: provider
modified: '2026-07-20'
name: Mienvío
nav: Providers
network: true
overview: 'Mienvío is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shipping, Logistics, Multi-Carrier, and E-Commerce.


  Mienvío''s developer surface includes documentation, engineering blog, signup flow, and 7 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 12.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mienv-o/mienv-o-2026-08-07T172857.png
security:
- kind: domain-security
  name: Mienvío Domain Security
  slug: mienv-o-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mienv-o
tags:
- Company
- Shipping
- Logistics
- Multi-Carrier
- E-Commerce
- Fulfillment
- Package Tracking
- Mexico
- Latin America
website: https://mienvio.mx
---

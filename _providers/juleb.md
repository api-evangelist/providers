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
- description: Juleb's REST API for the health/retail/distribution platform, documented at docs.juleb.com. Documented resource surface spans inventory (batch, picking, product, product-template), point of sale (conf
  name: Juleb API
  slug: juleb-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/juleb/security/juleb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juleb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://juleb.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.juleb.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.juleb.com
- group: design
  href: https://artifacts.apis.io/juleb/lifecycle/juleb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/juleb-lifecycle.yml
- group: company
  title: ''
  type: Blog
  url: https://juleb.com/blog
- group: agent
  href: https://artifacts.apis.io/juleb/llms/juleb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/juleb-llms.txt
created: '2026-07-17'
description: Juleb is a Saudi Arabia-based pharma-tech and retail software company providing an integrated cloud platform for the health, retail, and distribution sectors. Its suite spans accounting and financial management, inventory and warehouse management, sales force automation (SFA), point of sale (POS), Rx e-prescription, e-commerce, and DSCSA regulatory compliance. Juleb connects to Saudi compliance systems (ZATCA/Fatoora, RSD, GS1, Wasfaty), e-commerce channels (Salla, Shopify, HungerStation), payment providers (Geidea, Alhamrani), and ERPs (Microsoft Dynamics). Founded by Yousuf Jamjoom and backed by 500 Global, Juleb exposes a REST API (documented at docs.juleb.com) covering inventory, point of sale, prescriptions, and partner/company resources.
image: https://juleb.com/icons/icon-512x512.png
layout: provider
modified: '2026-07-19'
name: Juleb
nav: Providers
network: true
overview: 'Juleb is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Retail, Distribution, and Pharmacy.


  Juleb''s developer surface includes documentation, engineering blog, and 5 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 11.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 10.1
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
screenshot: https://apis.io/screenshots/juleb/juleb-2026-07-25T223303.png
security:
- kind: domain-security
  name: Juleb Domain Security
  slug: juleb-domain-security
  summary_line: TLSv1.3 · DMARC
slug: juleb
tags:
- Company
- Health
- Retail
- Distribution
- Pharmacy
- Point-of-Sale
- Inventory
- E-Prescription
- ERP
- Saudi Arabia
- Compliance
website: https://juleb.com
---

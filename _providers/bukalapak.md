---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bukalapak's public REST API for marketplace resources such as products and the authenticated user profile, secured with OAuth2 (client_credentials and resource-owner password grants) issued by account
  name: Bukalapak REST API
  slug: bukalapak-rest-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://bukalapak.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bukalapak
- group: auth
  href: https://artifacts.apis.io/bukalapak/authentication/bukalapak-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bukalapak-authentication.yml
- group: build
  href: https://artifacts.apis.io/bukalapak/packages/bukalapak-packages.yml
  title: ''
  type: Packages
  url: packages/bukalapak-packages.yml
- group: build
  href: https://artifacts.apis.io/bukalapak/packages/bukalapak-packages.yml
  title: ''
  type: SDKs
  url: packages/bukalapak-packages.yml
- group: auth
  href: https://artifacts.apis.io/bukalapak/security/bukalapak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bukalapak-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bukalapak/llms/bukalapak-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bukalapak-llms.txt
created: '2026-07-17'
description: 'Bukalapak is one of Indonesia''s largest online marketplaces and all-commerce platforms, connecting millions of individual sellers, small warungs (kiosks), and buyers across the archipelago, alongside virtual products, financial services, and online-to-offline retail. Originally added to the API Evangelist network as a portfolio-lead stub (backed by 500 Global), this profile has been enriched from Bukalapak''s real public developer surface: a public REST API at api.bukalapak.com secured with OAuth2 via accounts.bukalapak.com, a first-party JavaScript SDK (bukalapak.js), and a large public GitHub organization. No OpenAPI/Swagger specification is currently published by the provider, so the captured artifacts (authentication, packages, domain security) are sourced from first-party repositories and live domain probes rather than derived from a spec.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bukalapak.png
layout: provider
modified: '2026-07-18'
name: Bukalapak
nav: Providers
network: true
overview: 'Bukalapak is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Marketplace, Retail, and Indonesia.


  Bukalapak''s developer surface includes authentication and 6 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.95
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Bukalapak Authentication
  slug: bukalapak-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Bukalapak Domain Security
  slug: bukalapak-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bukalapak
tags:
- Company
- E-Commerce
- Marketplace
- Retail
- Indonesia
- Southeast Asia
- Payments
- OAuth
- Authentication
website: https://bukalapak.com
---

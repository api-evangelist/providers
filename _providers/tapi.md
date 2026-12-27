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
  band: agent-aware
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Regional bill-payment and payments infrastructure API — biller directory, service/bill payments, phone recharges, subscriptions, scheduled-payment agendas and digital gift cards, with a token-based Lo
  name: Tapi API
  slug: tapi-api
artifact_total: 4
asyncapis:
- description: ''
  name: Tapi Webhooks
  slug: tapi-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://tapi.la/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tapila.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tapila.cloud/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.tapila.cloud/docs/category/api---reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.tapila.cloud/docs/integration/Etapas%20de%20integracion
- group: company
  title: ''
  type: Blog
  url: https://developers.tapila.cloud/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tapi.la/politica-de-privacidad/
- group: auth
  title: ''
  type: Security
  url: https://tapi.la/politica-de-seguridad-de-la-informacion/
- group: auth
  href: https://artifacts.apis.io/tapi/authentication/tapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/tapi/conventions/tapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/tapi/asyncapi/tapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tapi-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tapi/mcp/tapi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tapi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tapi/llms/tapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tapi-llms.txt
- group: auth
  href: https://artifacts.apis.io/tapi/security/tapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tapi-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/81621645/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Tapi_Latam
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@tapi_latam
- group: other
  href: https://artifacts.apis.io/tapi/privacy/tapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tapi-privacy-policy.yml
created: '2026-07-17'
description: Tapi (tapi.la) is the leading payment network in Latin America, founded in 2022. It provides embeddable financial infrastructure — bill and service payments, cash-in/cash-out, phone and airtime recharges, digital gift cards and PINs, and scheduled/recurring payments — that fintechs, banks and neobanks integrate through a single regional API. Tapi operates across Argentina, Chile, Colombia, Mexico and Peru, exposing a directory of thousands of billers plus Services, Recharges, Subscriptions and Agenda products, with asynchronous operation-status polling and webhook notifications, behind a token-based Login service. tapi_pay extends the network into payment acceptance.
image: https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Isologotipo%20tapi%20negro-1F26IShaiaKI9XHv5vPfH3EVzXgKYQ.png
layout: provider
modified: '2026-07-21'
name: Tapi
nav: Providers
network: true
overview: 'Tapi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Bill Payments, Fintech, and Latin America.


  The Tapi catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Tapi''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, YouTube channel, and 12 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 19.5
      score: 15.6
      weight: 0.15
    base: 25.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 24.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tapi/tapi-2026-09-02T162529.png
security:
- kind: authentication
  name: Tapi Authentication
  slug: tapi-authentication
  summary_line: token · 1 scheme
- kind: domain-security
  name: Tapi Domain Security
  slug: tapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tapi
tags:
- Company
- Payments
- Bill Payments
- Fintech
- Latin America
- Recharges
- Gift Cards
- Financial Infrastructure
- Payment Network
website: https://tapi.la/
---

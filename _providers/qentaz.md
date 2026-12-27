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
    error_semantics: documented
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
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.qentaz.com
  baseurl_source: declared
  description: REST API for generating collections (cobros), disbursing funds (dispersiones), managing teams and administered accounts, reconciliation and webhooks. Two-step bearer-token authentication; JSON over HT
  name: Trazo API
  slug: trazo-api
artifact_total: 5
asyncapis:
- description: Outbound webhook events Trazo delivers to a merchant-configured endpoint for collections (cobros / payment), disbursements (dispersiones / payout) and team (equipo) state changes. Trazo signs each del
  name: Trazo (Qentaz) Webhooks
  slug: qentaz-webhooks-asyncapi
common:
- group: company
  title: ''
  type: Website
  url: https://www.trazo.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.qentaz.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qentaz.com/documentation/introduccion
- group: docs
  title: ''
  type: APIReference
  url: https://docs.qentaz.com/documentation/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.qentaz.com/documentation/autenticacion/token
- group: agent
  href: https://artifacts.apis.io/qentaz/llms/qentaz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qentaz-llms.txt
- group: auth
  href: https://artifacts.apis.io/qentaz/authentication/qentaz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qentaz-authentication.yml
- group: design
  href: https://artifacts.apis.io/qentaz/conventions/qentaz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qentaz-conventions.yml
- group: design
  href: https://artifacts.apis.io/qentaz/errors/qentaz-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/qentaz-error-codes.yml
- group: design
  href: https://artifacts.apis.io/qentaz/lifecycle/qentaz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qentaz-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qentaz.com
- group: design
  href: https://artifacts.apis.io/qentaz/asyncapi/qentaz-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/qentaz-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/qentaz/asyncapi/qentaz-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/qentaz-webhooks-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/qentaz/security/qentaz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qentaz-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qentaz/security/qentaz-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qentaz-trust-center.yml
- group: design
  href: https://artifacts.apis.io/qentaz/conformance/qentaz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qentaz-conformance.yml
- group: design
  href: https://artifacts.apis.io/qentaz/data-model/qentaz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qentaz-data-model.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qentaz
- group: operate
  title: ''
  type: Support
  url: mailto:hola@trazo.co
- group: company
  title: ''
  type: Blog
  url: https://www.trazo.co/blog
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.trazo.co
- group: start
  title: ''
  type: Login
  url: https://dashboard.trazo.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trazo.co/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trazo.co/privacidad
created: '2026-07-17'
description: Qentaz (now operating under the brand Trazo) is a Colombian fintech providing collections, payments, disbursements, fraud control and reconciliation infrastructure for modern operations. Its REST API lets businesses generate charges (cobros), send payment links over WhatsApp, email or a hosted link, disburse funds to third parties (dispersiones), manage collector teams and administered (child) accounts, and reconcile cash and digital payments in real time. Authentication is a two-step bearer model (a static auth key exchanged for a short-lived access token), and webhooks push payment, payout and team events with a signed header. The API is versioned under /v1 and returns a custom JSON error envelope with Q-prefixed codes.
image: https://qentaz.com/logo-trazo.svg
layout: provider
modified: '2026-07-20'
name: Qentaz
nav: Providers
network: true
overview: 'Qentaz is listed with 1 API on the [APIs.io](https://apis.io/) network: Trazo API. Tagged areas include Company, Payments, Collection, Disbursements, and Reconciliation.


  The Qentaz catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Qentaz''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, signup flow, and 17 more developer resources.'
random_paper: 19
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    base: 40.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.55
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 4.5
    contract_quality: 44.8
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 40.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qentaz/qentaz-2026-08-17T081414.png
security:
- kind: authentication
  name: Qentaz Authentication
  slug: qentaz-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Qentaz Domain Security
  slug: qentaz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Qentaz Trust Center
  slug: qentaz-trust-center
  summary_line: trust center published
slug: qentaz
tags:
- Company
- Payments
- Collection
- Disbursements
- Reconciliation
- Fintech
- Colombia
- Webhook
- Fraud Prevention
- WhatsApp Payments
website: https://www.trazo.co
---

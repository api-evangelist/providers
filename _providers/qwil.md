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
- description: Qwil's private, authenticated production REST API (Django REST Framework). Requires a bearer token; no public OpenAPI specification is published.
  name: Qwil API
  slug: qwil-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://qwil.co
- group: start
  title: ''
  type: Login
  url: https://app.qwil.com/
- group: auth
  href: https://artifacts.apis.io/qwil/authentication/qwil-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qwil-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qwil/security/qwil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qwil-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/qwil/llms/qwil-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qwil-llms.txt
created: '2026-07-17'
description: Qwil (qwil.co) is a financial-technology company and a 500 Global portfolio company. It operates a consumer-facing web and mobile application ("Qwil WebApp" at app.qwil.com) backed by a private, authenticated REST API at api.qwil.co. The platform connects to users' bank accounts through Plaid and uses Firebase Authentication (Google Identity Platform) for identity, with bearer tokens presented to a Django REST Framework API. Qwil does not publish a public API specification, developer portal, or SDK documentation; the API is private and partner-gated. Note that qwil.co is distinct from Qwil Messenger (qwil.io), an unrelated secure client-collaboration platform. This profile was enriched by live probing of Qwil's public network surface; most standard developer artifacts are unavailable because Qwil exposes no public developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qwil.png
layout: provider
modified: '2026-07-20'
name: Qwil
nav: Providers
network: true
overview: 'Qwil is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Payments, and Banking.


  Qwil''s developer surface includes authentication and 4 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 20.4
      score: 6.8
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.72
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Qwil Authentication
  slug: qwil-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Qwil Domain Security
  slug: qwil-domain-security
  summary_line: DMARC
slug: qwil
tags:
- Company
- Fintech
- Financial Services
- Payments
- Banking
- Plaid
website: https://qwil.co
---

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
  - sandbox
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Versioned REST API (v1 and v2) for event ticketing — events, tickets, checkout/payments, users, and access control — authenticated with an individually issued API key passed as the `apikey` query para
  name: Ingresse API
  slug: ingresse-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://ingresse.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ingresse.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ingresse.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.ingresse.com/reference
- group: operate
  title: ''
  type: Support
  url: https://developer.ingresse.com/discuss
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ingresse
- group: agent
  href: https://artifacts.apis.io/ingresse/llms/ingresse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ingresse-llms.txt
- group: build
  href: https://artifacts.apis.io/ingresse/packages/ingresse-packages.yml
  title: ''
  type: Packages
  url: packages/ingresse-packages.yml
- group: build
  href: https://artifacts.apis.io/ingresse/packages/ingresse-packages.yml
  title: ''
  type: SDKs
  url: packages/ingresse-packages.yml
- group: auth
  href: https://artifacts.apis.io/ingresse/authentication/ingresse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ingresse-authentication.yml
- group: design
  href: https://artifacts.apis.io/ingresse/conventions/ingresse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ingresse-conventions.yml
- group: design
  href: https://artifacts.apis.io/ingresse/errors/ingresse-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ingresse-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ingresse/lifecycle/ingresse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ingresse-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/ingresse/sandbox/ingresse-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ingresse-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/ingresse/security/ingresse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ingresse-domain-security.yml
created: '2026-07-17'
description: Ingresse is a Brazilian ticketing-as-a-service (TaaS) platform that powers event ticket sales, access control, and the attendee experience for organizers and partners. Its public developer platform lets integrators build tools and services on top of Ingresse — creating events, selling and validating tickets, managing users, and handling payments — through a versioned REST API (v1 and v2) authenticated with an individually issued API key. Ingresse publishes first-party SDKs for JavaScript/Node, Android, iOS, and PHP, plus message-queue libraries, and hosts its reference documentation on a ReadMe developer portal. Ingresse is backed by 500 Global.
image: https://ingresse.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Ingresse
nav: Providers
network: true
overview: 'Ingresse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Event, Ticketing as a Service, and Payments.


  Ingresse''s developer surface includes documentation, API reference, support, authentication, sandbox, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    base: 16.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.92
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ingresse/ingresse-2026-07-25T222431.png
security:
- kind: authentication
  name: Ingresse Authentication
  slug: ingresse-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ingresse Domain Security
  slug: ingresse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ingresse
tags:
- Company
- Ticketing
- Event
- Ticketing as a Service
- Payments
- Entertainment
- Event Management
- Brazil
- SDK
website: https://ingresse.com
---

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
- description: OAuth 2.0 REST API that replaces the legacy SimpleNexus API. The initial release covers Organization and User Management (companies, branches, users) and a modern webhook flow with delivery retries, e
  name: nCino Mortgage API (formerly SimpleNexus API)
  slug: ncino-mortgage-api-formerly-simplenexus-api
artifact_total: 4
asyncapis:
- description: ''
  name: Simplenexus Webhooks
  slug: simplenexus-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/simplenexus/security/simplenexus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplenexus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ncino.com/mortgage/us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ncinomortgage.com/mortgage
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ncinomortgage.com/mortgage/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.ncinomortgage.com/mortgage/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ncinomortgage.com/mortgage/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://mortgagehelp.ncino.com
- group: build
  title: ''
  type: Postman
  url: https://developer.ncinomortgage.com/mortgage/docs/postman-collection
- group: auth
  href: https://artifacts.apis.io/simplenexus/authentication/simplenexus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplenexus-authentication.yml
- group: design
  href: https://artifacts.apis.io/simplenexus/asyncapi/simplenexus-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/simplenexus-webhooks.yml
- group: design
  href: https://artifacts.apis.io/simplenexus/lifecycle/simplenexus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simplenexus-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/simplenexus/lifecycle/simplenexus-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/simplenexus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simplenexus/conformance/simplenexus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplenexus-conformance.yml
- group: design
  href: https://artifacts.apis.io/simplenexus/conventions/simplenexus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simplenexus-conventions.yml
- group: agent
  href: https://artifacts.apis.io/simplenexus/well-known/simplenexus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplenexus-well-known.yml
- group: agent
  href: https://artifacts.apis.io/simplenexus/llms/simplenexus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplenexus-llms.txt
created: '2026-07-17'
description: SimpleNexus was a mobile-first digital homeownership and mortgage platform, backed by Insight Partners, that connected loan officers, borrowers, real estate agents, and settlement teams across the loan lifecycle. It was acquired by nCino and its product is now delivered as the nCino Mortgage Suite. The developer API has been rehosted at developer.ncinomortgage.com as the nCino Mortgage API, which is explicitly built to replace the legacy SimpleNexus API (v0-SNAPI). The current API is an OAuth 2.0 REST API (base URL https://api.ncinomortgage.com) whose initial release covers Organization and User Management — company administration, branch management, user provisioning — plus a modern webhook flow with delivery retries, event filtering, and increased security.
image: https://images.simplenexus.com/company/logo/111230/04953f06-848b-4695-9610-f1deeb015708.png
layout: provider
modified: '2026-07-21'
name: SimpleNexus
nav: Providers
network: true
overview: 'SimpleNexus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Lending, Fintech, and Financial Services.


  The SimpleNexus catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  SimpleNexus'' developer surface includes documentation, API reference, getting-started guide, support, authentication, and 11 more developer resources.'
random_paper: 13
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 30.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 30.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simplenexus/simplenexus-2026-09-02T155542.png
security:
- kind: authentication
  name: SimpleNexus Authentication
  slug: simplenexus-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: SimpleNexus Domain Security
  slug: simplenexus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simplenexus
tags:
- Company
- Mortgage
- Lending
- Fintech
- Financial Services
- Homeownership
- Real Estate
- Webhook
website: https://www.ncino.com/mortgage/us
---

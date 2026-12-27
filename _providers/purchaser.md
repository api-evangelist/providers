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
    idempotency: documented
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API (OpenAPI 3.1) covering the sourcing lifecycle — RFQs, vendors, conversations, quotes, files, and webhooks. API-key authentication with team and environment scoping; the full reference and int
  name: Purchaser API
  slug: purchaser-api
artifact_total: 5
asyncapis:
- description: ''
  name: Purchaser Webhooks
  slug: purchaser-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://purchaser.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.purchaser.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.purchaser.ai
- group: docs
  title: ''
  type: APIReference
  url: https://purchaser.ai/api-and-integrations
- group: company
  title: ''
  type: Blog
  url: https://purchaser.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://purchaser.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.purchaser.ai/login
- group: start
  title: ''
  type: Login
  url: https://app.purchaser.ai/login
- group: design
  href: https://artifacts.apis.io/purchaser/conventions/purchaser-conventions.yml
  title: ''
  type: Conventions
  url: conventions/purchaser-conventions.yml
- group: design
  href: https://artifacts.apis.io/purchaser/conventions/purchaser-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/purchaser-conventions.yml
- group: auth
  href: https://artifacts.apis.io/purchaser/authentication/purchaser-authentication.yml
  title: ''
  type: Authentication
  url: authentication/purchaser-authentication.yml
- group: design
  href: https://artifacts.apis.io/purchaser/lifecycle/purchaser-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/purchaser-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/purchaser/asyncapi/purchaser-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/purchaser-webhooks.yml
- group: design
  href: https://artifacts.apis.io/purchaser/conformance/purchaser-conformance.yml
  title: ''
  type: Conformance
  url: conformance/purchaser-conformance.yml
- group: auth
  href: https://artifacts.apis.io/purchaser/security/purchaser-trust-center.yml
  title: ''
  type: Compliance
  url: security/purchaser-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/purchaser/security/purchaser-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/purchaser-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/purchaser/security/purchaser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/purchaser-domain-security.yml
- group: design
  href: https://artifacts.apis.io/purchaser/data-model/purchaser-data-model.yml
  title: ''
  type: DataModel
  url: data-model/purchaser-data-model.yml
- group: agent
  href: https://artifacts.apis.io/purchaser/mcp/purchaser-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/purchaser-mcp.yml
created: '2026-07-17'
description: Purchaser is an AI-powered RFQ (Request for Quotation) intelligence platform for capital-intensive industries such as EPC, LNG, transmission & distribution, and specialty-equipment manufacturing. It ingests unstructured vendor quotes from PDFs, emails, and spreadsheets and normalizes them into structured, defensible sourcing data so procurement teams can level bids apples-to-apples, surface deviations and gaps, and produce audit-ready award traceability. Purchaser exposes a REST API (OpenAPI 3.1) covering the full sourcing lifecycle — RFQs, vendors, conversations, quotes, files, and webhooks — with API-key auth, idempotency keys, versioned /api/v1/ endpoints, sliding-window rate limiting, and connectors for SAP S/4HANA, Oracle ERP Cloud, Microsoft Dynamics 365, Infor, and more. Based in Lexington, KY and backed by Homebrew.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/purchaser.png
layout: provider
modified: '2026-07-20'
name: Purchaser
nav: Providers
network: true
overview: 'Purchaser is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Procurement, Sourcing, and RFQ.


  The Purchaser catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Purchaser''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, and 13 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 26.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.2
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
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 26.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/purchaser/purchaser-2026-09-02T152339.png
security:
- kind: authentication
  name: Purchaser Authentication
  slug: purchaser-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Purchaser Domain Security
  slug: purchaser-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Purchaser Trust Center
  slug: purchaser-trust-center
  summary_line: SOC 2 Type II
slug: purchaser
tags:
- Company
- Artificial Intelligence
- Procurement
- Sourcing
- RFQ
- Supply Chain
- Construction
- Enterprise
website: https://purchaser.ai
---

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
- description: Token-authenticated REST API for Anvyl's supply chain / production platform. Resources are served under https://api.anvyl.com/api/v1 (e.g. purchase orders); unauthenticated requests return 401. Docume
  name: Anvyl API
  slug: anvyl-api
artifact_total: 5
common:
- group: other
  title: Sage
  type: ParentCompany
  url: https://apis.io/providers/sage/
- group: docs
  title: ''
  type: Documentation
  url: https://anvyl.stoplight.io/docs/anvyl-api
- group: docs
  title: ''
  type: APIReference
  url: https://anvyl.stoplight.io/docs/anvyl-api
- group: auth
  href: https://artifacts.apis.io/anvyl/authentication/anvyl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anvyl-authentication.yml
- group: agent
  href: https://artifacts.apis.io/anvyl/well-known/anvyl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anvyl-well-known.yml
- group: auth
  href: https://artifacts.apis.io/anvyl/well-known/anvyl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anvyl-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.sage.com/en-gb/trust-security/
- group: auth
  href: https://artifacts.apis.io/anvyl/security/anvyl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anvyl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anvyl/security/anvyl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anvyl-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anvyl/security/anvyl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anvyl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anvyl.com/
created: '2026-07-17'
description: 'Anvyl is a supply chain and production management platform (a "Production Hub") for consumer-brand and e-commerce companies, connecting brands with their suppliers to manage the purchase-order and manufacturing lifecycle in one place: issuing and tracking purchase orders, coordinating production milestones and tasks, managing suppliers and SKUs/products, and monitoring inbound shipments and logistics. Anvyl was acquired by Sage and now operates under the Sage umbrella. It exposes a token-authenticated REST API (api.anvyl.com/api/v1) documented via Stoplight, with resources such as purchase orders. This profile was surfaced as a portfolio company of Redpoint Ventures and enriched by the API Evangelist pipeline from Anvyl''s live public developer surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anvyl.png
layout: provider
modified: '2026-07-17'
name: Anvyl
nav: Providers
network: true
overview: 'Anvyl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Supply Chain, Procurement, and Purchase Orders.


  Anvyl''s developer surface includes documentation, API reference, authentication, and 8 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 14.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.97
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anvyl/anvyl-2026-07-25T200445.png
security:
- kind: authentication
  name: Anvyl Authentication
  slug: anvyl-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Anvyl Domain Security
  slug: anvyl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Anvyl Vulnerability Disclosure
  slug: anvyl-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Anvyl Trust Center
  slug: anvyl-trust-center
  summary_line: trust center published
slug: anvyl
tags:
- Company
- Logistics
- Supply Chain
- Procurement
- Purchase Orders
- Manufacturing
- Production Management
website: https://www.anvyl.com/
---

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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Token- and signature-authenticated REST API for enterprises to integrate Fenbeitong organization structure, orders (flights, car, train, hotel, dining, takeout, procurement), approvals, budgets and bi
  name: Fenbeitong Open Platform
  slug: fenbeitong-open-platform
artifact_total: 6
asyncapis:
- description: ''
  name: Fenbeitong Webhooks
  slug: fenbeitong-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.fenbeitong.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.fenbeitong.com
- group: start
  title: ''
  type: DeveloperPortal
  url: http://docs.open.fenbeitong.com/open-api/1.fenbeitong-introduction.html
- group: docs
  title: ''
  type: Documentation
  url: http://docs.open.fenbeitong.com/open-api/1.fenbeitong-introduction.html
- group: docs
  title: ''
  type: APIReference
  url: http://docs.open.fenbeitong.com/open-api/2apijie-ru.html
- group: start
  title: ''
  type: GettingStarted
  url: http://docs.open.fenbeitong.com/open-api/1.fenbeitong-introduction/11join-introduction.html
- group: operate
  title: ''
  type: Support
  url: https://www.fenbeitong.com/service.php
- group: start
  title: ''
  type: SignUp
  url: https://www.fenbeitong.com/apply.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://static.fenbeitong.com/agreement.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fenbeitong.com/level-agreement-6c73c91144ec5aa632b25bedb4e657c4.html
- group: auth
  href: https://artifacts.apis.io/fenbeitong/authentication/fenbeitong-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fenbeitong-authentication.yml
- group: design
  href: https://artifacts.apis.io/fenbeitong/conventions/fenbeitong-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fenbeitong-conventions.yml
- group: design
  href: https://artifacts.apis.io/fenbeitong/asyncapi/fenbeitong-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fenbeitong-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fenbeitong/errors/fenbeitong-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fenbeitong-error-codes.yml
- group: start
  href: https://artifacts.apis.io/fenbeitong/sandbox/fenbeitong-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fenbeitong-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fenbeitong/lifecycle/fenbeitong-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fenbeitong-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fenbeitong/security/fenbeitong-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fenbeitong-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fenbeitong/security/fenbeitong-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fenbeitong-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fenbeitong/security/fenbeitong-trust-center.yml
  title: ''
  type: Compliance
  url: security/fenbeitong-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/fenbeitong/llms/fenbeitong-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fenbeitong-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fenbeitong/terms/fenbeitong-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fenbeitong-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fenbeitong/privacy/fenbeitong-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fenbeitong-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fenbeitong/compliance/fenbeitong-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fenbeitong-compliance.yml
- group: other
  href: https://artifacts.apis.io/fenbeitong/eligibility/fenbeitong-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fenbeitong-eligibility.yml
created: '2026-07-17'
description: Fenbeitong (分贝通) is a Beijing-based enterprise expenditure and spend management platform that unifies corporate travel (flights, rail, hotel, ride-hailing), dining, takeout, procurement, budgeting, reimbursement and payment into a single SaaS-plus-payment system for over 4,000 companies. Its Open Platform (开放平台) exposes a token- and signature-authenticated REST API that lets partnered enterprises integrate organization structure, orders, approvals, budgets and billing, and receive real-time order events via webhooks. Founded in 2016 and backed by Ribbit Capital and DST Global, the company operates production and sandbox API environments.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fenbeitong.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fenbeitong.com over HTTP.
  name: Fenbeitong MCP Server
  slug: fenbeitong
modified: '2026-10-06'
name: Fenbeitong
nav: Providers
network: true
overview: 'Fenbeitong is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Spend Management, Expense Management, and Corporate Travel.


  The Fenbeitong catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Fenbeitong''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, authentication, sandbox, and 17 more developer resources.'
random_paper: 17
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    base: 41.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.97
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 41.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fenbeitong/fenbeitong-2026-07-25T214442.png
security:
- kind: authentication
  name: Fenbeitong Authentication
  slug: fenbeitong-authentication
  summary_line: token/signature · 2 schemes
- kind: domain-security
  name: Fenbeitong Domain Security
  slug: fenbeitong-domain-security
  summary_line: TLSv1.3
- kind: trust-center
  name: Fenbeitong Trust Center
  slug: fenbeitong-trust-center
  summary_line: CSA STAR Level 2
slug: fenbeitong
tags:
- Company
- Fintech
- Spend Management
- Expense Management
- Corporate Travel
- Payments
- Procurement
- China
website: https://www.fenbeitong.com
---

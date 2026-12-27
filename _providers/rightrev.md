---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
- description: RightRev's REST (and GraphQL) API for revenue recognition — transaction ingestion (orders, invoices, events, bulk uploads), policy-set and company configuration, Revenue Desk 360 contract search and d
  name: RightRev REST API
  slug: rightrev-rest-api
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.rightrev.com/feed/
- group: company
  title: ''
  type: Website
  url: https://rightrev.com
- group: docs
  title: ''
  type: Documentation
  url: https://apis.rightrev.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apis.rightrev.com/rightrev-rest-api.md
- group: start
  title: ''
  type: GettingStarted
  url: https://apis.rightrev.com/getting-started.md
- group: operate
  title: ''
  type: Support
  url: https://www.rightrev.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rightrev.com/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/rightrev/authentication/rightrev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rightrev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rightrev/scopes/rightrev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rightrev-scopes.yml
- group: design
  href: https://artifacts.apis.io/rightrev/conventions/rightrev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rightrev-conventions.yml
- group: design
  href: https://artifacts.apis.io/rightrev/errors/rightrev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rightrev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rightrev/lifecycle/rightrev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rightrev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rightrev/conformance/rightrev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rightrev-conformance.yml
- group: design
  href: https://artifacts.apis.io/rightrev/data-model/rightrev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rightrev-data-model.yml
- group: agent
  href: https://artifacts.apis.io/rightrev/mcp/rightrev-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rightrev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rightrev/llms/rightrev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rightrev-llms.txt
- group: auth
  href: https://artifacts.apis.io/rightrev/security/rightrev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rightrev-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rightrev/terms/rightrev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rightrev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rightrev/eligibility/rightrev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rightrev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rightrev/data-license/rightrev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rightrev-data-license.yml
created: '2026-07-17'
description: RightRev is an AI-powered revenue recognition platform that automates ASC 606 and IFRS 15 compliant accounting for subscription, usage-based, and hybrid revenue models. Its API-first architecture ingests orders, invoices, and usage events, applies configurable Standalone Selling Price (SSP) and revenue policies, and produces revenue contracts, revenue and cost schedules, journal entries, and period-close outputs. RightRev exposes REST and GraphQL APIs secured with OAuth 2.0 / OpenID Connect, alongside a Salesforce-native application and ERP integrations for finance teams.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rightrev.png
layout: provider
modified: '2026-10-06'
name: Rightrev
nav: Providers
network: true
overview: 'Rightrev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Revenue Recognition, Accounting, Finance, and Billing.


  Rightrev''s developer surface includes documentation, API reference, getting-started guide, support, authentication, and 15 more developer resources.'
random_paper: 35
scopes:
- name: Rightrev Scopes
  scope_count: 2
  slug: rightrev-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 21.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.45
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 23.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rightrev/rightrev-2026-09-02T153819.png
security:
- kind: authentication
  name: Rightrev Authentication
  slug: rightrev-authentication
  summary_line: oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Rightrev Domain Security
  slug: rightrev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rightrev
tags:
- Company
- Revenue Recognition
- Accounting
- Finance
- Billing
- ASC 606
- IFRS 15
- Revenue
- SaaS Metrics
website: https://rightrev.com
---

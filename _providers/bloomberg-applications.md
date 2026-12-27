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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides programmatic access to Bloomberg's financial market data including real-time and historical pricing, reference data, and analytics.
  name: Bloomberg Data API
  slug: bloomberg-data-api
- description: 'Desktop API for accessing Bloomberg Terminal functionality programmatically through Excel, custom applications, and third-party systems. No public baseURL is recorded because none exists: the BLPAPI D'
  name: Bloomberg Terminal Connect API
  slug: bloomberg-terminal-connect-api
artifact_total: 10
asyncapis:
- description: ''
  name: Bloomberg Applications Blpapi Events
  slug: bloomberg-applications-blpapi-events
common:
- group: other
  href: https://artifacts.apis.io/bloomberg-applications/hosts/bloomberg-applications-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-applications-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-applications/vendors/bloomberg-applications-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-applications-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-applications/finops/bloomberg-applications-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-applications-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-applications/security/bloomberg-applications-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-applications-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-applications/security/bloomberg-applications-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bloomberg-applications-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-applications/security/bloomberg-applications-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-applications-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-applications/well-known/bloomberg-applications-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-applications-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-applications/well-known/bloomberg-applications-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-applications-well-known.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.bloomberg.com/
- group: docs
  title: ''
  type: Documentation
  url: https://professional.bloomberg.com/support/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://bloomberg.github.io/blpapi-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://professional.bloomberg.com/support/api-library/
- group: operate
  title: ''
  type: Support
  url: https://professional.bloomberg.com/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bloomberg
- group: start
  title: ''
  type: SignUp
  url: https://service.blpprofessional.com/portal/product/ureg?referrer=bdev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/notices/privacy/
- group: operate
  title: ''
  type: Releases
  url: https://bloomberg.github.io/blpapi-docs/all_versions.html
- group: build
  href: https://artifacts.apis.io/bloomberg-applications/packages/bloomberg-applications-packages.yml
  title: ''
  type: Packages
  url: packages/bloomberg-applications-packages.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-applications/packages/bloomberg-applications-packages.yml
  title: ''
  type: SDKs
  url: packages/bloomberg-applications-packages.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-applications/cli/bloomberg-applications-cli.yml
  title: ''
  type: CLI
  url: cli/bloomberg-applications-cli.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-applications/authentication/bloomberg-applications-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bloomberg-applications-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-applications/scopes/bloomberg-applications-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bloomberg-applications-scopes.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-applications/errors/bloomberg-applications-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bloomberg-applications-error-codes.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-applications/conventions/bloomberg-applications-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bloomberg-applications-conventions.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-applications/conformance/bloomberg-applications-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bloomberg-applications-conformance.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-applications/lifecycle/bloomberg-applications-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bloomberg-applications-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-applications/changelog/bloomberg-applications-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bloomberg-applications-changelog.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-applications/rate-limits/bloomberg-applications-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-applications-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-applications/plans/bloomberg-applications-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-applications-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-applications/terms/bloomberg-applications-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-applications-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-applications/eligibility/bloomberg-applications-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-applications-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-applications/ai-preferences/bloomberg-applications-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-applications-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-applications/data-license/bloomberg-applications-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-applications-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: Bloomberg's developer portal at developer.bloomberg.com renders only a Log In link to anonymous visitors, so the Data License Hypermedia API reference and any machine-readable contract sit behind a customer login, and api.bloomberg.com/mcp answers 401.
  evidence:
  - status: 200
    url: https://developer.bloomberg.com/
  - status: 401
    url: https://api.bloomberg.com/mcp
  reason: customer-only-docs
  state: gated
created: '2024-01-01'
description: Bloomberg's financial data and application API surface, covering the BLPAPI family (Desktop API, Server API and B-PIPE) reached through first-party C++, Java, C#/.NET and Python SDKs, and the Data License Hypermedia API served over HTTP at api.bloomberg.com/eap. The surface delivers real-time and historical pricing, reference data, intraday bars and ticks, and streaming market data subscriptions. BLPAPI is an asynchronous binary event protocol rather than a REST API, so it carries no HTTP status codes, rate-limit headers or idempotency keys; errors and quota exhaustion arrive as typed messages on the event queue. Bloomberg publishes no OpenAPI description, no public pricing and no self-service signup — data access is entitlement-gated and provisioned under contract — but the SDKs, their full version archive and the BLPAPI developer guides are downloadable without an account.
finops:
- has_sources: true
  method: derived
  name: Bloomberg Applications Finops
  primary_unit: ''
  service_category: ''
  slug: bloomberg-applications-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-applications.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Applications
nav: Providers
network: true
overview: 'Bloomberg Applications is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Enterprise API, Financial Analytics, Financial Services, Market Data, and Real-Time Data.


  The Bloomberg Applications catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Bloomberg Applications'' developer surface includes developer portal, documentation, API reference, getting-started guide, support, signup flow, CLI, and 29 more developer resources.'
plans:
- name: Bloomberg Applications Plans Pricing
  plan_count: 0
  slug: bloomberg-applications-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 6
  name: Bloomberg Applications Rate Limits
  slug: bloomberg-applications-rate-limits
scopes:
- name: Bloomberg Applications Scopes
  scope_count: 3
  slug: bloomberg-applications-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 20.6
      score: 44.4
      weight: 0.15
    base: 48.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.05
  coverage:
    artifact_dirs: 32
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 52.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 44.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-applications/bloomberg-applications-2026-06-20T173410.png
security:
- kind: authentication
  name: Bloomberg Applications Authentication
  slug: bloomberg-applications-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Bloomberg Applications Domain Security
  slug: bloomberg-applications-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Applications Vulnerability Disclosure
  slug: bloomberg-applications-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-applications
tags:
- Enterprise API
- Financial Analytics
- Financial Services
- Market Data
- Real-Time Data
website: https://bloomberg.com
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful backend API for the Sigfox 0G network — manage devices, device types, contracts, groups, users and base stations; retrieve device messages; predict coverage; and configure callbacks that deliv
  name: Sigfox Cloud API
  slug: sigfox-cloud-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/sigfox/security/sigfox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigfox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sigfox.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://build.sigfox.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.sigfox.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://support.sigfox.com/apidocs
- group: start
  title: ''
  type: GettingStarted
  url: https://support.sigfox.com/docs/api-first-connection
- group: operate
  title: ''
  type: Support
  url: https://support.sigfox.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sigfox
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sigfox.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://support.sigfox.com/docs/api-versioning
- group: start
  title: ''
  type: SignUp
  url: https://buy.sigfox.com/buy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sigfox.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sigfox.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/sigfox/authentication/sigfox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sigfox-authentication.yml
- group: operate
  href: https://artifacts.apis.io/sigfox/rate-limits/sigfox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sigfox-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sigfox/errors/sigfox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sigfox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sigfox/conventions/sigfox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sigfox-conventions.yml
- group: design
  href: https://artifacts.apis.io/sigfox/lifecycle/sigfox-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sigfox-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sigfox/conformance/sigfox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sigfox-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sigfox/llms/sigfox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sigfox-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sigfox/terms/sigfox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sigfox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sigfox/privacy/sigfox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sigfox-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/sigfox/deprecation/sigfox-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/sigfox-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/sigfox/eligibility/sigfox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sigfox-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sigfox/data-license/sigfox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sigfox-data-license.yml
created: '2026-07-17'
description: Sigfox is the 0G low-power wide-area network (LPWAN) for massive IoT, now operated as a technology by UnaBiz. The Sigfox Cloud exposes a RESTful backend API (base https://api.sigfox.com/v2) for managing devices, device types, contracts, groups, users, base stations, coverage predictions, and for retrieving device messages and configuring callbacks that push uplink data to customer systems. The network reaches 70+ countries and millions of connected devices. The API uses HTTP Basic authentication with API-access credentials scoped by role-based profiles, URI-path versioning (/v2), documented rate limits, and a published OpenAPI specification.
image: https://github.com/sigfox.png
layout: provider
modified: '2026-07-21'
name: Sigfox
nav: Providers
network: true
overview: 'Sigfox is listed with 1 API on the [APIs.io](https://apis.io/) network: Cloud API. Tagged areas include Company, Industrial, Energy & Iot, IoT, LPWAN, and Connectivity.


  Sigfox''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, authentication, and 19 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 12
  name: Sigfox Rate Limits
  slug: sigfox-rate-limits
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    base: 39.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 38.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sigfox/sigfox-2026-09-02T155418.png
security:
- kind: authentication
  name: Sigfox Authentication
  slug: sigfox-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sigfox Domain Security
  slug: sigfox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sigfox
tags:
- Company
- Industrial, Energy & Iot
- IoT
- LPWAN
- Connectivity
- Device Management
- Networking
- Telecommunications
website: https://sigfox.com/
---

---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for API key management, usage credits/metering, rate limiting, and traffic analytics. POST/JSON endpoints authenticated with a project root key via Bearer token; single unauthenticated GET /h
  name: ReqKey REST API
  slug: reqkey-rest-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/reqkey/mcp/reqkey-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/reqkey-mcp.yml
- group: auth
  href: https://artifacts.apis.io/reqkey/security/reqkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reqkey-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reqkey/security/reqkey-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reqkey-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reqkey/authentication/reqkey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reqkey-authentication.yml
- group: design
  href: https://artifacts.apis.io/reqkey/errors/reqkey-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reqkey-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reqkey/conventions/reqkey-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reqkey-conventions.yml
- group: design
  href: https://artifacts.apis.io/reqkey/conformance/reqkey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reqkey-conformance.yml
- group: design
  href: https://artifacts.apis.io/reqkey/lifecycle/reqkey-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reqkey-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reqkey/data-model/reqkey-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reqkey-data-model.yml
- group: operate
  href: https://artifacts.apis.io/reqkey/rate-limits/reqkey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reqkey-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reqkey/plans/reqkey-plans.yml
  title: ''
  type: Plans
  url: plans/reqkey-plans.yml
- group: build
  href: https://artifacts.apis.io/reqkey/packages/reqkey-packages.yml
  title: ''
  type: Packages
  url: packages/reqkey-packages.yml
- group: build
  href: https://artifacts.apis.io/reqkey/packages/reqkey-packages.yml
  title: ''
  type: SDKs
  url: packages/reqkey-packages.yml
- group: agent
  href: https://artifacts.apis.io/reqkey/llms/reqkey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reqkey-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://www.reqkey.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.reqkey.com/docs/api/keys
- group: start
  title: ''
  type: GettingStarted
  url: https://www.reqkey.com/docs/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://www.reqkey.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.reqkey.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Req-Key
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reqkey.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.reqkey.com/sign-in?mode=signup
- group: start
  title: ''
  type: Login
  url: https://www.reqkey.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reqkey.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reqkey.com/legal/privacy
- group: company
  title: ''
  type: Website
  url: https://www.reqkey.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reqkey
- group: commercial
  href: https://artifacts.apis.io/reqkey/terms/reqkey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reqkey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reqkey/privacy/reqkey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reqkey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reqkey/eligibility/reqkey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reqkey-eligibility.yml
created: '2026-07-26'
description: 'ReqKey is out-of-band API key authentication, usage credits, rate limiting and request analytics as a service for teams that sell or expose an API. It never sits in front of customer traffic: your own middleware makes one call to POST /key/validate per request, which checks the key, deducts a credit from that customer''s pool and records the decision, typically in under 5ms over a reused connection. The defining design choice is that credits and rate limits live on the CONSUMER rather than the key, so issuing a customer fifty keys never multiplies their plan into fifty quotas and disabling a consumer stops all of its keys at once. Validation is Redis-backed and runs in multiple AWS regions with a global sync layer reconciling credit balances. A second endpoint, POST /ingest, correlates full request/response logs to a validation by requestId and feeds an Analytics API over two datasets. Seven first-party SDKs wrap both calls as framework middleware.'
finops:
- has_sources: true
  method: derived
  name: ReqKey Finops
  primary_unit: requests
  service_category: ''
  slug: reqkey-finops
  template: false
image: https://www.reqkey.com/og-image.png
layout: provider
modified: '2026-08-09'
name: ReqKey
nav: Providers
network: true
overview: 'ReqKey is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include APIKeys, Authentication, Authorization, Rate Limiting, and Usage Metering.


  ReqKey''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: ReqKey Plans
  plan_count: 9
  slug: reqkey-plans
- name: ReqKey Price Estimates
  plan_count: 0
  slug: reqkey-price-estimates
random_paper: 17
rate_limits:
- limit_count: 6
  name: ReqKey Rate Limits
  slug: reqkey-rate-limits
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 39.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.25
  coverage:
    artifact_dirs: 25
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 42.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reqkey/reqkey-2026-09-02T153516.png
security:
- kind: authentication
  name: ReqKey Authentication
  slug: reqkey-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ReqKey Domain Security
  slug: reqkey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ReqKey Vulnerability Disclosure
  slug: reqkey-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: reqkey
tags:
- APIKeys
- Authentication
- Authorization
- Rate Limiting
- Usage Metering
- API Analytics
- API Management
- Developer Tools
- Middleware
- Observability
website: https://www.reqkey.com
---

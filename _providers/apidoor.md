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
- description: Project-specific HTTPS gateway that Apidoor runs in front of a seller's existing upstream API. Customers call https://{slug}.apdr.io (or a verified custom domain) with an Apidoor-issued key in the X-A
  name: Apidoor Gateway
  slug: apidoor-gateway
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/apidoor/integrations/apidoor-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apidoor-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/apidoor/rate-limits/apidoor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apidoor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apidoor/plans/apidoor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apidoor-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apidoor/conventions/apidoor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apidoor-conventions.yml
- group: auth
  href: https://artifacts.apis.io/apidoor/authentication/apidoor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apidoor-authentication.yml
- group: design
  href: https://artifacts.apis.io/apidoor/lifecycle/apidoor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apidoor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apidoor/errors/apidoor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apidoor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apidoor/conformance/apidoor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apidoor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apidoor/llms/apidoor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apidoor-llms.txt
- group: other
  href: https://artifacts.apis.io/apidoor/hosts/apidoor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apidoor-hosts.yml
- group: other
  href: https://artifacts.apis.io/apidoor/vendors/apidoor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apidoor-vendors.yml
- group: auth
  href: https://artifacts.apis.io/apidoor/security/apidoor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apidoor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apidoor.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apidoor.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apidoor.io/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.apidoor.io/docs/plans-and-billing
- group: operate
  title: ''
  type: Support
  url: https://docs.apidoor.io/docs/troubleshooting
- group: operate
  title: ''
  type: StatusPage
  url: https://apidoor.instatus.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.apidoor.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.apidoor.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apidoor.io/terms
- group: commercial
  href: https://artifacts.apis.io/apidoor/terms/apidoor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apidoor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apidoor/eligibility/apidoor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apidoor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apidoor/ai-preferences/apidoor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apidoor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apidoor/data-license/apidoor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apidoor-data-license.yml
created: '2026-10-28'
description: Apidoor is an API gateway and monetization platform for developers who sell APIs, operated by DevWorx Consulting LLC (United States). Sellers connect an existing public HTTPS API as an upstream protected by a verification secret, get a project-specific gateway URL (yourproject.apdr.io), issue customer API keys with per-key monthly quotas and per-minute limits, and review usage analytics, failures and latency with CSV export. Starter and Pro plans add monthly API subscriptions and a customer portal with 0% Apidoor sales commission, plus browser origin controls, signed limit webhooks, route rules and verified custom gateway domains.
image: https://apidoor.io/og-image.png?v=1
layout: provider
modified: '2026-10-28'
name: Apidoor
nav: Providers
network: true
overview: 'Apidoor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Gateway, API Monetization, APIKeys, and Rate Limiting.


  Apidoor''s developer surface includes authentication, documentation, getting-started guide, pricing, support, signup flow, and 19 more developer resources.'
plans:
- name: Apidoor Plans Pricing
  plan_count: 3
  slug: apidoor-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 6
  name: Apidoor Rate Limits
  slug: apidoor-rate-limits
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 25.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.55
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apidoor/apidoor-2026-12-08T192415.png
security:
- kind: authentication
  name: Apidoor Authentication
  slug: apidoor-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Apidoor Domain Security
  slug: apidoor-domain-security
  summary_line: TLSv1.3
slug: apidoor
tags:
- Company
- API Gateway
- API Monetization
- APIKeys
- Rate Limiting
- Usage Analytics
- API Subscriptions
- Billing
website: https://apidoor.io/
---

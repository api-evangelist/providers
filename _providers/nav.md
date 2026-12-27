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
  - sandbox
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for Nav partner integrations. Partners authenticate with a Bearer token API key issued during onboarding and use it to create Nav accounts for their users, fetch account state, change an acco
  name: Nav Partner API
  slug: nav-partner-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/nav/security/nav-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nav-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nav.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.nav.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.nav.com/docs/guides/intro
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.nav.com/docs/rest-api/partner-api
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.nav.com/docs/widgets/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.nav.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.nav.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nav.com/nav-prime/
- group: start
  title: ''
  type: SignUp
  url: https://app.nav.com/registration/
- group: start
  title: ''
  type: Login
  url: https://app.nav.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nav.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nav.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nav.com/
- group: operate
  href: https://artifacts.apis.io/nav/lifecycle/nav-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nav-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nav/lifecycle/nav-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nav-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/nav/packages/nav-packages.yml
  title: ''
  type: Packages
  url: packages/nav-packages.yml
- group: build
  href: https://artifacts.apis.io/nav/packages/nav-packages.yml
  title: ''
  type: SDKs
  url: packages/nav-packages.yml
- group: design
  href: https://artifacts.apis.io/nav/components/nav-components.yml
  title: ''
  type: Components
  url: components/nav-components.yml
- group: design
  href: https://artifacts.apis.io/nav/conformance/nav-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nav-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/nav/plans/nav-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nav-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nav/rate-limits/nav-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nav-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/nav/sandbox/nav-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nav-sandbox.yml
- group: design
  href: https://artifacts.apis.io/nav/conventions/nav-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nav-conventions.yml
- group: design
  href: https://artifacts.apis.io/nav/conventions/nav-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nav-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nav/authentication/nav-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nav-authentication.yml
- group: design
  href: https://artifacts.apis.io/nav/errors/nav-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nav-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nav/errors/nav-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nav-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nav/data-model/nav-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nav-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nav/mcp/nav-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nav-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nav/llms/nav-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nav-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nav/terms/nav-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nav-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nav/privacy/nav-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nav-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nav/eligibility/nav-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nav-eligibility.yml
created: '2026-08-26'
description: 'Nav Technologies, Inc. is a US financial-technology company (not a bank) that gives small business owners one place to see their business and personal credit, cash-flow health and funding eligibility, then matches them to a marketplace of financing and business credit card offers. Consumer-facing products are Nav Prime (business credit building with tradelines, five bureau scores from D&B, Experian, Equifax and TransUnion, bookkeeping and a FICO SBSS score), the Nav Credit Builder Card and a mobile app. The developer surface is the Nav Partner API — a REST API at api.nav.com used by embedded-finance platforms to create Nav accounts, change plans, end a partner relationship, resolve bureau credit visibility and mint single-use SSO tokens — together with the @navinc/widget-sdk embeddable widget SDK, which renders Nav business-credit UI inside a partner''s own application as the <nav-credit-widget> custom element. Access is partner-gated: API keys are issued during onboarding
  and there is no self-serve developer signup.'
finops:
- has_sources: true
  method: derived
  name: Nav Finops
  primary_unit: subscription
  service_category: ''
  slug: nav-finops
  template: false
image: https://api-docs.nav.com/img/nav-logo-on-light.svg
layout: provider
modified: '2026-08-26'
name: Nav
nav: Providers
network: true
overview: 'Nav is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business Credit, Small Business, Financial Services, Embedded Finance, and Lending.


  Nav''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Nav Plans Pricing
  plan_count: 4
  slug: nav-plans-pricing
- name: Nav Price Estimates
  plan_count: 0
  slug: nav-price-estimates
random_paper: 5
rate_limits:
- limit_count: 0
  name: Nav Rate Limits
  slug: nav-rate-limits
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 41.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.15
  coverage:
    artifact_dirs: 26
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 42.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nav/nav-2026-09-02T150726.png
security:
- kind: authentication
  name: Nav Authentication
  slug: nav-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Nav Domain Security
  slug: nav-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: nav
tags:
- Business Credit
- Small Business
- Financial Services
- Embedded Finance
- Lending
- Credit Score
- Credit Reporting
- Financing Marketplace
- Fintech
- Partner API
website: https://www.nav.com/
---

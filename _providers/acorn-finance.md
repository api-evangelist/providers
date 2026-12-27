---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Acorn Finance partner REST API. Basic-authenticated JSON endpoints on api.acornfinance.com let point-of-sale and contractor-software partners create companies and company users, retrieve loan appl
  name: Acorn Finance Partner API
  slug: acorn-finance-partner-api
artifact_total: 6
asyncapis:
- description: ''
  name: Acorn Finance Postback Webhooks
  slug: acorn-finance-postback-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.acornfinance.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.acornfinance.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.acornfinance.com/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.acornfinance.com/api-applications
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.acornfinance.com/api-sign-up
- group: start
  title: ''
  type: SignUp
  url: https://sign-up.acornfinance.com/
- group: start
  title: ''
  type: Login
  url: https://my.acornfinance.com/
- group: operate
  title: ''
  type: Support
  url: https://www.acornfinance.com/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.acornfinance.com/faq/
- group: company
  title: ''
  type: Blog
  url: https://www.acornfinance.com/blogpost_category/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.acornfinance.com/contractors/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acornfinance.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acornfinance.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/headwaysales
- group: auth
  href: https://artifacts.apis.io/acorn-finance/security/acorn-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acorn-finance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/acorn-finance/authentication/acorn-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acorn-finance-authentication.yml
- group: design
  href: https://artifacts.apis.io/acorn-finance/conventions/acorn-finance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/acorn-finance-conventions.yml
- group: design
  href: https://artifacts.apis.io/acorn-finance/errors/acorn-finance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acorn-finance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acorn-finance/lifecycle/acorn-finance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acorn-finance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/acorn-finance/conformance/acorn-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acorn-finance-conformance.yml
- group: auth
  href: https://artifacts.apis.io/acorn-finance/conformance/acorn-finance-conformance.yml
  title: ''
  type: Compliance
  url: conformance/acorn-finance-conformance.yml
- group: design
  href: https://artifacts.apis.io/acorn-finance/asyncapi/acorn-finance-postback-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/acorn-finance-postback-webhooks.yml
- group: start
  href: https://artifacts.apis.io/acorn-finance/sandbox/acorn-finance-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/acorn-finance-sandbox.yml
- group: design
  href: https://artifacts.apis.io/acorn-finance/components/acorn-finance-components.yml
  title: ''
  type: Components
  url: components/acorn-finance-components.yml
- group: design
  href: https://artifacts.apis.io/acorn-finance/data-model/acorn-finance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acorn-finance-data-model.yml
- group: build
  href: https://artifacts.apis.io/acorn-finance/packages/acorn-finance-packages.yml
  title: ''
  type: Packages
  url: packages/acorn-finance-packages.yml
- group: commercial
  href: https://artifacts.apis.io/acorn-finance/plans/acorn-finance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acorn-finance-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acorn-finance/rate-limits/acorn-finance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acorn-finance-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/acorn-finance/llms/acorn-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acorn-finance-llms.txt
- group: agent
  href: https://artifacts.apis.io/acorn-finance/mcp/acorn-finance-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/acorn-finance-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/acorn-finance/terms/acorn-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acorn-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acorn-finance/privacy/acorn-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acorn-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acorn-finance/eligibility/acorn-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acorn-finance-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/acorn-finance/data-license/acorn-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acorn-finance-data-license.yml
created: '2026-09-06'
description: Acorn Finance, operated by Headway Sales Inc. (NMLS ID# 1817022) of Sacramento, California, runs an embedded lending marketplace for home improvement and business financing. Consumers pre-qualify for personal loans of $1,000 to $100,000 through a soft credit pull and compare offers from a network of lending partners, while contractors, dealers and point-of-sale software vendors embed those offers into estimates, invoices, quotes, carts and PDFs. Acorn Finance publishes a public partner developer program at docs.acornfinance.com covering a Basic-authenticated REST API on api.acornfinance.com (company and user provisioning, loan application retrieval, API key rotation and lowest-payment-amount quoting), a partner postback webhook, and a family of embeddable JavaScript widgets served from widgets-cdn.acornfinance.com.
image: https://www.acornfinance.com/wp-content/uploads/2022/02/acorn-finance-logo-compressed.svg
layout: provider
modified: '2026-09-06'
name: Acorn Finance
nav: Providers
network: true
overview: 'Acorn Finance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Lending, Loans, and Home Improvement.


  The Acorn Finance catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Acorn Finance''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: Acorn Finance Plans Pricing
  plan_count: 1
  slug: acorn-finance-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Acorn Finance Rate Limits
  slug: acorn-finance-rate-limits
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 35.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.6
  coverage:
    artifact_dirs: 25
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 36.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acorn-finance/acorn-finance-2026-10-11T092659.png
security:
- kind: authentication
  name: Acorn Finance Authentication
  slug: acorn-finance-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Acorn Finance Domain Security
  slug: acorn-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: acorn-finance
tags:
- Company
- Financial Services
- Lending
- Loans
- Home Improvement
- Embedded Finance
- Point-of-Sale
- Consumer Finance
- Fintech
- Webhook
website: https://www.acornfinance.com/
---

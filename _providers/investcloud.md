---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: InvestCloud's developer platform, branded "Wealthsqope Digital Developer". Its own public landing page advertises getting-started guides, "full API docs for web services and embedded widgets", video t
  name: Wealthsqope Digital Developer Platform
  slug: wealthsqope-digital-developer-platform
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.investcloud.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.investcloud.com/
- group: start
  title: ''
  type: Login
  url: https://developer.investcloud.com/login/
- group: company
  title: ''
  type: Blog
  url: https://www.investcloud.com/resources/insights/
- group: operate
  title: ''
  type: Support
  url: https://www.investcloud.com/about-us/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.investcloud.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.investcloud.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/investcloud
- group: auth
  href: https://artifacts.apis.io/investcloud/security/investcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/investcloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/investcloud/authentication/investcloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/investcloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/investcloud/conformance/investcloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/investcloud-conformance.yml
- group: design
  href: https://artifacts.apis.io/investcloud/lifecycle/investcloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/investcloud-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/investcloud/llms/investcloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/investcloud-llms.txt
- group: build
  href: https://artifacts.apis.io/investcloud/packages/investcloud-packages.yml
  title: ''
  type: Packages
  url: packages/investcloud-packages.yml
- group: commercial
  href: https://artifacts.apis.io/investcloud/plans/investcloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/investcloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/investcloud/rate-limits/investcloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/investcloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/investcloud/terms/investcloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/investcloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/investcloud/privacy/investcloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/investcloud-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/investcloud/data-license/investcloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/investcloud-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: InvestCloud markets a full developer platform at developer.investcloud.com ("Wealthsqope Digital Developer" — API docs for web services and embedded widgets, code recipes, client libraries, application API keys) but the entire portal is a noindex WordPress site behind a username/password login, and every unauthenticated path on it returns the same 33,933-byte landing page, including a nonsense control path.
  evidence:
  - status: 200
    url: https://developer.investcloud.com/
  - status: 200
    url: https://developer.investcloud.com/login/
  - status: 200
    url: https://developer.investcloud.com/openapi.json
  - status: 404
    url: https://www.investcloud.com/openapi.json
  - status: 0
    url: https://api.investcloud.com/
  reason: partner-login
  state: gated
created: '2026-08-23'
description: InvestCloud is a wealth-management technology company that provides an AI-driven digital wealth platform connecting advisors, financial institutions, asset managers, TAMPs, RIAs and investors across the full investment lifecycle. Its product surface spans front-office advisor and client solutions, a wealth data platform ("Digital Warehouse") that aggregates custodial, market and portfolio data, managed account solutions including the Advisor Programs List (APL) and Private Markets Account, post-trade processing and settlement, revenue management, and the NaviPlan and RetireUp financial planning products acquired with Advicent. InvestCloud markets a developer platform — branded "Wealthsqope Digital Developer" — offering web-service APIs, embeddable widgets, code recipes, client libraries and application API keys, but that platform and its reference documentation sit entirely behind a portal login, and no machine-readable API contract is published publicly.
image: https://www.investcloud.com/wp-content/uploads/2025/12/cropped-ic_favicon-270x270.png
layout: provider
modified: '2026-08-23'
name: InvestCloud
nav: Providers
network: true
overview: 'InvestCloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Financial Services, Investment Management, and WealthTech.


  InvestCloud''s developer surface includes engineering blog, support, authentication, and 16 more developer resources.'
plans:
- name: InvestCloud Plans Pricing
  plan_count: 0
  slug: investcloud-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: InvestCloud Rate Limits
  slug: investcloud-rate-limits
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 17.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.85
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 18.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/investcloud/investcloud-2026-09-02T145917.png
security:
- kind: authentication
  name: InvestCloud Authentication
  slug: investcloud-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: InvestCloud Domain Security
  slug: investcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: investcloud
tags:
- Company
- Wealth Management
- Financial Services
- Investment Management
- WealthTech
- Portfolio Management
- Financial Planning
- Managed Accounts
- Advisor Technology
- Data Aggregation
website: https://www.investcloud.com/
---

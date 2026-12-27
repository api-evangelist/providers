---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    auth_clarity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/docyt/security/docyt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docyt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.docyt.com/
- group: company
  title: ''
  type: Blog
  url: https://www.docyt.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.docyt.com/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.docyt.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.docyt.com/sign_in
- group: operate
  title: ''
  type: Support
  url: https://www.docyt.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.docyt.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.docyt.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/docyt
- group: operate
  title: ''
  type: StatusPage
  url: https://docyt.statuspage.io/
- group: build
  title: ''
  type: Integrations
  url: https://www.docyt.com/integrations/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/docyt/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@docytinc
- group: agent
  href: https://artifacts.apis.io/docyt/llms/docyt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docyt-llms.txt
- group: design
  href: https://artifacts.apis.io/docyt/lifecycle/docyt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/docyt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/docyt/conformance/docyt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docyt-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.docyt.com/security/
- group: build
  href: https://artifacts.apis.io/docyt/packages/docyt-packages.yml
  title: ''
  type: Packages
  url: packages/docyt-packages.yml
- group: commercial
  href: https://artifacts.apis.io/docyt/plans/docyt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docyt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/docyt/rate-limits/docyt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docyt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/docyt/terms/docyt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docyt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docyt/privacy/docyt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/docyt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/docyt/compliance/docyt-compliance.yml
  title: ''
  type: Attestations
  url: compliance/docyt-compliance.yml
- group: other
  href: https://artifacts.apis.io/docyt/eligibility/docyt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docyt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/docyt/ai-preferences/docyt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/docyt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/docyt/data-license/docyt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/docyt-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Docyt sells end-user accounting software only — /developers, /developer, /api, /api-docs and /docs all 404 on www.docyt.com, its GitHub org publishes zero public repositories, and the /api/v1 surface visible in the app.docyt.com JavaScript bundle is a private backend for Docyt's own web and mobile clients that returns the SPA HTML shell, not JSON, to any unauthenticated caller.
  evidence:
  - status: 404
    url: https://www.docyt.com/developers
  - status: 404
    url: https://www.docyt.com/api-docs
  - status: 200
    url: https://app.docyt.com/openapi.json
  - status: 200
    url: https://app.docyt.com/api/v1/business_users
  - status: 200
    url: https://api.github.com/orgs/docyt/repos
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: 'Docyt is a Silicon Valley accounting-automation company that sells AI-driven bookkeeping software to small and mid-sized businesses, accounting firms, and multi-property hospitality and franchise operators. The platform digitizes source documents, categorizes and matches transactions, runs continuous bank and merchant reconciliation, handles bill pay and expense management, and closes the books against a real-time general ledger that syncs with QuickBooks, NetSuite, Sage, Xero and Zoho. Products include the HpAI (High Precision Accounting Intelligence) engine, Accountant Copilot for firms, ClosingFlow for month-end close, and ProfitBooks for self-serve small-business bookkeeping. Docyt publishes no public developer program: there is no developer portal, no API reference, and no machine-readable specification. Its application backend at app.docyt.com exposes a private /api/v1 surface consumed only by its own web and mobile clients, and the customer knowledge base redirects to
  a tenant sign-in.'
image: https://www.docyt.com/wp-content/uploads/2023/07/social-image-financial-insights.jpeg
layout: provider
modified: '2026-08-12'
name: Docyt
nav: Providers
network: true
overview: 'Docyt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Bookkeeping, Financial Operations, and Accounts Payable.


  Docyt''s developer surface includes engineering blog, pricing, support, YouTube channel, and 23 more developer resources.'
plans:
- name: Docyt Plans Pricing
  plan_count: 2
  slug: docyt-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Docyt Rate Limits
  slug: docyt-rate-limits
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 27.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.71
  coverage:
    artifact_dirs: 19
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 27.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/docyt/docyt-2026-09-02T145305.png
security:
- kind: domain-security
  name: Docyt Domain Security
  slug: docyt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: docyt
tags:
- Company
- Accounting
- Bookkeeping
- Financial Operations
- Accounts Payable
- Expense Management
- Reconciliation
- Hospitality
- Artificial Intelligence
- Software-as-a-Service
website: https://www.docyt.com/
---

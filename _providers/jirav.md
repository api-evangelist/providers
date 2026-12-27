---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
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
- group: operate
  href: https://artifacts.apis.io/jirav/rate-limits/jirav-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jirav-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.jirav.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/jirav/security/jirav-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jirav-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jirav.com/
- group: company
  title: ''
  type: Blog
  url: https://www.jirav.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jirav.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.jirav.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jirav.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jirav.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://help.jirav.com/support-portal
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://help.jirav.com/release-notes
- group: operate
  href: https://artifacts.apis.io/jirav/changelog/jirav-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jirav-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/jirav/plans/jirav-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jirav-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jirav/lifecycle/jirav-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jirav-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/jirav/llms/jirav-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jirav-llms.txt
- group: other
  href: https://artifacts.apis.io/jirav/privacy/jirav-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jirav-privacy-policy.yml
coverage:
  checked: '2026-08-23'
  detail: Jirav ships FP&A software as an end-user web app only — every host was probed and the company publishes no developer portal, no API reference and no contract of any kind; the only REST surface, a /v1/* Spring Boot API, is the private backend of its own AngularJS app at https://app.jirav.com/-/ and it is documented nowhere.
  evidence:
  - status: 404
    url: https://www.jirav.com/openapi.json
  - status: 404
    url: https://app.jirav.com/v3/api-docs
  - status: 404
    url: https://app.jirav.com/graphql
  - status: 0
    url: https://api.jirav.com/
  - status: 200
    url: https://help.jirav.com/integrations
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: Jirav is a financial planning and analysis (FP&A) platform for growth companies and for accounting and CFO advisory firms, combining reporting, dashboards, budgeting, forecasting, scenario modeling and workforce planning in a single hosted web application. It imports actuals from accounting systems (QuickBooks Online, QuickBooks Desktop, Xero, Oracle NetSuite, Sage Intacct) and from payroll and HR systems (Gusto, Paychex Flex, ADP RUN, BambooHR, Paylocity, TriNet, Justworks, UKG Ready), plus Excel and Google Sheets uploads, then drives three-way pro forma financials, budget-versus-actual analysis, KPI libraries and board-ready report packages from that data. Jirav sells direct to finance teams and wholesale through an accounting partner program. The integrations are one-way inbound connectors that Jirav operates against other vendors' APIs; as of this profile Jirav publishes no developer program, no public REST or GraphQL API, no SDK, and no webhook surface of its own.
image: https://www.jirav.com/hubfs/header-logo.png
layout: provider
modified: '2026-10-06'
name: Jirav
nav: Providers
network: true
overview: 'Jirav is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Planning, FP&A, Budgeting, and Forecasting.


  Jirav''s developer surface includes engineering blog, pricing, support, release notes, changelog, and 11 more developer resources.'
plans:
- name: Jirav Plans Pricing
  plan_count: 5
  slug: jirav-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Jirav Rate Limits
  slug: jirav-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 22.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.52
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 21.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jirav/jirav-2026-09-02T145943.png
security:
- kind: domain-security
  name: Jirav Domain Security
  slug: jirav-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jirav
tags:
- Company
- Financial Planning
- FP&A
- Budgeting
- Forecasting
- Accounting
- Reporting
- Dashboards
- Business Intelligence
- Software-as-a-Service
website: https://www.jirav.com/
---

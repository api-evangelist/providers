---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.forecastr.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.forecastr.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.forecastr.co/blog
- group: operate
  title: ''
  type: Support
  url: https://faq.forecastr.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forecastr.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forecastr.co/privacy
- group: start
  title: ''
  type: SignUp
  url: https://cta-redirect.hubspot.com/cta/redirect/6073939/d465558f-7fd5-4745-9ba3-dcac75141b87
- group: operate
  title: ''
  type: StatusPage
  url: https://status.forecastr.co/
- group: design
  href: https://artifacts.apis.io/forecastr/lifecycle/forecastr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/forecastr-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/forecastr/security/forecastr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forecastr-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/forecastr/terms/forecastr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forecastr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forecastr/eligibility/forecastr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forecastr-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/forecastr/data-license/forecastr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/forecastr-data-license.yml
created: '2026-07-17'
description: Forecastr is a startup financial planning and forecasting platform, founded in 2018 in Louisville, Kentucky, that helps founders and finance teams build investor-ready financial models, track cash flow and runway, plan headcount, budget expenses, and run what-if scenario analysis. It pairs cloud-based forecasting software (a spreadsheet-style formula builder, pre-built templates, drag-and-drop dashboards, and shareable live models) with fractional CFO services, and keeps actuals current through accounting integrations with QuickBooks Online and Xero. Forecastr is an API consumer of those accounting platforms rather than a public API provider; it publishes no developer API, OpenAPI specification, or SDKs at this time.
image: https://www.forecastr.co/hubfs/financial-forecasting-software.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.forecastr.co over HTTP.
  name: Forecastr MCP Server
  slug: forecastr
modified: '2026-07-19'
name: Forecastr
nav: Providers
network: true
overview: 'Forecastr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Forecasting, Financial Modeling, Fintech, and Startups.


  Forecastr''s developer surface includes pricing, engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 11.9
  previous_composite: 16.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forecastr/forecastr-2026-07-25T214931.png
security:
- kind: domain-security
  name: Forecastr Domain Security
  slug: forecastr-domain-security
  summary_line: TLSv1.3 · DMARC
slug: forecastr
tags:
- Company
- Financial Forecasting
- Financial Modeling
- Fintech
- Startups
- Fundraising
- CFO Services
- Budgeting
- Cash Flow
- Software-as-a-Service
website: https://www.forecastr.co/
---

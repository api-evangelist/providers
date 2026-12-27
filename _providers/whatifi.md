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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/whatifi/security/whatifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatifi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.whatifi.io
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.whatifi.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.whatifi.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.whatifi.io
- group: company
  title: ''
  type: Blog
  url: https://www.whatifi.io/blogs/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iubenda.com/terms-and-conditions/83071811
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/83071811
- group: commercial
  href: https://artifacts.apis.io/whatifi/terms/whatifi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/whatifi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/whatifi/privacy/whatifi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/whatifi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/whatifi/eligibility/whatifi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/whatifi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/whatifi/data-license/whatifi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/whatifi-data-license.yml
created: '2026-07-17'
description: Whatifi is a visual financial modeling and scenario planning platform for small and medium businesses, letting founders, fractional CFOs, VFX and gaming studios, and startups model, forecast, and share runway, staffing, capacity, and profit scenarios without spreadsheets or formulas. The product uses an event-based canvas of 30+ pre-built business logic "Events" to build and compare "what if" forecasts in real time, and connects to accounting and banking data through integrations with Excel, Google Sheets, Xero, QuickBooks, Plaid, Railz, and OpenAI. Whatifi is backed by a16z. As of this enrichment pass Whatifi publishes a marketing site, a Notion-hosted help center, and a web application, but exposes no public developer API, SDK, or webhook surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whatifi.png
layout: provider
modified: '2026-07-21'
name: Whatifi
nav: Providers
network: true
overview: 'Whatifi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Modeling, Forecasting, Scenario Planning, and Business Intelligence.


  Whatifi''s developer surface includes pricing, signup flow, engineering blog, and 9 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/whatifi/whatifi-2026-09-02T170740.png
security:
- kind: domain-security
  name: Whatifi Domain Security
  slug: whatifi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whatifi
tags:
- Company
- Financial Modeling
- Forecasting
- Scenario Planning
- Business Intelligence
- Fintech
- Small Business
- Accounting
website: https://www.whatifi.io
---

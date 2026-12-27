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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Consumer and financial data insights API documented at the Help site.
  name: Earnest Analytics API
  slug: earnest-analytics-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/earnest-analytics/well-known/earnest-analytics-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/earnest-analytics-help-security.txt
- group: agent
  href: https://artifacts.apis.io/earnest-analytics/well-known/earnest-analytics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/earnest-analytics-well-known.yml
- group: other
  href: https://artifacts.apis.io/earnest-analytics/hosts/earnest-analytics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/earnest-analytics-hosts.yml
- group: other
  href: https://artifacts.apis.io/earnest-analytics/vendors/earnest-analytics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/earnest-analytics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.earnestanalytics.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.earnestanalytics.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://dash.earnestanalytics.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.earnestanalytics.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.earnestanalytics.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://help.earnestanalytics.com/
- group: auth
  href: https://artifacts.apis.io/earnest-analytics/security/earnest-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earnest-analytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.earnestanalytics.com/
created: '2026-11-30'
description: Earnest Analytics provides consumer and financial data insights, offering credit card, debit card, consumer goods, web pricing, demographic, homebuilder, auto reseller, medical procedure, prescription drug, and location data. Based in New York with a team in Dublin, they serve investors, companies, and consultants to improve decision‑making with actionable analytics.
image: https://www.earnestanalytics.com/wp-content/uploads/2022/11/earnest-analytics.png
layout: provider
modified: '2026-11-30'
name: Earnest Analytics
nav: Providers
network: true
overview: 'Earnest Analytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Analytics, Consumer Insights, and Financial Services.


  Earnest Analytics'' developer surface includes support, signup flow, documentation, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 16.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 69.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Earnest Analytics Domain Security
  slug: earnest-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: earnest-analytics
tags:
- Company
- Data
- Analytics
- Consumer Insights
- Financial Services
website: https://www.earnestanalytics.com/
---

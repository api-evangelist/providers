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
- description: REST API for managing subscription lifecycle data, retrieving SaaS financial metrics (MRR, churn, ARPU, LTV), and accessing customer and engagement data on the ProfitWell Metrics (Paddle) platform. Au
  name: ProfitWell Metrics API
  slug: metrics-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.paddle.com/blog
- group: auth
  href: https://artifacts.apis.io/profitwell/security/profitwell-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/profitwell-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/profitwell/security/profitwell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/profitwell-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ProfitWell
- group: company
  title: ''
  type: Website
  url: https://www.paddle.com/profitwell-metrics
- group: docs
  title: ''
  type: Documentation
  url: https://www.paddle.com/help/profitwell-metrics
- group: start
  title: ''
  type: Signup
  url: https://www2.profitwell.com/free-subscription-analytics
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paddle.com/profitwell-metrics
- group: start
  title: ''
  type: Login
  url: https://my.profitwell.com/login
- group: other
  title: ''
  type: Paddle Parent Company
  url: https://www.paddle.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paddle.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paddlehq/
created: '2026-05-11'
description: ProfitWell (now ProfitWell Metrics by Paddle, following Paddle's 2022 acquisition of ProfitWell) is a free subscription analytics product that delivers accurate, real-time SaaS metrics such as MRR, churn, ARPU, LTV, retention, and cohort analysis by connecting directly to billing systems like Stripe, Braintree, Chargebee, Recurly, and Paddle. The ProfitWell API at https://api.profitwell.com/v2 provides programmatic access to subscription lifecycle events, customer data, financial metrics, and engagement data, authenticated via a bare API key passed in the Authorization header (no Bearer prefix).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/profitwell.png
layout: provider
modified: '2026-10-06'
name: ProfitWell
nav: Providers
network: true
overview: 'ProfitWell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Subscription Analytics, SaaS Metrics, Revenue Analytics, Churn, and MRR.


  ProfitWell''s developer surface includes engineering blog, documentation, signup flow, pricing, and 8 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 16.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.66
  coverage:
    artifact_dirs: 5
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/profitwell/profitwell-2026-06-20T192141.png
security:
- kind: domain-security
  name: ProfitWell Domain Security
  slug: profitwell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ProfitWell Vulnerability Disclosure
  slug: profitwell-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: profitwell
tags:
- Subscription Analytics
- SaaS Metrics
- Revenue Analytics
- Churn
- MRR
- Billing
website: https://www.paddle.com/profitwell-metrics
---

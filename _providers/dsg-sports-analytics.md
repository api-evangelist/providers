---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- description: The DSG Sports Data API exposes live scores, statistics, historical data, player and team information, fixtures, results, and odds across 80-plus sports through a per-sport documentation tree at dsg-a
  name: DSG Sports Data API
  slug: sports-data-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/dsg-sports-analytics/finops/dsg-sports-analytics-finops.yml
  title: ''
  type: FinOps
  url: finops/dsg-sports-analytics-finops.yml
- group: auth
  href: https://artifacts.apis.io/dsg-sports-analytics/security/dsg-sports-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dsg-sports-analytics-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/data-sports-group
- group: company
  title: ''
  type: Website
  url: https://datasportsgroup.com/
- group: other
  title: ''
  type: Products
  url: https://datasportsgroup.com/products-api/
- group: other
  title: ''
  type: Widgets
  url: https://datasportsgroup.com/sports-data-widgets-showcase/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datasportsgroup.com/privacy-policy/
- group: docs
  title: ''
  type: APIReference
  url: https://dsg-api.com/
- group: company
  title: ''
  type: Blog
  url: https://datasportsgroup.com/news-press/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/datasportsgroup
- group: operate
  title: ''
  type: Support
  url: https://datasportsgroup.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datasportsgroup.com/imprint/
- group: auth
  href: https://artifacts.apis.io/dsg-sports-analytics/authentication/dsg-sports-analytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dsg-sports-analytics-authentication.yml
- group: design
  href: https://artifacts.apis.io/dsg-sports-analytics/conventions/dsg-sports-analytics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dsg-sports-analytics-conventions.yml
- group: design
  href: https://artifacts.apis.io/dsg-sports-analytics/errors/dsg-sports-analytics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dsg-sports-analytics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dsg-sports-analytics/data-model/dsg-sports-analytics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dsg-sports-analytics-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dsg-sports-analytics/rate-limits/dsg-sports-analytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dsg-sports-analytics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dsg-sports-analytics/plans/dsg-sports-analytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dsg-sports-analytics-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dsg-sports-analytics/lifecycle/dsg-sports-analytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dsg-sports-analytics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dsg-sports-analytics/conformance/dsg-sports-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dsg-sports-analytics-conformance.yml
- group: design
  href: https://artifacts.apis.io/dsg-sports-analytics/components/dsg-sports-analytics-components.yml
  title: ''
  type: Components
  url: components/dsg-sports-analytics-components.yml
- group: build
  href: https://artifacts.apis.io/dsg-sports-analytics/packages/dsg-sports-analytics-packages.yml
  title: ''
  type: Packages
  url: packages/dsg-sports-analytics-packages.yml
- group: agent
  href: https://artifacts.apis.io/dsg-sports-analytics/mcp/dsg-sports-analytics-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dsg-sports-analytics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dsg-sports-analytics/llms/dsg-sports-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dsg-sports-analytics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dsg-sports-analytics/terms/dsg-sports-analytics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dsg-sports-analytics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dsg-sports-analytics/privacy/dsg-sports-analytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dsg-sports-analytics-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/dsg-sports-analytics/data-license/dsg-sports-analytics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dsg-sports-analytics-data-license.yml
created: '2025-03-01'
description: DSG Sports Analytics, operated by Data Sports Group, is a sports data provider offering live scores, statistics, historical data, fixtures, player and team information, and odds across more than 80 sports including soccer, basketball, American football, cricket, tennis, ice hockey, e-sports, and Olympic disciplines. The DSG Sports Data API delivers this content in JSON and XML over HTTPS using credential-based authentication.
finops:
- has_sources: false
  method: generated
  name: DSG Sports Analytics Finops
  primary_unit: ''
  service_category: API
  slug: dsg-sports-analytics-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dsg-sports-analytics.png
layout: provider
modified: '2026-09-06'
name: DSG Sports Analytics
nav: Providers
network: true
overview: 'DSG Sports Analytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analysis, Insights, Sports, Sports Data, and Live Scores.


  DSG Sports Analytics'' developer surface includes API reference, engineering blog, support, authentication, and 23 more developer resources.'
plans:
- name: DSG Sports Analytics Plans Pricing
  plan_count: 0
  slug: dsg-sports-analytics-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: DSG Sports Analytics Rate Limits
  slug: dsg-sports-analytics-rate-limits
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 22.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.57
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 23.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dsg-sports-analytics/dsg-sports-analytics-2026-06-20T180255.png
security:
- kind: authentication
  name: DSG Sports Analytics Authentication
  slug: dsg-sports-analytics-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: DSG Sports Analytics Domain Security
  slug: dsg-sports-analytics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dsg-sports-analytics
tags:
- Analysis
- Insights
- Sports
- Sports Data
- Live Scores
- Statistics
website: https://datasportsgroup.com/
---

---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'API Insights analyzes OpenAPI specifications (OAS v3, JSON or YAML) and produces detailed scorecards across AI Readiness, Design, Performance, and Security dimensions. Each category receives a letter '
  name: API Insights Analysis
  slug: api-insights-analysis
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/api-insights/hosts/api-insights-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/api-insights-hosts.yml
- group: other
  href: https://artifacts.apis.io/api-insights/vendors/api-insights-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/api-insights-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/api-insights/plans/api-insights-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/api-insights-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/api-insights/rate-limits/api-insights-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api-insights-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/api-insights/finops/api-insights-finops.yml
  title: ''
  type: FinOps
  url: finops/api-insights-finops.yml
- group: auth
  href: https://artifacts.apis.io/api-insights/security/api-insights-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-insights-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apiinsights.io/
- group: operate
  title: ''
  type: Support
  url: mailto:support@apiinsights.io
created: '2025-01-08'
description: API Insights is a free online tool powered by Treblle that provides advanced API analysis and monitoring by evaluating OpenAPI specifications across multiple dimensions including AI readiness, design quality, performance, and security. It scores APIs against industry benchmarks and provides actionable recommendations for improvement.
features:
- description: Evaluates schema descriptions, operation IDs, parameter documentation, and response descriptions to ensure APIs are well-structured for AI integration.
  name: AI Readiness Scoring
- description: Checks contact information, operation documentation, code examples, HTTP method variety, URL versioning, endpoint naming consistency, and rate-limiting headers.
  name: Design Analysis
- description: Assesses compression support, response sizes, HTTP/2 usage, load times, caching policies, and CDN implementation targeting 500ms or less.
  name: Performance Analysis
- description: Checks authentication enforcement, IDOR vulnerability risks, security scheme definitions, and HTTP security headers including HSTS, X-Frame-Options, and Content-Security-Policy.
  name: Security Analysis
- description: Scores APIs against industry peers with percentile rankings such as Top 10% in your industry.
  name: Industry Benchmarking
- description: Accepts OpenAPI v3 specifications via file upload or URL for instant analysis.
  name: OpenAPI Upload and URL Input
finops:
- has_sources: false
  method: generated
  name: API Insights Finops
  primary_unit: request
  service_category: API
  slug: api-insights-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/api-insights.png
layout: provider
modified: '2026-04-19'
name: API Insights
nav: Providers
network: true
overview: 'API Insights is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Readiness, Analysis, Analytics, API Design, and Dashboards.


  API Insights'' developer surface includes support and 7 more developer resources.'
plans:
- name: API Insights Plans Pricing
  plan_count: 3
  slug: api-insights-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: API Insights Rate Limits
  slug: api-insights-rate-limits
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.59
  coverage:
    artifact_dirs: 12
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 6.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/api-insights/api-insights-2026-06-20T172210.png
security:
- kind: domain-security
  name: API Insights Domain Security
  slug: api-insights-domain-security
  summary_line: TLSv1.3
slug: api-insights
tags:
- AI Readiness
- Analysis
- Analytics
- API Design
- Dashboards
- Developer Tools
- Insights
- Monitoring
- OpenAPI
- Platform
- Security
- Treblle
use_cases:
- description: Validate API design quality before publishing by running specifications through automated scoring checks.
  name: API Quality Assurance
- description: Identify authentication gaps, IDOR risks, and missing security headers before deployment.
  name: Security Compliance Review
- description: Ensure APIs are well-documented and structured for consumption by AI agents and LLM-based tools.
  name: AI Integration Readiness
- description: Detect missing compression, caching, or CDN configurations that degrade API performance.
  name: Performance Optimization
- description: Establish baseline design quality standards across API portfolios using industry benchmark scores.
  name: API Governance
website: https://apiinsights.io/
---

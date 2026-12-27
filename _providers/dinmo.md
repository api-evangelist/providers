---
access_model:
  confidence: high
  label: Paid plans from 350 EUR/month, annual commitment, 30-day trial
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://www.dinmo.com/pricing
  - plans/dinmo-plans-pricing.yml
  - https://docs.dinmo.io/customer-hub/profiles-api.md
  trial: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real-time read API for retrieving an activated model record (customer profile and its mapped activation attributes) by lookup key, for personalization use cases in apps and websites. Authenticated wit
  name: DinMo Personalization API
  slug: dinmo-personalization-api
artifact_total: 8
asyncapis:
- description: ''
  name: Dinmo Webhooks
  slug: dinmo-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://news.dinmo.com/rss
- group: company
  title: ''
  type: Website
  url: https://www.dinmo.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dinmo.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dinmo.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dinmo.io/customer-hub/profiles-api/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dinmo.io/guides/get-started-with-dinmo
- group: operate
  title: ''
  type: Support
  url: https://www.dinmo.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.dinmo.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://news.dinmo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dinmo.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.dinmo.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dinmo.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dinmo.com/legals/privacy/
- group: agent
  href: https://artifacts.apis.io/dinmo/llms/dinmo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dinmo-llms.txt
- group: auth
  href: https://artifacts.apis.io/dinmo/authentication/dinmo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dinmo-authentication.yml
- group: design
  href: https://artifacts.apis.io/dinmo/errors/dinmo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dinmo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dinmo/conventions/dinmo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dinmo-conventions.yml
- group: design
  href: https://artifacts.apis.io/dinmo/lifecycle/dinmo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dinmo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/dinmo/changelog/dinmo-changelog.yml
  title: DinMo Changelog (structured)
  type: ChangeLog
  url: changelog/dinmo-changelog.yml
- group: auth
  href: https://artifacts.apis.io/dinmo/security/dinmo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dinmo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dinmo/mcp/dinmo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dinmo-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/dinmo/plans/dinmo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dinmo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dinmo/rate-limits/dinmo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dinmo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dinmo/conformance/dinmo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dinmo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/dinmo/conformance/dinmo-conformance.yml
  title: SOC 2 Type 2, GDPR, CCPA (published in DinMo security and privacy docs)
  type: Compliance
  url: conformance/dinmo-conformance.yml
- group: design
  href: https://artifacts.apis.io/dinmo/data-model/dinmo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dinmo-data-model.yml
- group: design
  href: https://artifacts.apis.io/dinmo/asyncapi/dinmo-webhooks.yml
  title: Webhook destination connector (DinMo is the sender; no AsyncAPI published)
  type: Webhooks
  url: asyncapi/dinmo-webhooks.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.dinmo.com/integrations/
- group: learn
  title: ''
  type: Tutorials
  url: https://www.dinmo.com/tutorials/
- group: other
  title: ''
  type: CaseStudies
  url: https://www.dinmo.com/customer-stories/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dinmo-io/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@DinMoTube
- group: commercial
  href: https://artifacts.apis.io/dinmo/terms/dinmo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dinmo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dinmo/privacy/dinmo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dinmo-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/dinmo/data-license/dinmo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dinmo-data-license.yml
created: '2026-07-17'
description: DinMo is a composable Customer Data Platform (CDP) that turns a cloud data warehouse into a marketing activation engine. It connects directly to Snowflake, Google BigQuery, Databricks, Amazon Redshift, PostgreSQL, Microsoft Fabric, and ClickHouse, lets non-technical teams model customer data and build no-code segments, and activates those audiences to more than a hundred destination platforms (ad networks, CRMs, marketing and messaging tools) via Reverse ETL with a zero-data-copy architecture built for GDPR and FADP compliance. DinMo also exposes a Personalization API for retrieving activated model records in real time, plus AI predictions (LTV, churn), identity resolution, a Customer Hub, and event tracking. The company is Paris-based and backed by Seedcamp.
finops:
- has_sources: true
  method: derived
  name: DinMo Finops
  primary_unit: subscription
  service_category: ''
  slug: dinmo-finops
  template: false
image: https://www.dinmo.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: DinMo
nav: Providers
network: true
overview: 'DinMo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Data Platform, CDP, Reverse ETL, and Data Activation.


  The DinMo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  DinMo''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, pricing, and 28 more developer resources.'
plans:
- name: DinMo Plans Pricing
  plan_count: 4
  slug: dinmo-plans-pricing
- name: DinMo Price Estimates
  plan_count: 0
  slug: dinmo-price-estimates
random_paper: 15
rate_limits:
- limit_count: 1
  name: DinMo Rate Limits
  slug: dinmo-rate-limits
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 52.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.09
  coverage:
    artifact_dirs: 27
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 54.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dinmo/dinmo-2026-07-25T212055.png
security:
- kind: authentication
  name: DinMo Authentication
  slug: dinmo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DinMo Domain Security
  slug: dinmo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dinmo
tags:
- Company
- Customer Data Platform
- CDP
- Reverse ETL
- Data Activation
- Data Warehouse
- Audience Segmentation
- Marketing
- Personalization
- MarTech
website: https://www.dinmo.com
---

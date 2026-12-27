---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Live audience and traffic data updated every three seconds — top pages, referrers, geographies, engaged time, loyalty, and live concurrent visitors — the data behind the Real-Time Dashboard. HTTP GET,
  name: Chartbeat Real-Time API
  slug: chartbeat-real-time-api
- description: Summary historical traffic data for a site over custom date ranges, via an asynchronous submit / status / results job model. Supports one-time and recurring queries with configurable metrics, dimensio
  name: Chartbeat Historical API (Advanced Queries)
  slug: chartbeat-historical-api-advanced-queries
- description: Programmatic access to headline testing data — raw variant-level data, summary reports, and variant reports for headline tests run over a custom time range.
  name: Chartbeat Headline Testing API
  slug: chartbeat-headline-testing-api
- description: Retrieve the top articles that drove a given conversion event for a specified host and date range, with counts attributed per path.
  name: Chartbeat Conversion API
  slug: chartbeat-conversion-api
- description: Programmatic access to Chartbeat Data Lab datasets for deeper custom analysis of audience and content performance.
  name: Chartbeat Data Lab API
  slug: chartbeat-data-lab-api
artifact_total: 11
common:
- group: company
  title: ''
  type: Blog
  url: https://chartbeat.com/resources/
- group: company
  title: ''
  type: BlogRSS
  url: https://chartbeat.com/feed/
- group: company
  title: ''
  type: Website
  url: https://chartbeat.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.chartbeat.com/cbp
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chartbeat.com/cbp
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chartbeat.com/cbp/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chartbeat.com/cbp/api/real-time-apis/getting-started-with-our-real-time-api
- group: other
  title: ''
  type: APIExplorer
  url: https://chartbeat.com/docs/api/explore/
- group: operate
  title: ''
  type: Support
  url: https://help.chartbeat.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.chartbeat.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chartbeat.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chartbeat-labs
- group: commercial
  title: ''
  type: Pricing
  url: https://chartbeat.com/product/chartbeat-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://chartbeat.com/signin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chartbeat.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chartbeat.com/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.chartbeat.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/chartbeat/authentication/chartbeat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chartbeat-authentication.yml
- group: operate
  href: https://artifacts.apis.io/chartbeat/rate-limits/chartbeat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chartbeat-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/chartbeat/conventions/chartbeat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chartbeat-conventions.yml
- group: design
  href: https://artifacts.apis.io/chartbeat/lifecycle/chartbeat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chartbeat-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/chartbeat/packages/chartbeat-packages.yml
  title: ''
  type: Packages
  url: packages/chartbeat-packages.yml
- group: build
  href: https://artifacts.apis.io/chartbeat/packages/chartbeat-packages.yml
  title: ''
  type: SDKs
  url: packages/chartbeat-packages.yml
- group: auth
  href: https://artifacts.apis.io/chartbeat/security/chartbeat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chartbeat-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.chartbeat.com/
- group: commercial
  href: https://artifacts.apis.io/chartbeat/plans/chartbeat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chartbeat-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/chartbeat/sandbox/chartbeat-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chartbeat-sandbox.yml
- group: design
  href: https://artifacts.apis.io/chartbeat/conformance/chartbeat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chartbeat-conformance.yml
- group: design
  href: https://artifacts.apis.io/chartbeat/data-model/chartbeat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chartbeat-data-model.yml
- group: design
  href: https://artifacts.apis.io/chartbeat/components/chartbeat-components.yml
  title: ''
  type: Components
  url: components/chartbeat-components.yml
- group: commercial
  href: https://artifacts.apis.io/chartbeat/terms/chartbeat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chartbeat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chartbeat/privacy/chartbeat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chartbeat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chartbeat/compliance/chartbeat-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chartbeat-compliance.yml
- group: other
  href: https://artifacts.apis.io/chartbeat/eligibility/chartbeat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chartbeat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chartbeat/ai-preferences/chartbeat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chartbeat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chartbeat/data-license/chartbeat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chartbeat-data-license.yml
created: '2026-07-17'
description: 'Chartbeat is a real-time content analytics and audience-engagement platform built for digital publishers, media brands, and editorial teams. It measures how audiences read, watch, and engage with content the moment it is published, reporting live traffic, engaged time, loyalty, video engagement, and headline performance. Beyond its dashboards, Chartbeat exposes public HTTP APIs: a Real-Time API for live traffic and video data updated every three seconds, a Historical (Advanced Queries) API for summary traffic reporting, and Headline Testing, Conversion, and Data Lab APIs, plus JavaScript, iOS, Android, and React Native tracking SDKs for data collection. Authentication is via an account API key sent in the X-CB-AK header.'
finops:
- has_sources: true
  method: derived
  name: Chartbeat Finops
  primary_unit: ''
  service_category: ''
  slug: chartbeat-finops
  template: true
image: https://chartbeat.com/wp-content/uploads/2024/04/Chartbeat-logo-Navy-300ppi@2x.png
layout: provider
modified: '2026-10-06'
name: Chartbeat
nav: Providers
network: true
overview: 'Chartbeat is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Analytics, Content Analytics, and Real-Time Analytics.


  Chartbeat''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Chartbeat Plans Pricing
  plan_count: 4
  slug: chartbeat-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Chartbeat Rate Limits
  slug: chartbeat-rate-limits
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 41.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.48
  coverage:
    artifact_dirs: 29
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 78.6
    operational_transparency: 38.1
  previous_composite: 42.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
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
screenshot: https://apis.io/screenshots/chartbeat/chartbeat-2026-07-25T205108.png
security:
- kind: authentication
  name: Chartbeat Authentication
  slug: chartbeat-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Chartbeat Domain Security
  slug: chartbeat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Chartbeat Trust Center
  slug: chartbeat-trust-center
  summary_line: trust center published
slug: chartbeat
tags:
- Company
- Software-as-a-Service
- Analytics
- Content Analytics
- Real-Time Analytics
- Audience Engagement
- Publishing
- Media
- Web Analytics
- Video Analytics
website: https://chartbeat.com/
---

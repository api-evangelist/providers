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
- description: The Cloud Dynamics API (formerly the Intricately API) provides access to cloud adoption, usage, and spend data on companies, products, applications, and domains. Requests authenticate with an X-API-KE
  name: Cloud Dynamics API (Intricately)
  slug: cloud-dynamics-api-intricately
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/intricately/rate-limits/intricately-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intricately-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://intricately.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.intricately.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kb.intricately.com/
- group: operate
  title: ''
  type: Support
  url: https://help.intricately.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.intricately.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://help.intricately.com/articles/5366497774-request-an-api-key
- group: start
  title: ''
  type: SignUp
  url: https://content.intricately.com/demo
- group: start
  title: ''
  type: Login
  url: https://my.intricately.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hginsights.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hginsights.com/privacy-policy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://kb.intricately.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/intricately/security/intricately-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intricately-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/intricately/plans/intricately-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intricately-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/intricately/packages/intricately-packages.yml
  title: ''
  type: Packages
  url: packages/intricately-packages.yml
- group: design
  href: https://artifacts.apis.io/intricately/conformance/intricately-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intricately-conformance.yml
- group: auth
  href: https://artifacts.apis.io/intricately/security/intricately-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/intricately-trust-center.yml
created: '2026-07-17'
description: Intricately is a cloud and technology spend intelligence platform that tracks the adoption, usage, and spend of more than 15,000 cloud products across millions of companies worldwide, giving sales and marketing teams the signals they need to find accounts, spot active sales cycles, and predict churn. Founded in 2014 in San Francisco and backed by Bloomberg Beta, GitHub, Susa Ventures, and Singtel Innov8, Intricately was acquired by HG Insights in March 2022 and its data product is now delivered as the Cloud Dynamics API. The REST API (https://api.intricately.com/api/v2) authenticates with an X-API-KEY header and centers on asynchronous Bulk Jobs that enrich lists of domains with cloud adoption, product signatures, revenue, and digital-relationship data. API access is available on Enterprise plans.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intricately.png
layout: provider
modified: '2026-09-16'
name: Intricately
nav: Providers
network: true
overview: 'Intricately is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales Intelligence, Cloud Intelligence, Technographics, and Data Enrichment.


  Intricately''s developer surface includes documentation, support, pricing, signup flow, and 13 more developer resources.'
plans:
- name: Intricately Plans Pricing
  plan_count: 0
  slug: intricately-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Intricately Rate Limits
  slug: intricately-rate-limits
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 30.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.86
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 31.9
  provenance:
    conformance: derived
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
screenshot: https://apis.io/screenshots/intricately/intricately-2026-07-25T222720.png
security:
- kind: authentication
  name: Intricately Authentication
  slug: intricately-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Intricately Domain Security
  slug: intricately-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Intricately Trust Center
  slug: intricately-trust-center
  summary_line: SOC 2 Type 2
slug: intricately
tags:
- Company
- Sales Intelligence
- Cloud Intelligence
- Technographics
- Data Enrichment
- Cloud Spend
- Market Intelligence
website: https://intricately.com
---

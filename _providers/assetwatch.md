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
- description: AssetWatch provides an API for asset condition monitoring and predictive maintenance data.
  name: AssetWatch API
  slug: assetwatch-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.assetwatch.com/blog/rss.xml
- group: agent
  href: https://artifacts.apis.io/assetwatch/llms/assetwatch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assetwatch-llms.txt
- group: other
  href: https://artifacts.apis.io/assetwatch/hosts/assetwatch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assetwatch-hosts.yml
- group: other
  href: https://artifacts.apis.io/assetwatch/vendors/assetwatch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assetwatch-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.assetwatch.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.assetwatch.com/msa/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.assetwatch.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.assetwatch.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.assetwatch.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.assetwatch.com/blog
- group: auth
  href: https://artifacts.apis.io/assetwatch/security/assetwatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assetwatch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.assetwatch.com/
- group: other
  href: https://artifacts.apis.io/assetwatch/privacy/assetwatch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/assetwatch-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://api.assetwatch.com/mcp
  - status: 403
    url: https://forgeglobal.com/assetwatch_stock/
  reason: no-developer-program
  state: none
created: '2026-09-26'
description: AssetWatch provides advanced asset condition monitoring and predictive maintenance solutions for industrial plants. Their platform combines vibration analysis, oil analysis, AI-driven insights, and human expertise to help organizations reduce unplanned downtime, improve reliability, and optimize maintenance strategies across various industries such as chemicals, food & beverage, metals, mining, and more.
image: https://cdn.prod.website-files.com/63218ae5858431d054be1093/63d2d51d19229c2fc32a7d1b_opengraph-assetwatch.jpg
layout: provider
modified: '2026-10-06'
name: AssetWatch
nav: Providers
network: true
overview: 'AssetWatch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Asset Management, Predictive Maintenance, Industrial IoT, and Monitoring.


  AssetWatch''s developer surface includes getting-started guide, engineering blog, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.16
  coverage:
    artifact_dirs: 11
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
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/assetwatch/assetwatch-2026-10-11T100558.png
security:
- kind: domain-security
  name: AssetWatch Domain Security
  slug: assetwatch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: assetwatch
tags:
- Company
- Asset Management
- Predictive Maintenance
- Industrial IoT
- Monitoring
website: https://www.assetwatch.com/
---

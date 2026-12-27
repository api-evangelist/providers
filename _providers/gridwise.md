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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://gridwise.io/
- group: other
  title: Gridwise Analytics
  type: DataProduct
  url: https://gridwise.io/analytics
- group: operate
  title: Help Center
  type: Support
  url: https://help.gridwise.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://gridwise.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gridwise.io/termsofservice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gridwise.io/privacypolicy
- group: other
  title: ''
  type: DataUsePolicy
  url: https://gridwise.io/data-use
- group: auth
  href: https://artifacts.apis.io/gridwise/security/gridwise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridwise-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gridwise/llms/gridwise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gridwise-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gridwise/terms/gridwise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gridwise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gridwise/privacy/gridwise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gridwise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gridwise/eligibility/gridwise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gridwise-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gridwise/ai-preferences/gridwise-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gridwise-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gridwise/data-license/gridwise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gridwise-data-license.yml
created: '2026-07-17'
description: Gridwise is an earnings-tracking and optimization platform for rideshare and delivery gig workers, aggregating mileage, trip, and income data across gig platforms such as Uber, Lyft, DoorDash, Grubhub, Instacart, and Amazon Flex so drivers can see where they earn most and drive more strategically. Alongside the consumer app, Gridwise operates Gridwise Analytics, a B2B mobility-data business that turns millions of anonymized driver location, trip, and earnings records into industry benchmarking, KPI, and market-intelligence products for gig mobility platforms, financial services, retailers/merchants, and autonomous vehicle fleets. Data is delivered as aggregated weekly reports, record-level trip datasets, and consumer/driver surveys through commercial engagement. Gridwise does not currently publish a public developer API; this profile captures its consumer, data-product, support, and policy surfaces.
image: https://cdn.prod.website-files.com/693147a965e7b9aee335db32/69a1bed787b6ae592573dff7_graph%20image.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.gridwise.io over HTTP.
  name: Gridwise MCP Server
  slug: gridwise
modified: '2026-07-19'
name: Gridwise
nav: Providers
network: true
overview: 'Gridwise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gig Economy, Rideshare, Delivery, and Mobility Data.


  Gridwise''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.95
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gridwise/gridwise-2026-07-25T220335.png
security:
- kind: domain-security
  name: Gridwise Domain Security
  slug: gridwise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gridwise
tags:
- Company
- Gig Economy
- Rideshare
- Delivery
- Mobility Data
- Analytics
- Earnings Tracking
- Data Products
website: https://gridwise.io/
---

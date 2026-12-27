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
- description: NewsData.io API for retrieving live breaking news and historical news data from over 82,000 sources, with search, filtering, and multi-language support.
  name: NewsData
  slug: newsdata
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/newsdata/plans/newsdata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newsdata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/newsdata/rate-limits/newsdata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/newsdata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/newsdata/finops/newsdata-finops.yml
  title: ''
  type: FinOps
  url: finops/newsdata-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.newsdata.io/
- group: auth
  href: https://artifacts.apis.io/newsdata/security/newsdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newsdata-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/newsdataapi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/newsdata
- group: docs
  title: NewsData Documentation
  type: Documentation
  url: https://newsdata.io/documentation
- group: start
  title: NewsData Sign Up
  type: Signup
  url: https://newsdata.io/register
- group: commercial
  title: NewsData Pricing
  type: Pricing
  url: https://newsdata.io/pricing
- group: agent
  title: ''
  type: LlmsText
  url: https://newsdata.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://newsdata.io/blog/feed/
created: '2025-02-09'
description: NewsData.io provides live breaking news and historical news data going back to January 2018, sourced from over 82,000 sources worldwide. The API supports searching, filtering by source, language, country, and category, and returns results in JSON format suitable for analytics, monitoring, and AI training.
finops:
- has_sources: false
  method: generated
  name: NewsData Finops
  primary_unit: request
  service_category: API
  slug: newsdata-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/newsdata.png
layout: provider
modified: '2026-07-25'
name: NewsData
nav: Providers
network: true
overview: 'NewsData is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include News, Media, Search, and Content.


  NewsData''s developer surface includes documentation, signup flow, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: NewsData Plans Pricing
  plan_count: 3
  slug: newsdata-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: NewsData Rate Limits
  slug: newsdata-rate-limits
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 14.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newsdata/newsdata-2026-06-20T190303.png
security:
- kind: domain-security
  name: NewsData Domain Security
  slug: newsdata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: newsdata
tags:
- News
- Media
- Search
- Content
website: https://www.newsdata.io/
---

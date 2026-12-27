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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is provided via the Operations Handbook guide on the Looper Insights website.
  name: Looper Insights API
  slug: looper-insights-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/looperinsights/llms/looperinsights-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/looperinsights-llms.txt
- group: agent
  href: https://artifacts.apis.io/looperinsights/well-known/looperinsights-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/looperinsights-well-known.yml
- group: other
  href: https://artifacts.apis.io/looperinsights/hosts/looperinsights-hosts.yml
  title: ''
  type: Hosts
  url: hosts/looperinsights-hosts.yml
- group: other
  href: https://artifacts.apis.io/looperinsights/vendors/looperinsights-vendors.yml
  title: ''
  type: Vendors
  url: vendors/looperinsights-vendors.yml
- group: auth
  href: https://looperinsights.com/security/
  title: ''
  type: Security
  url: https://looperinsights.com/security/?utm_source=Looper%20AI%20Demo&utm_medium=Footer&utm_campaign=Security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://looperinsights.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://looperinsights.com/category/news/
- group: company
  title: ''
  type: Blog
  url: https://looperinsights.com/category/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.looperinsights.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LooperInsights
- group: auth
  href: https://artifacts.apis.io/looperinsights/security/looperinsights-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/looperinsights-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://looperinsights.com
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discovered despite documentation pages existing.
  evidence:
  - status: 200
    url: https://looperinsights.com/resources/guides/the-operations-handbook/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Looperinsights provides AI-driven analytics and insights for streaming platforms, helping content providers understand audience behavior, optimize recommendations, and improve engagement. Their platform aggregates data across devices and services, offering customizable dashboards, trend analysis, and actionable reports for media companies and advertisers.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/lovp_3j8kz2azya9ajaxnf23tajhjw1/51f49a1a54cc06b8b6d51656a67f754d_1792667797001.png
layout: provider
modified: '2026-12-06'
name: Looperinsights
nav: Providers
network: true
overview: 'Looperinsights is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Analytics, Media, Streaming, and Insights.


  Looperinsights'' developer surface includes engineering blog, documentation, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 12.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/looperinsights/looperinsights-2026-12-08T225314.png
security:
- kind: domain-security
  name: Looperinsights Domain Security
  slug: looperinsights-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: looperinsights
tags:
- Artificial Intelligence
- Analytics
- Media
- Streaming
- Insights
- Data
website: https://looperinsights.com
---

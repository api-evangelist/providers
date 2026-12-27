---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Subscriber-only Model Context Protocol server for querying the companies and KPIs in a firm's Oxford Data Plan subscription in plain language from Claude, ChatGPT, Gemini and other MCP clients. The en
  name: Oxford Data Plan MCP Server
  slug: oxford-data-plan-mcp-server
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/oxford-data-plan/llms/oxford-data-plan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oxford-data-plan-llms.txt
- group: agent
  href: https://artifacts.apis.io/oxford-data-plan/well-known/oxford-data-plan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oxford-data-plan-well-known.yml
- group: other
  href: https://artifacts.apis.io/oxford-data-plan/hosts/oxford-data-plan-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oxford-data-plan-hosts.yml
- group: build
  href: https://artifacts.apis.io/oxford-data-plan/integrations/oxford-data-plan-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/oxford-data-plan-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oxford-data-plan/vendors/oxford-data-plan-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oxford-data-plan-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://oxford-dp.com
- group: auth
  href: https://artifacts.apis.io/oxford-data-plan/security/oxford-data-plan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oxford-data-plan-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://oxford-dp.com/blogs
- group: company
  title: ''
  type: BlogRSS
  url: https://oxford-dp.com/blogs/feed
- group: start
  title: ''
  type: Login
  url: https://dashboard.oxford-dp.com
- group: operate
  title: ''
  type: Support
  url: https://oxford-dp.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oxford-dp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oxford-dp.com/privacy-and-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://oxford-dp.com/privacy-and-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oxford-dp/
coverage:
  checked: '2026-12-23'
  detail: Oxford Data Plan documents a subscriber-only MCP server plus Amazon S3 and Snowflake data delivery, but publishes no endpoint, API reference, contract or prices; the MCP page sends access and pricing questions to its sales team.
  evidence:
  - status: 200
    url: https://oxford-dp.com/mcp
  - status: 200
    url: https://oxford-dp.com/coverage
  - status: 200
    url: https://dashboard.oxford-dp.com
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Oxford Data Plan Ltd is a London-based alternative data provider for investors. It turns proprietary and alternative datasets (transaction, web-collected, industry panel and location-based data) into daily KPI estimates, quarterly KPI forecasts and sector insights for listed companies, and delivers them through an authenticated dashboard, Amazon S3, Snowflake and a subscriber-only Model Context Protocol (MCP) server. No public API reference, OpenAPI or self-serve signup is published; access and pricing are arranged through sales.
image: https://fls-a30abf93-4a3b-4351-b401-cf7e259a61ed.laravel.cloud/glide/containers/assets/brand/logo.png/ea65ddbf7b62e1c28afc44842ea27909/logo.png
layout: provider
modified: '2026-12-23'
name: Oxford Data Plan
nav: Providers
network: true
overview: 'Oxford Data Plan is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Alternative Data, Investor, KPI Estimates, Sector Insights, and Data Provider.


  Oxford Data Plan''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Oxford Data Plan Plans Pricing
  plan_count: 0
  slug: oxford-data-plan-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Oxford Data Plan Rate Limits
  slug: oxford-data-plan-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oxford Data Plan Domain Security
  slug: oxford-data-plan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oxford-data-plan
tags:
- Alternative Data
- Investor
- KPI Estimates
- Sector Insights
- Data Provider
- Financial Data
- MCP
website: https://oxford-dp.com
---

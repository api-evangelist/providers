---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/scraptik-com/llms/scraptik-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scraptik-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scraptik-com/well-known/scraptik-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scraptik-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scraptik-com/hosts/scraptik-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scraptik-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scraptik-com/vendors/scraptik-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scraptik-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://scraptik.com/login
- group: auth
  href: https://artifacts.apis.io/scraptik-com/security/scraptik-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scraptik-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scraptik.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://scraptik.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-31'
  detail: All attempted OpenAPI discovery URLs on scraptik.com returned 404, and no documentation host was found.
  evidence:
  - status: 404
    url: https://scraptik.com/openapi.json
  - status: 404
    url: https://scraptik.com/openapi.yaml
  - status: 404
    url: https://scraptik.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: ScrapTik provides an unofficial TikTok API that delivers creator analytics, video statistics, comments, and search capabilities. It offers data such as follower counts, video performance metrics, comment threads, hashtag trends, and sound usage, accessible via a REST API on RapidAPI, an Apify actor, or an MCP server for AI agents. The service supports pay‑per‑call pricing, custom volume plans, and integrates with platforms like Base for cryptocurrency payments. It is aimed at developers, marketers, and analysts needing public TikTok data without requiring an official TikTok account.
image: https://scraptik.com/assets/wordmark-3371ef81a6fa1016d41345ca14ef714099267df6a18215f3d21db38d34f46c77.png
layout: provider
modified: '2026-10-31'
name: scraptik-com
nav: Providers
network: true
overview: scraptik-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Analytics, TikTok, and Data.
plans:
- name: scraptik-com Plans Pricing
  plan_count: 0
  slug: scraptik-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: scraptik-com Rate Limits
  slug: scraptik-com-rate-limits
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.89
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scraptik-com/scraptik-com-2026-11-03T142839.png
security:
- kind: authentication
  name: scraptik-com Authentication
  slug: scraptik-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: scraptik-com Domain Security
  slug: scraptik-com-domain-security
  summary_line: TLSv1.3
slug: scraptik-com
tags:
- Company
- Social Media
- Analytics
- TikTok
- Data
- Marketing
website: https://scraptik.com/
---

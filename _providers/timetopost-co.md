---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TimeToPost API provides endpoints for scheduling social media posts, managing accounts, and accessing analytics as documented in the API reference.
  name: TimeToPost API
  slug: timetopost-api
artifact_total: 7
asyncapis:
- description: ''
  name: Timetopost Co Webhooks
  slug: timetopost-co-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/timetopost-co/rate-limits/timetopost-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/timetopost-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/timetopost-co/plans/timetopost-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/timetopost-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/timetopost-co/asyncapi/timetopost-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/timetopost-co-webhooks.yml
- group: build
  href: https://artifacts.apis.io/timetopost-co/cli/timetopost-co-cli.yml
  title: ''
  type: CLI
  url: cli/timetopost-co-cli.yml
- group: auth
  href: https://artifacts.apis.io/timetopost-co/authentication/timetopost-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/timetopost-co-authentication.yml
- group: agent
  href: https://artifacts.apis.io/timetopost-co/llms/timetopost-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timetopost-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/timetopost-co/mcp/timetopost-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/timetopost-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/timetopost-co/well-known/timetopost-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timetopost-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/timetopost-co/hosts/timetopost-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timetopost-co-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://timetopost.co/login/
- group: auth
  href: https://artifacts.apis.io/timetopost-co/security/timetopost-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timetopost-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timetopost.co/
- group: docs
  title: ''
  type: Documentation
  url: https://timetopost.co/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://timetopost.co/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://timetopost.co/docs/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://timetopost.co/pricing/
- group: company
  title: ''
  type: Blog
  url: https://timetopost.co/blog/
- group: operate
  title: ''
  type: Support
  url: https://timetopost.co/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://timetopost.co/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://timetopost.co/terms/
coverage:
  checked: '2026-11-26'
  detail: API reference page renders HTML via JavaScript, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 200
    url: https://timetopost.co/docs/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: TimeToPost is a social media scheduling platform that lets users automate posting across 17 networks, offering AI‑generated content, analytics, and an MCP server for AI assistants. Plans start at $12/month with free starter posts, and the service includes tools for auto‑SEO, content creation, and detailed performance metrics.
image: https://timetopost.co/opengraph-image?f3bb227a361f2952
layout: provider
mcp_servers:
- description: Remote MCP server at api.timetopost.co requiring OAuth.
  name: TimeToPost MCP Server
  slug: timetopost-co-mcp-yml
modified: '2026-11-26'
name: TimeToPost
nav: Providers
network: true
overview: 'TimeToPost is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Scheduling, Automation, Artificial Intelligence, and Marketing.


  The TimeToPost catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  TimeToPost''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: TimeToPost Plans Pricing
  plan_count: 3
  slug: timetopost-co-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 11
  name: TimeToPost Rate Limits
  slug: timetopost-co-rate-limits
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 44.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.58
  coverage:
    artifact_dirs: 15
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 66.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TimeToPost Authentication
  slug: timetopost-co-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TimeToPost Domain Security
  slug: timetopost-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: timetopost-co
tags:
- Social Media
- Scheduling
- Automation
- Artificial Intelligence
- Marketing
- Company
website: https://timetopost.co/
---

---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
asyncapis:
- description: ''
  name: Postsyncer Com Webhooks
  slug: postsyncer-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/postsyncer-com/rate-limits/postsyncer-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postsyncer-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postsyncer-com/plans/postsyncer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postsyncer-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postsyncer-com/asyncapi/postsyncer-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/postsyncer-com-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/postsyncer-com/authentication/postsyncer-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postsyncer-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/postsyncer-com/llms/postsyncer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postsyncer-com-llms.txt
- group: other
  href: https://artifacts.apis.io/postsyncer-com/a2a/postsyncer-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/postsyncer-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/postsyncer-com/well-known/postsyncer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postsyncer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/postsyncer-com/hosts/postsyncer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postsyncer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/postsyncer-com/vendors/postsyncer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postsyncer-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/postsyncer-com/packages/postsyncer-com-packages.yml
  title: ''
  type: SDKs
  url: packages/postsyncer-com-packages.yml
- group: build
  href: https://artifacts.apis.io/postsyncer-com/packages/postsyncer-com-packages.yml
  title: ''
  type: Packages
  url: packages/postsyncer-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postsyncer.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://postsyncer.com/accounts/register?source=navbar-register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postsyncer.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://postsyncer.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://postsyncer.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.postsyncer.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.postsyncer.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.postsyncer.com/introduction
- group: auth
  href: https://artifacts.apis.io/postsyncer-com/security/postsyncer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postsyncer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postsyncer.com/
coverage:
  checked: '2026-11-21'
  detail: Documentation is served as a JavaScript-rendered site; no machine‑readable OpenAPI spec was found despite probing known locations.
  evidence:
  - status: 200
    url: https://docs.postsyncer.com/api-reference/introduction
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: PostSyncer is a social media scheduling platform that supports posting to 12 platforms including Twitter, Facebook, Instagram, TikTok, YouTube, Pinterest, Threads, Telegram, LinkedIn, Bluesky, Mastodon, and Google Business Profile. It offers features such as AI agents, MCP integration, REST API, webhooks, OAuth delegation, CLI tools, and a developer-friendly API for automating social media workflows. The service provides a free tier, various pricing plans, and extensive documentation for developers.
image: https://postsyncer.com/images/og/banner.png?v2
layout: provider
modified: '2026-11-21'
name: PostSyncer
nav: Providers
network: true
overview: 'PostSyncer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Scheduling, Automation, and Marketing.


  The PostSyncer catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  PostSyncer''s developer surface includes authentication, signup flow, pricing, engineering blog, getting-started guide, documentation, API reference, and 14 more developer resources.'
plans:
- name: PostSyncer Plans Pricing
  plan_count: 4
  slug: postsyncer-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: PostSyncer Rate Limits
  slug: postsyncer-com-rate-limits
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 41.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.31
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.0
    catalog_earned_first_party: 24.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 48.8
    discoverability: 46.4
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PostSyncer Authentication
  slug: postsyncer-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PostSyncer Domain Security
  slug: postsyncer-com-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: postsyncer-com
tags:
- Social Media
- Scheduling
- Automation
- Marketing
website: https://postsyncer.com/
---

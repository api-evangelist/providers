---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HookSend provides an API for Instagram DM automation, described in its documentation.
  name: HookSend API
  slug: hooksend-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/hooksend-app/rate-limits/hooksend-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hooksend-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hooksend-app/plans/hooksend-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hooksend-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hooksend-app/llms/hooksend-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hooksend-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/hooksend-app/well-known/hooksend-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hooksend-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/hooksend-app/hosts/hooksend-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hooksend-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/hooksend-app/vendors/hooksend-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hooksend-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://hooksend.app/login
- group: company
  title: ''
  type: Blog
  url: https://hooksend.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://hooksend.app/blog/instagram-story-reply-automation
- group: auth
  href: https://artifacts.apis.io/hooksend-app/security/hooksend-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hooksend-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hooksend.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hooksend.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hooksend.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hooksend.app/pricing
coverage:
  checked: '2026-11-11'
  detail: HookSend documentation is HTML only and provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://hooksend.app/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HookSend automates Instagram direct messages and answers them with AI. It lets users comment keywords, story replies or DMs to trigger messages, and AI answers follow‑up questions from the user’s own documents, all using the official Meta Graph API. The service offers a free tier of 8,000 DMs per month and paid plans up to $50/month, targeting social commerce and Instagram automation.
image: https://hooksend.app/opengraph-image?8a5bdb73dc079849
layout: provider
modified: '2026-11-11'
name: HookSend
nav: Providers
network: true
overview: 'HookSend is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Instagram, Automation, Artificial Intelligence, Social Commerce, and Software-as-a-Service.


  HookSend''s developer surface includes engineering blog, getting-started guide, pricing, and 11 more developer resources.'
plans:
- name: HookSend Plans Pricing
  plan_count: 6
  slug: hooksend-app-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: HookSend Rate Limits
  slug: hooksend-app-rate-limits
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 25.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.3
  coverage:
    artifact_dirs: 14
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.3
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/hooksend-app/hooksend-app-2026-12-08T215022.png
security:
- kind: domain-security
  name: HookSend Domain Security
  slug: hooksend-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hooksend-app
tags:
- Instagram
- Automation
- Artificial Intelligence
- Social Commerce
- Software-as-a-Service
website: https://hooksend.app/
---

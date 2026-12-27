---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for TorchlyHQ (no public OpenAPI spec discovered)
  name: TorchlyHQ API
  slug: torchlyhq-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/torchlyhq-com/plans/torchlyhq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/torchlyhq-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/torchlyhq-com/llms/torchlyhq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/torchlyhq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/torchlyhq-com/well-known/torchlyhq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/torchlyhq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/torchlyhq-com/hosts/torchlyhq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/torchlyhq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/torchlyhq-com/vendors/torchlyhq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/torchlyhq-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.torchlyhq.com/login
- group: auth
  href: https://artifacts.apis.io/torchlyhq-com/security/torchlyhq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/torchlyhq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://torchlyhq.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://torchlyhq.com/brand-form
- group: operate
  title: ''
  type: Support
  url: https://torchlyhq.com/about
- group: company
  title: ''
  type: Blog
  url: https://torchlyhq.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://torchlyhq.com/pricing
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://app.torchlyhq.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Torchly is the ad network for private communities. Brands reach hundreds of communities and millions of members through admin‑approved placements, with per‑community tracking and reporting. Community admins keep 90% of delivery spend, while brands benefit from targeted outreach across WhatsApp, Telegram, Discord and Slack.
image: https://torchlyhq.com/opengraph-image?9d96784560b186f7
layout: provider
modified: '2026-11-26'
name: Torchly
nav: Providers
network: true
overview: 'Torchly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Community, Messaging, Advertising, and Software-as-a-Service.


  Torchly''s developer surface includes getting-started guide, support, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: Torchly Plans Pricing
  plan_count: 2
  slug: torchlyhq-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 17.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.46
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Torchly Domain Security
  slug: torchlyhq-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: torchlyhq-com
tags:
- Marketing
- Community
- Messaging
- Advertising
- Software-as-a-Service
- B2B
website: https://torchlyhq.com/
---

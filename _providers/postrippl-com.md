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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/postrippl-com/plans/postrippl-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postrippl-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/postrippl-com/llms/postrippl-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postrippl-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/postrippl-com/well-known/postrippl-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postrippl-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/postrippl-com/hosts/postrippl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postrippl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/postrippl-com/vendors/postrippl-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postrippl-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/postrippl-com/security/postrippl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postrippl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postrippl.com/
- group: docs
  title: ''
  type: Documentation
  url: https://postrippl.com/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://postrippl.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://postrippl.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postrippl.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postrippl.com/tos
- group: start
  title: ''
  type: SignUp
  url: https://postrippl.com/signup
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://postrippl.com/api/mcp
  - status: 200
    url: https://postrippl.com/
  reason: partner-login
  state: gated
created: '2026-11-21'
description: Postrippl is a social media scheduling platform that integrates with AI agents such as Claude, ChatGPT, Grok Bot, OpenClaw, and Cursor. It allows users to draft, schedule, and manage posts across ten major platforms including Instagram, YouTube, Facebook, Pinterest, Threads, X, TikTok, LinkedIn, Bluesky, and Discord. The service offers a free 7‑day trial, tiered pricing plans, and OAuth‑based account connections, enabling AI‑driven content creation and automated posting without exposing user passwords.
image: https://postrippl.com/opengraph-image.png?opengraph-image.1ogbv53wc6x18.png
layout: provider
modified: '2026-11-21'
name: Postrippl
nav: Providers
network: true
overview: 'Postrippl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Scheduling, AI Integration, Marketing, and Automation.


  Postrippl''s developer surface includes documentation, pricing, engineering blog, signup flow, and 9 more developer resources.'
plans:
- name: Postrippl Plans Pricing
  plan_count: 3
  slug: postrippl-com-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 21.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: derived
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
- kind: domain-security
  name: Postrippl Domain Security
  slug: postrippl-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postrippl-com
tags:
- Social Media
- Scheduling
- AI Integration
- Marketing
- Automation
website: https://postrippl.com/
---

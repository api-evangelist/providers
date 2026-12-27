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
- description: Remote Media Control Protocol (MCP) server for scheduling posts, documented at the MCP page.
  name: Smart Post Studio MCP
  slug: smart-post-studio-mcp
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/smartpoststudio/plans/smartpoststudio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartpoststudio-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/smartpoststudio/llms/smartpoststudio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartpoststudio-llms.txt
- group: agent
  href: https://artifacts.apis.io/smartpoststudio/well-known/smartpoststudio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartpoststudio-well-known.yml
- group: other
  href: https://artifacts.apis.io/smartpoststudio/hosts/smartpoststudio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smartpoststudio-hosts.yml
- group: other
  href: https://artifacts.apis.io/smartpoststudio/vendors/smartpoststudio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smartpoststudio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/smartpoststudio/security/smartpoststudio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartpoststudio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smartpoststudio.com
- group: docs
  title: ''
  type: Documentation
  url: https://smartpoststudio.com/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://smartpoststudio.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://smartpoststudio.com/blog
- group: operate
  title: ''
  type: Support
  url: https://smartpoststudio.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terms.smartpoststudio.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.smartpoststudio.com
- group: start
  title: ''
  type: SignUp
  url: https://smartpoststudio.com/start
- group: commercial
  title: ''
  type: Pricing
  url: https://smartpoststudio.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://smartpoststudio.com/blog
- group: operate
  title: ''
  type: Support
  url: https://smartpoststudio.com/faq
coverage:
  checked: '2026-11-08'
  detail: Provider documents an MCP endpoint but no machine‑readable API spec is publicly available.
  evidence:
  - status: 200
    url: https://smartpoststudio.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Smart Post Studio is a social media scheduling platform that lets users publish posts across eight major platforms—including Instagram, Threads, TikTok, X, Facebook, YouTube, LinkedIn, and Fanvue—from a single interface. It offers a remote MCP (Media Control Protocol) server that AI assistants can connect to for automated content creation and scheduling. Plans start at $8 per month with a free tier, and the service includes optional desktop apps for high‑resolution media handling. The platform emphasizes AI‑generated captions, hashtags, and multi‑language support, targeting both individual creators and agencies.
image: https://smartpoststudio.com/favicon.ico
layout: provider
modified: '2026-11-08'
name: Smart Post Studio
nav: Providers
network: true
overview: 'Smart Post Studio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Scheduling, Artificial Intelligence, Automation, and Multiplatform.


  Smart Post Studio''s developer surface includes documentation, pricing, engineering blog, support, signup flow, and 12 more developer resources.'
plans:
- name: Smart Post Studio Plans Pricing
  plan_count: 5
  slug: smartpoststudio-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 18.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Smart Post Studio Domain Security
  slug: smartpoststudio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smartpoststudio
tags:
- Social Media
- Scheduling
- Artificial Intelligence
- Automation
- Multiplatform
website: https://smartpoststudio.com
---

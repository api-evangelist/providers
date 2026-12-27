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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/postdashpro-com/llms/postdashpro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postdashpro-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/postdashpro-com/well-known/postdashpro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postdashpro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/postdashpro-com/hosts/postdashpro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postdashpro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/postdashpro-com/vendors/postdashpro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postdashpro-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/postdashpro-com/security/postdashpro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postdashpro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postdashpro.com/
- group: docs
  title: ''
  type: APIReference
  url: https://postdashpro.com/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://postdashpro.com/signup
- group: operate
  title: ''
  type: Support
  url: https://postdashpro.com/contact
- group: company
  title: ''
  type: Blog
  url: https://postdashpro.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://postdashpro.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postdashpro.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postdashpro.com/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/postdashpro/workspace
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found despite public documentation.
  evidence:
  - status: error
    url: https://api.postdashpro.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PostDashPro is an AI‑assisted social media scheduler that enables creators and teams to compose a single post and automatically publish it across twelve major networks—including X (Twitter), LinkedIn, Instagram, Facebook, TikTok, YouTube, Threads, Pinterest, Bluesky, Telegram, Discord, and Mastodon. The platform offers pixel‑perfect live previews, AI‑driven caption suggestions, multi‑account management, and a unified visual calendar. It operates on a lifetime‑deal pricing model with a 14‑day free trial and a 60‑day money‑back guarantee, positioning itself as a comprehensive, no‑subscription solution for modern social media management.
image: https://postdashpro.com/opengraph.jpg?v=3
layout: provider
modified: '2026-11-21'
name: PostDashPro
nav: Providers
network: true
overview: 'PostDashPro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Artificial Intelligence, Scheduler, Marketing, and Automation.


  PostDashPro''s developer surface includes API reference, getting-started guide, support, engineering blog, pricing, and 9 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PostDashPro Domain Security
  slug: postdashpro-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postdashpro-com
tags:
- Social Media
- Artificial Intelligence
- Scheduler
- Marketing
- Automation
website: https://postdashpro.com/
---

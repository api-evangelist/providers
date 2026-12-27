---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
- description: Public API documentation listed under Guides, but no machine‑readable contract was found.
  name: Rove Dating API
  slug: rove-dating-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/rovedating-com/plans/rovedating-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rovedating-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rovedating-com/llms/rovedating-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rovedating-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rovedating-com/well-known/rovedating-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rovedating-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rovedating-com/hosts/rovedating-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rovedating-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rovedating-com/vendors/rovedating-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rovedating-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rovedating.com/legal/terms-of-services
- group: operate
  title: ''
  type: Support
  url: https://rovedating.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rovedating.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://rovedating.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://rovedating.com/guides
- group: company
  title: ''
  type: Blog
  url: https://rovedating.com/blog
- group: auth
  href: https://artifacts.apis.io/rovedating-com/security/rovedating-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rovedating-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rovedating.com/
coverage:
  checked: '2026-11-23'
  detail: Guides page lists API docs but no OpenAPI, AsyncAPI, GraphQL, or gRPC spec is publicly available.
  evidence:
  - status: 200
    url: https://rovedating.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Rove Dating is a plan‑first dating app that moves users from interest to real‑world dates. Launched in 2024, the service lets men post specific date plans and women browse nearby options, emphasizing intentional, offline connections. Features include $1/week pricing, Apple ID verification, safety tools, and a social feed of curated date ideas. The app is available on iOS via the App Store and aims to foster serious relationships beyond casual swiping.
image: https://rovedating.com/og-image-home.jpg?v=2
layout: provider
modified: '2026-11-23'
name: Rove Dating
nav: Providers
network: true
overview: 'Rove Dating is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Dating, Mobile App, Social, Intentional Dating, and iOS.


  Rove Dating''s developer surface includes support, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Rove Dating Plans Pricing
  plan_count: 1
  slug: rovedating-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.52
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 16.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rove Dating Domain Security
  slug: rovedating-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rovedating-com
tags:
- Dating
- Mobile App
- Social
- Intentional Dating
- iOS
website: https://rovedating.com/
---

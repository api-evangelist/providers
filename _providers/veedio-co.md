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
    auth_clarity: false
    cli: three_quarters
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for Veedio video generation platform
  name: Veedio Public API
  slug: veedio-public-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/veedio-co/plans/veedio-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veedio-co-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/veedio-co/cli/veedio-co-cli.yml
  title: ''
  type: CLI
  url: cli/veedio-co-cli.yml
- group: agent
  href: https://artifacts.apis.io/veedio-co/llms/veedio-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veedio-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/veedio-co/well-known/veedio-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veedio-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/veedio-co/hosts/veedio-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veedio-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/veedio-co/vendors/veedio-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veedio-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veedio.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veedio.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.veedio.co/pricing
- group: start
  title: ''
  type: Login
  url: https://www.veedio.co/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.veedio.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.veedio.co/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.veedio.co/tools/employee-onboarding-video-maker
- group: auth
  href: https://artifacts.apis.io/veedio-co/security/veedio-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veedio-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veedio.co/
coverage:
  checked: '2026-11-27'
  detail: API reference page is HTML without a machine‑readable OpenAPI spec
  evidence:
  - status: 200
    url: https://www.veedio.co/docs/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Veedio provides an AI-powered short‑form video generation platform that creates, edits, and automatically publishes vertical videos for TikTok, Instagram Reels, and YouTube Shorts. Users input prompts, scripts, or ideas, and Veedio’s AI produces captioned videos, voice‑overs, and stylized content, offering tools for various niches such as product demos, ads, and storytelling.
image: https://www.veedio.co/opengraph-image?4ed2602811240897
layout: provider
modified: '2026-11-27'
name: Veedio
nav: Providers
network: true
overview: 'Veedio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Video Generation, Short-Form Video, Social Media Publishing, Content Creation, and Creator Tools.


  Veedio''s developer surface includes CLI, pricing, documentation, API reference, getting-started guide, and 10 more developer resources.'
plans:
- name: Veedio Plans Pricing
  plan_count: 3
  slug: veedio-co-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 26.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Veedio Domain Security
  slug: veedio-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: veedio-co
tags:
- AI Video Generation
- Short-Form Video
- Social Media Publishing
- Content Creation
- Creator Tools
website: https://veedio.co/
---

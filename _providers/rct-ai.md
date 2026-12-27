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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/rct-ai/hosts/rct-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rct-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rct-ai/vendors/rct-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rct-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rct-ai/security/rct-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rct-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rct.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.rct.ai/en-us/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rct.ai/en-us/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rct-ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/rct_ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC4oB-sPbNuatqjBgex3WKtA
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rct.ai/en-us/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: rct AI's rendered site (www.rct.ai) offers only Home, Chaos Box, About, Blog, a Contact Us form and a privacy policy; Chaos Box is sold to game studios through that form, with no developer docs host, SDK, public contract or package registry entry, and its GitHub org holds only forks and research code.
  evidence:
  - status: 200
    url: https://www.rct.ai/en-us/chaos-box
  - status: 200
    url: https://www.rct.ai/en-us/contact-us
  - status: 200
    url: https://github.com/rct-ai
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: rct AI (RCT Studio Inc.) is a Y Combinator Winter 2019 alumnus based in Beijing and Los Angeles that provides AI solutions to the game industry. Its Chaos Box engine uses deep reinforcement learning to analyze real-time player input and dynamically generate NPC responses and storylines, alongside the Morpheus motion-prediction generation system. It publishes no public developer program or API documentation.
layout: provider
modified: '2026-12-23'
name: rct AI
nav: Providers
network: true
overview: 'rct AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Web3, NFT, Virtual Beings, and Decentralized AI.


  rct AI''s developer surface includes engineering blog, YouTube channel, and 8 more developer resources.'
plans:
- name: rct AI Plans Pricing
  plan_count: 0
  slug: rct-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: rct AI Rate Limits
  slug: rct-ai-rate-limits
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: rct AI Domain Security
  slug: rct-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rct-ai
tags:
- Gaming
- Web3
- NFT
- Virtual Beings
- Decentralized AI
website: https://www.rct.ai/
---

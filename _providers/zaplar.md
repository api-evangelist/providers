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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/zaplar/hosts/zaplar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zaplar-hosts.yml
- group: auth
  href: https://artifacts.apis.io/zaplar/security/zaplar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zaplar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zaplar.com
- group: company
  title: ''
  type: Blog
  url: https://zaplar.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://zaplar.com/press
- group: operate
  title: ''
  type: Support
  url: https://zaplar.com/legal/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zaplar.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zaplar.com/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://zaplar.com/legal/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://zaplar.com/legal/eu-ai-act
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zaplar/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@zaplarinc
- group: other
  title: ''
  type: X
  url: https://x.com/ZaplarInc
coverage:
  checked: '2026-12-24'
  detail: Zaplar's Framer-built site (home, services, compare, resources and legal pages, plus its sitemap) offers only "Book a demo" and names no API, developer docs, SDK or integration partner; /docs, /pricing and /llms.txt return 404 and its GitHub org Zaplar has no public repos.
  evidence:
  - status: 200
    url: https://zaplar.com
  - status: 404
    url: https://zaplar.com/docs
  - status: 404
    url: https://zaplar.com/pricing
  - status: 404
    url: https://zaplar.com/llms.txt
  - status: 200
    url: https://zaplar.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Zaplar is a Stockholm-based, Y Combinator-backed (Summer 2026) startup building an AI-native, agentic operating system for hotels that replaces the property management system (PMS), point of sale, guest messaging inbox, booking engine, revenue management and guest intelligence tools with one unified system whose agents plan and complete operational work for staff to review and approve. Zaplar, Inc. publishes no public developer API, documentation or SDKs; its site offers demos only.
image: https://framerusercontent.com/assets/gctsZcPOVVJy5KMj4Akck4TnJk.jpg
layout: provider
modified: '2026-12-24'
name: Zaplar
nav: Providers
network: true
overview: 'Zaplar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hotel Management, Property Management, Point-of-Sale, Booking Engine, and Guest Intelligence.


  Zaplar''s developer surface includes engineering blog, support, YouTube channel, and 10 more developer resources.'
plans:
- name: Zaplar Plans Pricing
  plan_count: 0
  slug: zaplar-plans-pricing
random_paper: 10
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.53
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zaplar Domain Security
  slug: zaplar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zaplar
tags:
- Hotel Management
- Property Management
- Point-of-Sale
- Booking Engine
- Guest Intelligence
- Revenue Management
- AI Software
website: https://zaplar.com
---

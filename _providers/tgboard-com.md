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
    consent_identity: signal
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
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TGBoard provides a public catalog of Telegram channels, groups, bots, mini‑apps and sticker packs via a web interface, but no public machine‑readable API contract was found.
  name: TGBoard API
  slug: tgboard-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tgboard-com/llms/tgboard-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tgboard-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tgboard-com/well-known/tgboard-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tgboard-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tgboard-com/hosts/tgboard-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tgboard-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tgboard-com/vendors/tgboard-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tgboard-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://tgboard.com/en/tags/news
- group: auth
  href: https://artifacts.apis.io/tgboard-com/security/tgboard-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tgboard-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tgboard.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tgboard.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tgboard.com/en/privacy
- group: operate
  title: ''
  type: Contact
  url: https://tgboard.com/en/contact
- group: company
  title: ''
  type: About
  url: https://tgboard.com/en/about
coverage:
  checked: '2026-11-25'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other contract was discovered despite documentation pages.
  evidence:
  - status: 200
    url: https://tgboard.com/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: TGBoard is a public catalog of Telegram channels, groups, bots, mini‑apps and sticker packs. It aggregates over 200,000 listings, providing multilingual pages with resource details, subscriber counts, categories, and a 0‑100 quality score. The platform is not affiliated with Telegram and allows users to submit resources via a web form or a Telegram bot, with AI‑assisted moderation and periodic re‑checks to keep data fresh.
image: https://tgboard.com/android-chrome-512x512.png
layout: provider
modified: '2026-11-25'
name: TGBoard
nav: Providers
network: true
overview: TGBoard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Telegram, Catalog, Channels, Bots, and Mini Apps.
random_paper: 23
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 76.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TGBoard Domain Security
  slug: tgboard-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tgboard-com
tags:
- Telegram
- Catalog
- Channels
- Bots
- Mini Apps
- Sticker Packs
website: https://tgboard.com/
---

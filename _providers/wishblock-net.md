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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Wishblock provides free, ad‑free Minecraft Java Edition server hosting powered by AI.
  name: Wishblock API
  slug: wishblock-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/wishblock-net/hosts/wishblock-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wishblock-net-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wishblock-net/security/wishblock-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wishblock-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wishblock.net/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wishblock.net/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wishblock.net/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wishblock.net/terms
- group: operate
  title: ''
  type: Support
  url: https://www.wishblock.net/help
created: '2026-11-28'
description: Wishblock provides free, ad‑free Minecraft Java Edition server hosting powered by AI. Users can create a custom server name, receive a unique sub‑domain (e.g., friday‑night.wishblock.net), and manage plugins, mods, and game rules through an intuitive web or iPhone app. The platform runs on demand, sleeping when no players are online and waking instantly when someone joins. It also offers AI‑assisted plugin generation, backup hourly, and full control without any port forwarding or downloads.
image: https://www.wishblock.net/og.png
layout: provider
modified: '2026-11-28'
name: Wishblock
nav: Providers
network: true
overview: 'Wishblock is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Minecraft hosting, Server hosting, and Free Hosting.


  Wishblock''s developer surface includes documentation, support, and 5 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wishblock Domain Security
  slug: wishblock-net-domain-security
  summary_line: DMARC
slug: wishblock-net
tags:
- Minecraft hosting
- Server hosting
- Free Hosting
website: https://wishblock.net/
---

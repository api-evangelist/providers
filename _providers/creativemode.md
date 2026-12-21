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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/creativemode/security/creativemode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creativemode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://creativemode.net
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI or other machine‑readable contract could be retrieved; only HTML docs are available.
  evidence:
  - status: 401
    url: https://api.creativemode.net/openapi.json
  - status: 401
    url: https://api.creativemode.net/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: CreativeMode enables users to create Minecraft mods without any coding experience. Through a web-based platform, creators can design items, tools, weapons, and even vehicles using an intuitive visual editor, share their mods, and join a community of modders. The service offers free starter mods, a Discord community, and a marketplace for creators to showcase and distribute their creations, supporting both Java and Bedrock editions of Minecraft.
layout: provider
modified: '2026-12-14'
name: CreativeMode
nav: Providers
network: true
overview: CreativeMode is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Minecraft, Modding, No-Code, and Community.
random_paper: 32
score:
  band: minimal
  composite: 2.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.12
  coverage:
    artifact_dirs: 3
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: CreativeMode Domain Security
  slug: creativemode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: creativemode
tags:
- Company
- Minecraft
- Modding
- No-Code
- Community
website: https://creativemode.net
---

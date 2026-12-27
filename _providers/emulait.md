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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Emulait, discovered at https://emulait.com/api/graphql
  name: Emulait GraphQL API
  slug: emulait-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/emulait/llms/emulait-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emulait-llms.txt
- group: agent
  href: https://artifacts.apis.io/emulait/well-known/emulait-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emulait-well-known.yml
- group: other
  href: https://artifacts.apis.io/emulait/hosts/emulait-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emulait-hosts.yml
- group: other
  href: https://artifacts.apis.io/emulait/vendors/emulait-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emulait-vendors.yml
- group: auth
  href: https://artifacts.apis.io/emulait/security/emulait-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emulait-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emulait.com
created: '2026-12-01'
description: Emulait designs and sells biomimetic baby bottles that emulate the natural breastfeeding experience. The company’s mission is to support families by providing a bottle that feels and functions like a breast, reducing colic and easing the transition between breast and bottle. Founded by Shilo Ben Zeev, Emulait combines med‑tech expertise with innovative design to create products in multiple skin‑tone colors and flow‑control features, aiming to improve infant oral development and parental convenience.
image: http://emulait.com/cdn/shop/files/Emulait-Social-Image.png?v=1710365183
layout: provider
modified: '2026-12-01'
name: Emulait
nav: Providers
network: true
overview: Emulait is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Baby Bottles, Pacifiers, and Feeding Accessories.
random_paper: 33
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 4.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emulait Domain Security
  slug: emulait-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emulait
tags:
- Baby Bottles
- Pacifiers
- Feeding Accessories
website: https://emulait.com
---

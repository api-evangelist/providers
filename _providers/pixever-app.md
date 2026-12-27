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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable tool list for Pixever providing info, media list, upload link, and interaction tools.
  name: Pixever MCP
  slug: pixever-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/pixever-app/llms/pixever-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixever-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/pixever-app/well-known/pixever-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pixever-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/pixever-app/hosts/pixever-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixever-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/pixever-app/vendors/pixever-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixever-app-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://pixever.app/pricing
- group: auth
  href: https://artifacts.apis.io/pixever-app/security/pixever-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixever-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pixever.app/
created: '2026-11-21'
description: Pixever is a free multimedia application that lets users create shared photo albums called Pixevers. Guests upload photos from their phones, and each upload increases the album capacity up to 333 photos. The service emphasizes privacy, never deletes user photos, and offers a multilingual interface (Spanish, English, Portuguese, French‑Canadian). It is hosted at https://pixever.app/ and provides a playful, community‑driven photo sharing experience.
image: https://staging.pixever.app/og/og-pixever-card.png
layout: provider
modified: '2026-11-21'
name: Pixever
nav: Providers
network: true
overview: 'Pixever is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Photo Sharing, Multimedia, Free App, Community, and Privacy.


  Pixever''s developer surface includes pricing and 6 more developer resources.'
plans:
- name: Pixever Plans Pricing
  plan_count: 0
  slug: pixever-app-plans-pricing
random_paper: 17
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 9.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pixever Domain Security
  slug: pixever-app-domain-security
  summary_line: TLSv1.3
slug: pixever-app
tags:
- Photo Sharing
- Multimedia
- Free App
- Community
- Privacy
website: https://pixever.app/
---

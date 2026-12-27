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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/playable-worlds/hosts/playable-worlds-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/playable-worlds-hosts.yml
- group: other
  href: https://artifacts.apis.io/playable-worlds/vendors/playable-worlds-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/playable-worlds-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.playableworlds.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.playableworlds.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.playableworlds.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.playableworlds.com/team/
- group: auth
  href: https://artifacts.apis.io/playable-worlds/security/playable-worlds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playable-worlds-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.playableworlds.com
coverage:
  checked: '2026-12-19'
  detail: No public API documentation or machine-readable contract was found on the provider's hosts.
  evidence:
  - status: no-response
    url: https://api.playableworlds.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-19'
description: Playable Worlds is a developer of immersive, location-based gaming experiences that blend real-world environments with interactive digital content. Their platform enables creators to design, deploy, and manage games that leverage GPS, AR, and social features, targeting both consumer entertainment and branded experiences. The company focuses on providing robust APIs for game state management, player analytics, and real-time event handling, supporting integration with mobile apps and third‑party services. Through partnerships with venues and brands, Playable Worlds aims to expand the reach of interactive storytelling and location‑aware gameplay.
image: https://www.playableworlds.com/wp-content/uploads/Social_Share_Background_Image.jpg
layout: provider
modified: '2026-12-19'
name: Playable Worlds
nav: Providers
network: true
overview: Playable Worlds is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Location-based, Augmented Reality, and Immersive.
random_paper: 34
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 7.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: unknown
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
  name: Playable Worlds Domain Security
  slug: playable-worlds-domain-security
  summary_line: TLSv1.3 · DMARC
slug: playable-worlds
tags:
- Gaming
- Location-based
- Augmented Reality
- Immersive
website: https://www.playableworlds.com
---

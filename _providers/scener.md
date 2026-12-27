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
  href: https://artifacts.apis.io/scener/hosts/scener-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scener-hosts.yml
- group: other
  href: https://artifacts.apis.io/scener/vendors/scener-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scener-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scener.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.scener.com/help
- group: auth
  href: https://artifacts.apis.io/scener/security/scener-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scener-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scener.com
coverage:
  checked: '2026-12-24'
  detail: OpenAPI spec endpoint https://api.scener.com/openapi.json returned 404, and no documentation host was identified.
  evidence:
  - status: 404
    url: https://api.scener.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Scener is a platform that lets users watch Netflix, Hulu, and other streaming services together with friends in real-time, synchronizing playback and providing video chat. The service offers a shared viewing experience, enabling groups to chat, react, and interact while watching movies, TV shows, or live events. Scener integrates with popular streaming providers and supports co-watching across devices, aiming to make remote social viewing seamless and engaging for users worldwide.
image: https://media.scener.com/website/og-image-laptop.jpg
layout: provider
modified: '2026-12-21'
name: Scener
nav: Providers
network: true
overview: 'Scener is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Streaming, Social, Video Chat, CO Watching, and Entertainment.


  Scener''s developer surface includes support and 5 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.08
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scener Domain Security
  slug: scener-domain-security
  summary_line: TLSv1.3 · HSTS
slug: scener
tags:
- Streaming
- Social
- Video Chat
- CO Watching
- Entertainment
website: https://scener.com
---

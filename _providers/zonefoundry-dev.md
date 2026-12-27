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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/zonefoundry-dev/llms/zonefoundry-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zonefoundry-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/zonefoundry-dev/well-known/zonefoundry-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zonefoundry-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/zonefoundry-dev/hosts/zonefoundry-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zonefoundry-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/zonefoundry-dev/vendors/zonefoundry-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zonefoundry-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zonefoundry.dev/status
- group: start
  title: ''
  type: GettingStarted
  url: https://zonefoundry.dev/guides/getting-started/
- group: auth
  href: https://artifacts.apis.io/zonefoundry-dev/security/zonefoundry-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zonefoundry-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zonefoundry.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://zonefoundry.dev/guides/
- group: operate
  title: ''
  type: Support
  url: https://zonefoundry.dev/support.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zonefoundry.dev/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zonefoundry.dev/terms.html
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.zonefoundry.dev/openapi.json
  - status: 404
    url: https://api.zonefoundry.dev/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: ZoneFoundry is an iOS application that enhances Sonos home audio systems with voice assistant capabilities, cross‑service music search, automatic playback restoration after announcements, and Apple Home scene integration. Built and operated by independent developer Sam (YongKun Shi), it adds features not present in the official Sonos app, supporting multiple languages and popular music services like Spotify, Apple Music, QQ Music, and NetEase Cloud Music.
image: https://zonefoundry.dev/og-image.png
layout: provider
modified: '2026-11-29'
name: ZoneFoundry
nav: Providers
network: true
overview: 'ZoneFoundry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Audio, iOS, Sonos, Voice Assistant, and Music.


  ZoneFoundry''s developer surface includes getting-started guide, documentation, support, and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.77
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZoneFoundry Domain Security
  slug: zonefoundry-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zonefoundry-dev
tags:
- Audio
- iOS
- Sonos
- Voice Assistant
- Music
website: https://zonefoundry.dev/
---

---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RTMP multistream relay service providing overlay generation and stream relay.
  name: Sleipnir TV API
  slug: sleipnir-tv-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sleipnir-tv/plans/sleipnir-tv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sleipnir-tv-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sleipnir-tv/changelog/sleipnir-tv-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sleipnir-tv-changelog.yml
- group: auth
  href: https://artifacts.apis.io/sleipnir-tv/security/sleipnir-tv-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sleipnir-tv-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sleipnir-tv/conformance/sleipnir-tv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sleipnir-tv-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sleipnir-tv/llms/sleipnir-tv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sleipnir-tv-llms.txt
- group: auth
  href: https://artifacts.apis.io/sleipnir-tv/well-known/sleipnir-tv-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sleipnir-tv-security.txt
- group: agent
  href: https://artifacts.apis.io/sleipnir-tv/well-known/sleipnir-tv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sleipnir-tv-well-known.yml
- group: other
  href: https://artifacts.apis.io/sleipnir-tv/hosts/sleipnir-tv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sleipnir-tv-hosts.yml
- group: other
  href: https://artifacts.apis.io/sleipnir-tv/vendors/sleipnir-tv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sleipnir-tv-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sleipnir.tv/terms
- group: start
  title: ''
  type: SignUp
  url: https://sleipnir.tv/signup?ref=pricing-free
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sleipnir.tv/privacy
- group: other
  title: ''
  type: Leadership
  url: https://sleipnir.tv/team/hola
- group: operate
  title: ''
  type: ChangeLog
  url: https://sleipnir.tv/changelog
- group: auth
  href: https://artifacts.apis.io/sleipnir-tv/security/sleipnir-tv-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sleipnir-tv-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sleipnir-tv/security/sleipnir-tv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sleipnir-tv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sleipnir.tv/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://sleipnir.tv/openapi.json
  - status: 404
    url: https://api.sleipnir.tv/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Sleipnir provides an RTMP multistream relay service that enables live streamers to broadcast to multiple platforms simultaneously without re‑encoding. Users can stream from a browser‑based encoder, OBS, or any RTMP source, and the service forwards the stream to up to eight destinations such as Twitch, YouTube, and Kick. The platform offers free tier features, paid plans with more destinations, higher bitrate, and AI‑assisted tools, all without requiring installation or card details.
image: https://sleipnir.tv/static/sleipnir-card.jpg
layout: provider
modified: '2026-11-24'
name: Sleipnir
nav: Providers
network: true
overview: 'Sleipnir is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Streaming, Video, Multistream, RTMP, and Software-as-a-Service.


  Sleipnir''s developer surface includes changelog, signup flow, and 15 more developer resources.'
plans:
- name: Sleipnir Plans Pricing
  plan_count: 3
  slug: sleipnir-tv-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 23.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 76.8
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sleipnir Domain Security
  slug: sleipnir-tv-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Sleipnir Vulnerability Disclosure
  slug: sleipnir-tv-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sleipnir-tv
tags:
- Streaming
- Video
- Multistream
- RTMP
- Software-as-a-Service
website: https://sleipnir.tv/
---

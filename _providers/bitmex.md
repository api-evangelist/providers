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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real-Time Cryptocurrency derivatives trading platform based in Hong Kong
  name: Bitmex
  slug: bitmex
artifact_total: 5
asyncapis:
- description: AsyncAPI 2.6 specification for the BitMEX public Realtime WebSocket API. BitMEX exposes a single WebSocket endpoint at `wss://ws.bitmex.com/realtime`. Clients subscribe to one or more topics ("tables"
  name: BitMEX Realtime WebSocket API
  slug: bitmex-asyncapi
common:
- group: auth
  href: https://artifacts.apis.io/bitmex/security/bitmex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bitmex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bitmex/security/bitmex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitmex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bitmex.com/app/apiOverview
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://www.bitmex.com/feed
created: '2026-05-28'
description: Real-Time Cryptocurrency derivatives trading platform based in Hong Kong
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitmex.png
layout: provider
modified: '2026-05-29'
name: Bitmex
nav: Providers
network: true
overview: 'Bitmex is listed with 1 API on the [APIs.io](https://apis.io/) network: Bitmex. Tagged areas include Cryptocurrency, Public APIs, and Real-Time.


  The Bitmex catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bitmex''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 37
  extends:
  - spectral:asyncapi
  name: Bitmex — asyncapi rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 7
  slug: bitmex-asyncapi-spectral-rules
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 20.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 26.5
    catalog_earned_first_party: 0.0
    catalog_gap: 88.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 43.8
    developer_ergonomics: 11.6
    discoverability: 39.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 20.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitmex/bitmex-2026-06-20T173314.png
security:
- kind: domain-security
  name: Bitmex Domain Security
  slug: bitmex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bitmex Vulnerability Disclosure
  slug: bitmex-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: bitmex
tags:
- Cryptocurrency
- Public APIs
- Real-Time
website: https://www.bitmex.com/app/apiOverview
---

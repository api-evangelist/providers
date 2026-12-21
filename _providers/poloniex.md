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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.7
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: US based digital asset exchange
  name: Poloniex
  slug: poloniex
artifact_total: 4
asyncapis:
- description: AsyncAPI 2.6 description of the Poloniex public, private (spot) and futures (v3) WebSocket interfaces. All channels and message field names are derived from Poloniex's official Java and Python SDKs pu
  name: Poloniex WebSocket API
  slug: poloniex-asyncapi
common:
- group: company
  title: ''
  type: Blog
  url: https://api-docs.poloniex.com/blog/
- group: auth
  href: https://artifacts.apis.io/poloniex/security/poloniex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poloniex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docs.poloniex.com
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: US based digital asset exchange
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/poloniex.png
layout: provider
modified: '2026-10-06'
name: Poloniex
nav: Providers
network: true
overview: 'Poloniex is listed with 1 API on the [APIs.io](https://apis.io/) network: Poloniex. Tagged areas include Cryptocurrency, Public APIs, and Real-Time.


  The Poloniex catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Poloniex''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Poloniex — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: poloniex-asyncapi-spectral-rules
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 16.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 26.5
    catalog_earned_first_party: 0.0
    catalog_gap: 88.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 43.8
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/poloniex/poloniex-2026-06-20T191855.png
security:
- kind: domain-security
  name: Poloniex Domain Security
  slug: poloniex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: poloniex
tags:
- Cryptocurrency
- Public APIs
- Real-Time
website: https://docs.poloniex.com
---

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
- group: auth
  href: https://artifacts.apis.io/edgeware/security/edgeware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgeware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agiletv.com/edgeware/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agilecontent.com
created: '2026-07-17'
description: 'Edgeware AB was a Swedish video-delivery technology company founded in 2004 and headquartered in Stockholm, known for its TV CDN, origin and media server, and streaming video-delivery products used by telecom operators and broadcasters to run OTT and IPTV services. Backed by Creandum, it listed on Nasdaq Stockholm in 2016 and was acquired by Agile Content (Agile Content S.A.) in 2020. The Edgeware brand has since been consolidated into AgileTV: edgeware.tv now redirects to agiletv.com/edgeware/, and its developer/technical documentation lives under docs.agilecontent.com (AgileTV Origin & Media Server, CDN Solutions, Subtitling). Edgeware no longer operates as an independent company or publishes an independent developer API surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/edgeware.png
layout: provider
modified: '2026-07-19'
name: Edgeware
nav: Providers
network: true
overview: 'Edgeware is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, CDN, Streaming, and Media.


  Edgeware''s developer surface includes documentation and 2 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.75
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 4.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edgeware/edgeware-2026-07-25T212838.png
security:
- kind: domain-security
  name: Edgeware Domain Security
  slug: edgeware-domain-security
  summary_line: TLSv1.3 · DMARC
slug: edgeware
tags:
- Company
- Video
- CDN
- Streaming
- Media
- Television
- IPTV
- OTT
- Sweden
website: https://agiletv.com/edgeware/
---

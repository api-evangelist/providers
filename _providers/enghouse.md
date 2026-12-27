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
- group: auth
  href: https://artifacts.apis.io/enghouse/security/enghouse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enghouse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enghouse.com
created: '2026-07-17'
description: 'Enghouse Systems Limited (TSX: ENGH) is a publicly traded Canadian enterprise software and services company headquartered in Markham, Ontario and founded in 1984. It builds mission-critical, communications-focused software delivered on-premise and via the cloud, organized into two segments: the Interactive Management Group (Enghouse Interactive — omnichannel contact centre, customer experience, IVR, video collaboration and AI-assisted agent tooling) and the Asset Management Group (Enghouse Networks — telecom OSS/BSS, media and broadcast, and network monitoring; plus transportation, public-safety and transit systems). The company grows largely through acquisition of specialized software brands.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enghouse.png
layout: provider
modified: '2026-07-19'
name: Enghouse
nav: Providers
network: true
overview: Enghouse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Contact Center, Customer Experience, and Telecommunications.
random_paper: 22
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 20.4
      score: 2.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enghouse/enghouse-2026-07-25T213349.png
security:
- kind: domain-security
  name: Enghouse Domain Security
  slug: enghouse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enghouse
tags:
- Company
- Software
- Contact Center
- Customer Experience
- Telecommunications
- Video Conferencing
- Networks
- Transportation
website: https://enghouse.com
---

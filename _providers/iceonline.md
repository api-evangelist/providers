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
- group: company
  title: ''
  type: Blog
  url: https://www.iceonline.cn/blog/
- group: auth
  href: https://artifacts.apis.io/iceonline/security/iceonline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iceonline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iceonline.cn/
created: '2026-07-17'
description: 'iceonline (冰场联盟) operates an enterprise-grade backend management platform for ice rinks in China, published at www.iceonline.cn as a login-gated single-page administrative console branded "冰场联盟 企业级后台管理系统" (Ice Rink Alliance Enterprise Management System). The company was surfaced as a portfolio company of Qiming Venture Partners and added to the API Evangelist network as a lead for enrichment. As of this enrichment pass the public surface is a private SPA with no discoverable API: no OpenAPI/Swagger, SDK, developer portal, changelog, or security.txt was found — every probed path (including /.well-known/*, /swagger.json, /openapi.json) returns the SPA shell rather than a real document. Only live domain-security posture (TLS/DNS) could be captured this round.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iceonline.png
layout: provider
modified: '2026-10-06'
name: iceonline
nav: Providers
network: true
overview: 'iceonline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ice Rink, Facility Management, Enterprise Software, and Sports and Recreation.


  iceonline''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.02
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.0
  provenance: null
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
screenshot: https://apis.io/screenshots/iceonline/iceonline-2026-07-25T222106.png
security:
- kind: domain-security
  name: iceonline Domain Security
  slug: iceonline-domain-security
  summary_line: no transport/DNS hardening detected
slug: iceonline
tags:
- Company
- Ice Rink
- Facility Management
- Enterprise Software
- Sports and Recreation
- Software-as-a-Service
- China
website: https://www.iceonline.cn/
---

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
  href: https://artifacts.apis.io/zwitterco/security/zwitterco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zwitterco-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://zwitterco.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://zwitterco.com/feed/
- group: company
  title: ''
  type: Website
  url: https://zwitterco.com
created: '2026-07-17'
description: ZwitterCo is an advanced water treatment company that manufactures filtration membranes based on zwitterionic chemistry, a surface science that makes membranes attract water rather than organic compounds and thereby resist the organic fouling that limits conventional membranes. Its product families target food and dairy processing (Evolution membranes for whey and milk concentration), industrial and municipal wastewater (Elevation membranes for landfill leachate, refinery streams, and produced water), and extreme high-fouling waste streams (Expedition superfiltration). ZwitterCo is a DCVC portfolio company. It sells physical membrane hardware and treatment systems through direct sales and does not currently publish any public developer portal, API, SDKs, or machine-readable interface; this profile is a company record in the API Evangelist network rather than an API producer.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zwitterco.png
layout: provider
modified: '2026-10-06'
name: Zwitterco
nav: Providers
network: true
overview: 'Zwitterco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water Treatment, Membranes, Filtration, and Cleantech.


  Zwitterco''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
  coverage:
    artifact_dirs: 5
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
  previous_composite: 3.3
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
screenshot: https://apis.io/screenshots/zwitterco/zwitterco-2026-09-02T171914.png
security:
- kind: domain-security
  name: Zwitterco Domain Security
  slug: zwitterco-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zwitterco
tags:
- Company
- Water Treatment
- Membranes
- Filtration
- Cleantech
- Industrial
- Wastewater
- Food and Dairy
website: https://zwitterco.com
---

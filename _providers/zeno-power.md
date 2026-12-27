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
  href: https://artifacts.apis.io/zeno-power/security/zeno-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeno-power-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zenopower.com
- group: company
  title: ''
  type: Blog
  url: https://www.zenopower.com/in-the-news
created: '2026-07-17'
description: Zeno Power is a deep-tech energy company developing radioisotope power systems (nuclear batteries) that convert the heat of radioisotope decay into reliable, long-duration electricity for extreme environments where conventional power sources fail. Its compact radioisotope Stirling generators target 1-100+ watts for use cases spanning NASA lunar surface missions (americium-241 fueled), seabed and maritime sensor infrastructure, and Department of Defense / U.S. Space Force applications (strontium-90 fueled). The company works with partners including NASA, the Pentagon, Westinghouse, and Orano, with commercial market delivery targeted for 2027. Backed by DCVC, Zeno Power was added to the API Evangelist network as a portfolio lead; enrichment found no public API, developer platform, SDKs, or technical documentation surface as of this pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zeno-power.png
layout: provider
modified: '2026-07-21'
name: Zeno Power
nav: Providers
network: true
overview: 'Zeno Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Nuclear, Radioisotope Power, and Aerospace.


  Zeno Power''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.72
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
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zeno-power/zeno-power-2026-10-11T195530.png
security:
- kind: domain-security
  name: Zeno Power Domain Security
  slug: zeno-power-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zeno-power
tags:
- Company
- Energy
- Nuclear
- Radioisotope Power
- Aerospace
- Defense
- Deep Tech
- Space
website: https://www.zenopower.com
---

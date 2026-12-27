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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to the R3PLICA digital replica catalog.
  name: R3PLICA API
  slug: r3plica-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/r3plica-space/llms/r3plica-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/r3plica-space-llms.txt
- group: agent
  href: https://artifacts.apis.io/r3plica-space/well-known/r3plica-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/r3plica-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/r3plica-space/hosts/r3plica-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/r3plica-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/r3plica-space/vendors/r3plica-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/r3plica-space-vendors.yml
- group: auth
  href: https://artifacts.apis.io/r3plica-space/security/r3plica-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/r3plica-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://r3plica.space/
- group: docs
  title: ''
  type: Documentation
  url: https://www.r3plica.space/mcp/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.r3plica.space/integrations/
- group: company
  title: ''
  type: About
  url: https://www.r3plica.space/about/
coverage:
  checked: '2026-11-22'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://docs.r3plica.space/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: R3PLICA provides a curated catalog of certified digital replicas of furniture, finishes, and materials from premium design brands. Their platform offers real technical data for assets, ready for integration with tools like Unreal Engine, SketchUp, and CAD workflows, enabling designers to access accurate, licensed digital twins for use in visualization, specification, and sales.
image: https://www.r3plica.space/img/R3_Website_Preview.jpg
layout: provider
modified: '2026-11-22'
name: R3PLICA
nav: Providers
network: true
overview: 'R3PLICA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Twin, Design, Catalog, and Assets.


  R3PLICA''s developer surface includes documentation and 8 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 10.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: R3PLICA Domain Security
  slug: r3plica-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: r3plica-space
tags:
- Company
- Digital Twin
- Design
- Catalog
- Assets
website: https://r3plica.space/
---

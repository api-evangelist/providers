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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://nothing.tech/
- group: operate
  title: ''
  type: Support
  url: https://nothing.tech/pages/support-centre
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nothing.tech/pages/privacy-policy
- group: auth
  href: https://artifacts.apis.io/nothing/security/nothing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nothing-domain-security.yml
- group: other
  href: https://artifacts.apis.io/nothing/privacy/nothing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nothing-privacy-policy.yml
created: '2026-07-17'
description: Nothing is a London-based consumer technology company designing smartphones (Phone series), wireless earbuds (Ear series), and other consumer hardware under the Nothing and CMF by Nothing brands, backed by EQT Ventures and GV. Surfaced as a portfolio-company lead in the API Evangelist network. An enrichment pass confirmed Nothing publishes a consumer web presence (support centre, community, careers, playground) but no public developer API, API documentation, developer portal, SDK, or webhook surface as of this pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nothing.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nothing.tech over HTTP.
  name: Nothing MCP Server
  slug: nothing
modified: '2026-07-20'
name: Nothing
nav: Providers
network: true
overview: 'Nothing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Technology Sector, Consumer Electronics, Smartphones, and Wearables.


  Nothing''s developer surface includes support and 4 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 8.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nothing/nothing-2026-08-07T185546.png
security:
- kind: domain-security
  name: Nothing Domain Security
  slug: nothing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nothing
tags:
- Company
- Consumer Technology Sector
- Consumer Electronics
- Smartphones
- Wearables
- Consumer Hardware
website: https://nothing.tech/
---

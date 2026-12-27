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
  href: https://artifacts.apis.io/icehouseventures/well-known/icehouseventures-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/icehouseventures-portal-security.txt
- group: agent
  href: https://artifacts.apis.io/icehouseventures/well-known/icehouseventures-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/icehouseventures-well-known.yml
- group: operate
  title: ''
  type: Support
  url: https://help.icehouseventures.co.nz/knowledge
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.icehouseventures.co.nz/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.icehouseventures.co.nz
- group: company
  title: ''
  type: Blog
  url: https://www.icehouseventures.co.nz/blog
- group: other
  href: https://artifacts.apis.io/icehouseventures/hosts/icehouseventures-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/icehouseventures-hosts.yml
- group: other
  href: https://artifacts.apis.io/icehouseventures/vendors/icehouseventures-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/icehouseventures-vendors.yml
- group: auth
  href: https://artifacts.apis.io/icehouseventures/security/icehouseventures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icehouseventures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.icehouseventures.co.nz
coverage:
  checked: '2026-12-23'
  detail: Developer portal https://portal.icehouseventures.co.nz returns HTML login pages with no OpenAPI/Swagger spec accessible
  evidence:
  - status: 200
    url: https://portal.icehouseventures.co.nz
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: 'Icehouseventures is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://cdn.prod.website-files.com/6152248936a80f8e7d189f77/6aa22e47fd646becb7655bc3_Vessev_taupo_1.jpg
layout: provider
modified: '2026-12-03'
name: Icehouseventures
nav: Providers
network: true
overview: 'Icehouseventures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Venture Capital, Investment, Technology, and New Zealand.


  Icehouseventures'' developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 10.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.77
  coverage:
    artifact_dirs: 6
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 41.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icehouseventures/icehouseventures-2026-12-08T215801.png
security:
- kind: domain-security
  name: Icehouseventures Domain Security
  slug: icehouseventures-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: icehouseventures
tags:
- Venture Capital
- Investment
- Technology
- New Zealand
website: https://www.icehouseventures.co.nz
---

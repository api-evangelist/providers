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
  href: https://artifacts.apis.io/thasosgroup/well-known/thasosgroup-retailstat-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thasosgroup-retailstat-security.txt
- group: agent
  href: https://artifacts.apis.io/thasosgroup/well-known/thasosgroup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thasosgroup-well-known.yml
- group: other
  href: https://artifacts.apis.io/thasosgroup/hosts/thasosgroup-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thasosgroup-hosts.yml
- group: other
  href: https://artifacts.apis.io/thasosgroup/vendors/thasosgroup-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thasosgroup-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://retailstat.com/leadership
- group: auth
  href: https://artifacts.apis.io/thasosgroup/security/thasosgroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thasosgroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thasosgroup.com
coverage:
  checked: '2026-12-24'
  detail: thasosgroup.com and www.thasosgroup.com (and every path, including /openapi.json) 301-redirect to https://www.retailstat.com/, a different retail-intelligence company, after Thasos Group's assets were sold to Market Service, Inc. (WatersTechnology, 2020-03-24); no Thasos API, docs host or machine-readable contract remains, and api.thasosgroup.com does not resolve.
  evidence:
  - status: 301
    url: https://thasosgroup.com
  - status: 301
    url: https://www.thasosgroup.com
  - status: 301
    url: https://thasosgroup.com/openapi.json
  reason: defunct
  state: none
created: '2026-12-23'
description: RetailStat provides a retail intelligence platform that delivers financial, location, and grocery data to lenders, retailers, real‑estate teams, investors, and consumer‑packaged‑goods brands. The service offers three product lines—RetailStat Financial, RetailStat Location, and Grocery Insights—to support credit risk assessment, site‑selection analysis, and grocery performance benchmarking.
layout: provider
modified: '2026-12-24'
name: Thasosgroup
nav: Providers
network: true
overview: Thasosgroup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Location Data, Alternative Data, Geolocation, and Data Provider.
random_paper: 15
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 6.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Thasosgroup Domain Security
  slug: thasosgroup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thasosgroup
tags:
- Company
- Location Data
- Alternative Data
- Geolocation
- Data Provider
website: https://thasosgroup.com
---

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
- group: other
  href: https://artifacts.apis.io/xjradar-com/hosts/xjradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xjradar-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/xjradar-com/security/xjradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xjradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xjradar.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.xjradar.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.xjradar.com/mcp
coverage:
  checked: '2026-11-29'
  detail: OpenAPI endpoint returned HTML instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://xjradar.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: XJRADAR provides a centralized AI-accessible database of Chinese state-owned enterprise recruitment data, aggregating tens of thousands of job postings and deadlines. It offers tools for searching jobs, tracking deadlines, retrieving detailed posting information, and generating daily updates, all without requiring login, aimed at helping AI assistants and job seekers stay informed about national enterprise hiring cycles.
image: https://xjradar.com/assets/og.png
layout: provider
modified: '2026-11-28'
name: XJRADAR
nav: Providers
network: true
overview: 'XJRADAR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, Artificial Intelligence, Data, China, and Enterprise.


  XJRADAR''s developer surface includes API reference and 4 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.18
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 8.1
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: XJRADAR Domain Security
  slug: xjradar-com-domain-security
  summary_line: TLSv1.3
slug: xjradar-com
tags:
- Recruiting
- Artificial Intelligence
- Data
- China
- Enterprise
- Job
website: https://xjradar.com/
---

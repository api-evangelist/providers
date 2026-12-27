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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/bluemtec/security/bluemtec-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bluemtec-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/bluemtec/hosts/bluemtec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluemtec-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bluemtec/security/bluemtec-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bluemtec-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bluemtec/security/bluemtec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluemtec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bluemtec.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.bluemtec.com
  - status: 403
    url: https://equityzen.com/company/bluemtec
  reason: no-developer-program
  state: none
created: '2026-09-29'
description: Bluemtec Co., Ltd. is a South Korean company providing digital and distribution services for the pharmaceutical and healthcare sectors. It operates platforms for big data analysis, online pharmaceutical commerce, marketing, IT development, logistics, and medical staff matching. Founded in 2015 and headquartered in Yongin-si, the firm serves both domestic and international pharmaceutical manufacturers and platform operators, aiming to drive digital transformation in the medical industry.
layout: provider
modified: '2026-09-29'
name: Bluemtec
nav: Providers
network: true
overview: Bluemtec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Big Data, Distribution, and South Korea.
random_paper: 9
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 5.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.4
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 5.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluemtec/bluemtec-2026-11-03T122044.png
security:
- kind: domain-security
  name: Bluemtec Domain Security
  slug: bluemtec-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Bluemtec Vulnerability Disclosure
  slug: bluemtec-vulnerability-disclosure
  summary_line: no policy recorded
slug: bluemtec
tags:
- Company
- Healthcare
- Big Data
- Distribution
- South Korea
website: https://www.bluemtec.com
---

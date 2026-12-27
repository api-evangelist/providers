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
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/empo-health/vendors/empo-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/empo-health-vendors.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.empohealth.com/
- group: agent
  href: https://artifacts.apis.io/empo-health/well-known/empo-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/empo-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/empo-health/hosts/empo-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/empo-health-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.empohealth.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.empohealth.com/
- group: company
  title: ''
  type: Newsroom
  url: https://empohealth.com/news
- group: auth
  href: https://artifacts.apis.io/empo-health/security/empo-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/empo-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/empo-health/security/empo-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/empo-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://empohealth.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://link.empohealth.com/mcp
  - status: 401
    url: https://support.empohealth.com/mcp
  - status: 200
    url: https://empohealth.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Empo Health empowers diabetic patients and their providers through innovative in‑home foot monitoring solutions. Founded in 2020 by MIT‑ and Stanford‑trained technical founders, the company offers the Empo® Footprint imaging scale and the Empo® Remote Health Link service to enable early detection and management of diabetic foot ulcers. Based in the San Francisco Bay Area, Empo Health aims to improve outcomes, reduce amputations, and lower healthcare costs through remote health technology.
image: https://empohealth.com/wp-content/uploads/2025/06/empo-products-r.png
layout: provider
modified: '2026-12-01'
name: Empo Health
nav: Providers
network: true
overview: 'Empo Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Diabetic Care, Remote Monitoring, and Foot Health.


  Empo Health''s developer surface includes support and 9 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 12.1
      score: 9.1
      weight: 0.15
    base: 9.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.02
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 41.1
    operational_transparency: 14.3
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Empo Health Domain Security
  slug: empo-health-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Empo Health Trust Center
  slug: empo-health-trust-center
  summary_line: SOC 2
slug: empo-health
tags:
- Diabetic Care
- Remote Monitoring
- Foot Health
website: https://empohealth.com/
---

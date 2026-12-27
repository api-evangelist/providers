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
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/scantech/llms/scantech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scantech-llms.txt
- group: agent
  href: https://artifacts.apis.io/scantech/well-known/scantech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scantech-well-known.yml
- group: other
  href: https://artifacts.apis.io/scantech/hosts/scantech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scantech-hosts.yml
- group: other
  href: https://artifacts.apis.io/scantech/vendors/scantech-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scantech-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.scantech.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scantech.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://scantech.com/news/eu-battery-regulation/
- group: auth
  href: https://artifacts.apis.io/scantech/security/scantech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scantech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scantech.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://scantech.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Scantech provides advanced measurement and control solutions for industrial processes, offering a wide range of sensors, scanners, and data acquisition systems for sectors such as packaging, extrusion, energy, and textiles. Their products enable precise monitoring of film thickness, coating weight, battery parameters, and other critical metrics, supporting both quality control and process optimization across global manufacturing facilities.
layout: provider
modified: '2026-12-21'
name: Scantech
nav: Providers
network: true
overview: 'Scantech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Measurements, Industrial, Sensors, Automation, and Manufacturing.


  Scantech''s developer surface includes support and 8 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 8.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.63
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 53.6
    operational_transparency: 0.0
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
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scantech Domain Security
  slug: scantech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: scantech
tags:
- Measurements
- Industrial
- Sensors
- Automation
- Manufacturing
- Company
website: https://scantech.com/
---

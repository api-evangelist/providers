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
  href: https://artifacts.apis.io/lumetrics/hosts/lumetrics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumetrics-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumetrics/vendors/lumetrics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumetrics-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.lumetrics.com/contact-support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lumetrics.com/about/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.lumetrics.com/blog
- group: auth
  href: https://artifacts.apis.io/lumetrics/security/lumetrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumetrics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lumetrics.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.lumetrics.com/mcp
  - status: 403
    url: https://info.lumetrics.com/mcp
  - status: 200
    url: https://www.lumetrics.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Lumetrics manufactures precision non-contact thickness measurement and optical inspection systems for medical, ophthalmic, film, and glass industries. Their products include the OptiGauge series, LUMOS-V, and wavefront sensors, providing high‑accuracy metrology for wafer, glass, and automotive applications. The company offers custom metrology services, software, and accessories, supporting customers with testing, discovery, and measurement solutions.
layout: provider
modified: '2026-12-15'
name: Lumetrics
nav: Providers
network: true
overview: 'Lumetrics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Metrology, Optical Inspection, Non-contact Measurement, Medical Devices, and Industrial.


  Lumetrics'' developer surface includes support, engineering blog, and 5 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lumetrics Domain Security
  slug: lumetrics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lumetrics
tags:
- Metrology
- Optical Inspection
- Non-contact Measurement
- Medical Devices
- Industrial
website: https://www.lumetrics.com/
---

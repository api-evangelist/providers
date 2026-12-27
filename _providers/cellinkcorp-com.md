---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/cellinkcorp-com/hosts/cellinkcorp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cellinkcorp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cellinkcorp-com/vendors/cellinkcorp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cellinkcorp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cellinkcorp-com/security/cellinkcorp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cellinkcorp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.celink.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.celink.com/docs
coverage:
  checked: '2026-10-29'
  detail: The provider's website does not expose any developer documentation or API specification.
  evidence:
  - status: 200
    url: https://www.celink.com
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: CelLink is a technology company delivering advanced connectivity solutions for industrial and IoT applications. It provides APIs and services that enable seamless integration of hardware devices, data collection, remote management, and secure communication between edge devices and cloud platforms. CelLink aims to accelerate digital transformation across manufacturing, logistics, and smart infrastructure sectors, positioning itself as a partner for enterprises seeking reliable, scalable, and secure connectivity. The company is backed by venture capital and focuses on building robust, enterprise‑grade solutions for the evolving IoT ecosystem, with an emphasis on security, scalability, and developer friendliness.
layout: provider
modified: '2026-10-25'
name: CelLink
nav: Providers
network: true
overview: 'CelLink is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Connectivity, and Industrial.


  CelLink''s developer surface includes documentation and 4 more developer resources.'
plans:
- name: CelLink Plans Pricing
  plan_count: 0
  slug: cellinkcorp-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: CelLink Rate Limits
  slug: cellinkcorp-com-rate-limits
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.97
  coverage:
    artifact_dirs: 19
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 2.0
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CelLink Authentication
  slug: cellinkcorp-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CelLink Domain Security
  slug: cellinkcorp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cellinkcorp-com
tags:
- Company
- IoT
- Connectivity
- Industrial
website: https://www.celink.com
---

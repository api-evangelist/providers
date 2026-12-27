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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation not publicly available; site renders JavaScript shell with no machine-readable specs.
  name: Enable Injections API
  slug: enable-injections-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/enable-injections/llms/enable-injections-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enable-injections-llms.txt
- group: agent
  href: https://artifacts.apis.io/enable-injections/well-known/enable-injections-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enable-injections-well-known.yml
- group: other
  href: https://artifacts.apis.io/enable-injections/hosts/enable-injections-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enable-injections-hosts.yml
- group: other
  href: https://artifacts.apis.io/enable-injections/vendors/enable-injections-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enable-injections-vendors.yml
- group: auth
  href: https://artifacts.apis.io/enable-injections/security/enable-injections-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enable-injections-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enableinjections.com/
- group: other
  title: ''
  type: Coverage
  url: https://enableinjections.com/
created: '2026-12-01'
description: Enable Injections is a healthcare innovation company that develops the enFuse wearable drug delivery platform, delivering large‑volume subcutaneous medications via a hands‑free wearable injector. The company partners with pharma firms to conduct clinical trials and bring therapies to market, emphasizing patient experience and advanced on‑body delivery technology.
image: https://enableinjections.com/wp-content/uploads/2024/10/2022-1-19-EnableInjections-74540-WEB-Purple-e1728665310825.jpg
layout: provider
modified: '2026-12-01'
name: Enable Injections
nav: Providers
network: true
overview: Enable Injections is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Wearables, and Pharma.
random_paper: 18
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 12.1
      score: 8.1
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.83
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
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enable Injections Domain Security
  slug: enable-injections-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: enable-injections
tags:
- Company
- Healthcare
- Medical Devices
- Wearables
- Pharma
website: https://enableinjections.com/
---

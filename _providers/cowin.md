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
  href: https://artifacts.apis.io/cowin/hosts/cowin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cowin-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cowin-co.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/cowin/security/cowin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cowin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cowin-co.com
- group: other
  href: https://artifacts.apis.io/cowin/privacy/cowin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cowin-privacy-policy.yml
coverage:
  checked: '2026-10-11'
  detail: No public API documentation or machine‑readable contract was found; attempts to fetch OpenAPI at the API host failed.
  evidence:
  - status: error
    url: https://api.cowin-co.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-11'
description: Cowin & Company, Inc. is a Birmingham‑based mining construction firm founded in 1924, offering a wide range of underground and surface mining services such as highwall stabilization, aggregate mining, tunnel construction, and shotcrete. With over a century of experience, the company emphasizes safety, skilled personnel, and custom engineering solutions for clients across the United States.
layout: provider
modified: '2026-10-11'
name: Cowin
nav: Providers
network: true
overview: Cowin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Construction, Engineering, and Alabama.
random_paper: 24
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 5.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cowin/cowin-2026-11-03T125454.png
security:
- kind: domain-security
  name: Cowin Domain Security
  slug: cowin-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cowin
tags:
- Company
- Mining
- Construction
- Engineering
- Alabama
website: https://www.cowin-co.com
---

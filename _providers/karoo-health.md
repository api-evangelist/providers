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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/karoo-health/llms/karoo-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/karoo-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/karoo-health/well-known/karoo-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/karoo-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/karoo-health/hosts/karoo-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/karoo-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/karoo-health/vendors/karoo-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/karoo-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.karoohealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.karoohealth.com/privacy-practices
- group: auth
  href: https://artifacts.apis.io/karoo-health/security/karoo-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karoo-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.karoohealth.com/
coverage:
  checked: '2026-12-05'
  detail: No public developer documentation or machine-readable API contracts were found on the provider's website.
  evidence:
  - status: 200
    url: https://www.karoohealth.com/
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: Karoo Health provides cardiology networks, health systems, and health plans with on‑site and virtual care teams and a proprietary digital platform to support transition to value‑based care. It combines technology and care coordination to improve cardiac outcomes, patient satisfaction, and lower overall cost of care.
image: https://static.wixstatic.com/media/321f63_5c7d3d53e96e4a598c80814e44507af9%7Emv2.png/v1/fit/w_2500,h_1330,al_c/321f63_5c7d3d53e96e4a598c80814e44507af9%7Emv2.png
layout: provider
modified: '2026-12-04'
name: Karoo Health
nav: Providers
network: true
overview: Karoo Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cardiology, Health Systems, Health Plans, Value-Based Care, and Digital Platform.
random_paper: 15
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/karoo-health/karoo-health-2026-12-08T222451.png
security:
- kind: domain-security
  name: Karoo Health Domain Security
  slug: karoo-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: karoo-health
tags:
- Cardiology
- Health Systems
- Health Plans
- Value-Based Care
- Digital Platform
- Cardiovascular Care
website: https://www.karoohealth.com/
---

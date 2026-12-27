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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumatahealth.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumatahealth.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://lumatahealth.com/resources/news/
- group: company
  title: ''
  type: Blog
  url: https://lumatahealth.com/resources/blog/
- group: other
  href: https://artifacts.apis.io/lumatahealth/hosts/lumatahealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumatahealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumatahealth/vendors/lumatahealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumatahealth-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lumatahealth/security/lumatahealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumatahealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumatahealth.com/
coverage:
  detail: the company's own front door answers a browser with an anti-bot challenge, so nothing behind it is reachable by any reader
  evidence:
  - status: 403
    url: https://equityzen.com/company/lumatahealth
  reason: tenant-only
  state: none
created: '2026-12-15'
description: Lumatahealth is a health technology company focused on providing digital solutions for patient monitoring and data analytics. The company aims to integrate wearable devices, telehealth platforms, and AI-driven insights to improve clinical outcomes and streamline healthcare workflows. While detailed public information is limited, Lumatahealth positions itself as an innovator in remote health monitoring and data-driven care management, targeting both providers and patients seeking advanced health tech services.
layout: provider
modified: '2026-12-15'
name: Lumata Health
nav: Providers
network: true
overview: 'Lumata Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Eye Care Management, Chronic Care Management, Patient Engagement, Ophthalmology, and Medicare Covered Services.


  Lumata Health''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.92
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lumata Health Domain Security
  slug: lumatahealth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lumatahealth
tags:
- Eye Care Management
- Chronic Care Management
- Patient Engagement
- Ophthalmology
- Medicare Covered Services
website: https://lumatahealth.com/
---

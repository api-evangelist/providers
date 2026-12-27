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
api_count: 1
apis:
- description: API documentation portal for CareTaker Medical
  name: CareTaker Medical API
  slug: caretaker-medical-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/caretaker-medical/hosts/caretaker-medical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caretaker-medical-hosts.yml
- group: other
  href: https://artifacts.apis.io/caretaker-medical/vendors/caretaker-medical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/caretaker-medical-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caretakermedical.net/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.caretakermedical.net/
- group: company
  title: ''
  type: Blog
  url: https://caretakermedical.net/blog/category/er/
- group: auth
  href: https://artifacts.apis.io/caretaker-medical/security/caretaker-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caretaker-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caretakermedical.net/
- group: other
  href: https://artifacts.apis.io/caretaker-medical/privacy/caretaker-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caretaker-medical-privacy-policy.yml
coverage:
  checked: '2026-10-07'
  detail: Documentation portal returns HTML without any machine‑readable OpenAPI, AsyncAPI, GraphQL or WSDL files.
  evidence:
  - status: 200
    url: https://portal.caretakermedical.net/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-07'
description: Caretaker Medical provides the VitalStream platform, a device that delivers continuous, beat‑to‑beat hemodynamic monitoring both invasively and non‑invasively. The system is sold to hospitals and other care settings for use in pre‑operative, operating‑room, ICU, step‑down and ambulatory surgery environments, integrating with existing GE Carescape and Philips Intellivue monitors.
image: https://caretakermedical.net/wp-content/uploads/2024/03/cropped-favicon.png
layout: provider
modified: '2026-10-07'
name: CareTaker Medical
nav: Providers
network: true
overview: 'CareTaker Medical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hemodynamic Monitoring, ICU Monitoring, Non‑invasive Monitoring, and Clinical Monitoring.


  CareTaker Medical''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 9.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caretaker-medical/caretaker-medical-2026-11-03T123351.png
security:
- kind: domain-security
  name: CareTaker Medical Domain Security
  slug: caretaker-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: caretaker-medical
tags:
- Hemodynamic Monitoring
- ICU Monitoring
- Non‑invasive Monitoring
- Clinical Monitoring
website: https://caretakermedical.net/
---

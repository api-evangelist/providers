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
- group: agent
  href: https://artifacts.apis.io/auris-surgical-robotics/llms/auris-surgical-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auris-surgical-robotics-llms.txt
- group: other
  href: https://artifacts.apis.io/auris-surgical-robotics/hosts/auris-surgical-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auris-surgical-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/auris-surgical-robotics/vendors/auris-surgical-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auris-surgical-robotics-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.jnjmedtech.com/en-US/products/cardiovascular/carto/support/
- group: start
  title: ''
  type: SignUp
  url: https://www.jnjmedtech.com/en-US/register/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jnjmedtech.com/system/files/pdf/Privacy%20policy_0.pdf
- group: company
  title: ''
  type: Newsroom
  url: https://www.jnjmedtech.com/en-US/news/press-releases/
- group: auth
  href: https://artifacts.apis.io/auris-surgical-robotics/security/auris-surgical-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auris-surgical-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jnjmedtech.com/en-US/products/robotics/monarch-platform/bronchoscopy/
coverage:
  checked: 2026-09-26
  detail: No public developer program or API documentation is available; attempts to fetch OpenAPI specs returned HTTP 403.
  evidence:
  - status: 403
    url: https://api.jnjmedtech.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-09-26'
description: Auris Health, now part of Johnson & Johnson MedTech, develops the MONARCH robotic-assisted bronchoscopy platform for lung diagnostics. The company focuses on innovative medical devices that enable physicians to navigate and biopsy hard-to-reach lung nodules, improving early detection and treatment of lung cancer. Through its integration with J&J MedTech, Auris Health leverages extensive resources to advance robotic bronchoscopy technology and expand its clinical impact worldwide.
layout: provider
modified: '2026-09-26'
name: Auris Health
nav: Providers
network: true
overview: 'Auris Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Robotics, Healthcare, and Bronchoscopy.


  Auris Health''s developer surface includes support, signup flow, and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auris-surgical-robotics/auris-surgical-robotics-2026-10-11T100859.png
security:
- kind: domain-security
  name: Auris Health Domain Security
  slug: auris-surgical-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: auris-surgical-robotics
tags:
- Company
- Medical Devices
- Robotics
- Healthcare
- Bronchoscopy
website: https://www.jnjmedtech.com/en-US/products/robotics/monarch-platform/bronchoscopy/
---

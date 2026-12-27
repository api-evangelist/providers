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
  href: https://artifacts.apis.io/vena-vitals/hosts/vena-vitals-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vena-vitals-hosts.yml
- group: other
  href: https://artifacts.apis.io/vena-vitals/vendors/vena-vitals-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vena-vitals-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vena-vitals/security/vena-vitals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vena-vitals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://venavitals.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://venavitals.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://venavitals.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vena-vitals
coverage:
  checked: '2026-12-24'
  detail: Vena Vitals' site describes only VeriTrack, an investigational wearable blood-pressure monitor pending FDA 510(k) that streams over Bluetooth to its own bedside iPad app, and publishes no API, developer docs, SDK, llms.txt or machine-readable contract.
  evidence:
  - status: 200
    url: https://venavitals.com/
  - status: 200
    url: https://venavitals.com/technology
  - status: 404
    url: https://venavitals.com/llms.txt
  - status: 404
    url: https://venavitals.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vena Vitals is a Y Combinator-backed digital health company developing VeriTrack, a soft, wireless wearable that wraps around the foot and measures blood pressure continuously, beat to beat, over the dorsalis pedis artery, streaming over Bluetooth to a bedside iPad monitor. It targets perioperative and critical-care monitoring and sleep medicine as a non-invasive alternative to arterial lines. VeriTrack is an investigational device submitted for FDA 510(k) review; the company publishes no public API, SDK or developer program.
layout: provider
modified: '2026-12-24'
name: Vena Vitals
nav: Providers
network: true
overview: Vena Vitals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Medical Devices, Wearables, and Blood Pressure Monitoring.
random_paper: 10
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.93
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vena Vitals Domain Security
  slug: vena-vitals-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vena-vitals
tags:
- Company
- Digital Health
- Medical Devices
- Wearables
- Blood Pressure Monitoring
- Patient Monitoring
- Healthcare
website: https://venavitals.com/
---

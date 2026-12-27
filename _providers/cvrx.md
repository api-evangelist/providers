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
- description: API documentation for Barostim healthcare professional resources
  name: Barostim API
  slug: barostim-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cvrx/hosts/cvrx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cvrx-hosts.yml
- group: other
  href: https://artifacts.apis.io/cvrx/vendors/cvrx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cvrx-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.barostim.com/healthcare-professionals/sign-up/
- group: company
  title: ''
  type: Newsroom
  url: https://www.barostim.com/healthcare-professionals/newsroom/
- group: auth
  href: https://artifacts.apis.io/cvrx/security/cvrx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cvrx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.barostim.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.barostim.com/healthcare-professionals/
- group: operate
  title: ''
  type: Support
  url: https://www.barostim.com/contact-cvrx/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.barostim.com/healthcare-professionals/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.barostim.com/healthcare-professionals/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/cvrx/terms/cvrx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cvrx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cvrx/privacy/cvrx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cvrx-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/cvrx/data-license/cvrx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cvrx-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: Healthcare professional pages render via JavaScript, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 200
    url: https://www.barostim.com/healthcare-professionals/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-12'
description: CVRx (Cardiac Vagus Nerve Stimulation) develops the Barostim™ therapy, an implantable device that delivers targeted vagus nerve stimulation to treat heart failure. The company provides a patient‑focused platform with clinical data, device information, and resources for healthcare professionals. Their website offers detailed product pages, clinical trial results, regulatory information, and investor relations, reflecting a comprehensive approach to cardiac care and device innovation.
image: https://www.barostim.com/wp-content/uploads/2022/11/android-chrome-512x512-1.png
layout: provider
modified: '2026-10-12'
name: CVRx
nav: Providers
network: true
overview: 'CVRx is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Cardiology, Implantable Therapy, and Healthcare.


  CVRx''s developer surface includes signup flow, documentation, support, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 16.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 15.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cvrx/cvrx-2026-11-03T125930.png
security:
- kind: domain-security
  name: CVRx Domain Security
  slug: cvrx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cvrx
tags:
- Company
- Medical Devices
- Cardiology
- Implantable Therapy
- Healthcare
website: https://www.barostim.com/
---

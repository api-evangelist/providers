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
- group: auth
  href: https://artifacts.apis.io/sensome/security/sensome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sensome.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sensome.com/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://www.sensome.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sensome.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/sensome/privacy/sensome-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sensome-privacy-policy.yml
created: '2026-07-17'
description: Sensome is a clinical-stage medical technology company developing tissue-sensing microchip technology and proprietary integration processes that embed real-time bio-impedance sensing into minimally invasive medical devices. Its lead product, the Clotild Smart Guidewire System (manufactured with Asahi Intecc), is the first tissue-sensing neurovascular guidewire, providing physicians real-time blood clot characterization to guide Acute Ischemic Stroke treatment; additional indications include lung cancer biopsy guidance. Surfaced as a portfolio company of Partech, Sensome is a medical-device hardware company with no public API, SDK, or developer platform at the time of enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sensome.png
layout: provider
modified: '2026-07-21'
name: Sensome
nav: Providers
network: true
overview: 'Sensome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Medical Technology, and Sensors.


  Sensome''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.69
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance: null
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
screenshot: https://apis.io/screenshots/sensome/sensome-2026-09-02T154925.png
security:
- kind: domain-security
  name: Sensome Domain Security
  slug: sensome-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sensome
tags:
- Company
- Healthcare
- Medical Devices
- Medical Technology
- Sensors
- Neurovascular
- Bio-Impedance
- Interventional Medicine
website: https://www.sensome.com/
---

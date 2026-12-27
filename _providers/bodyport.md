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
- group: company
  title: ''
  type: Website
  url: https://www.bodyport.com/
- group: start
  title: ''
  type: Login
  url: https://clinical.bodyport.com/
- group: operate
  title: ''
  type: Support
  url: mailto:partnerships@bodyport.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bodyport
- group: company
  title: ''
  type: Twitter
  url: https://x.com/bodyport
- group: design
  href: https://artifacts.apis.io/bodyport/conformance/bodyport-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bodyport-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bodyport.com/
- group: auth
  href: https://artifacts.apis.io/bodyport/security/bodyport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bodyport-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bodyport/llms/bodyport-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bodyport-llms.txt
- group: other
  href: https://artifacts.apis.io/bodyport/compliance/bodyport-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bodyport-compliance.yml
created: '2026-07-17'
description: Bodyport is a San Francisco healthcare technology company delivering remote heart-failure monitoring. Its FDA-cleared Cardiac Scale captures hemodynamic biomarkers through a patient's feet in under 30 seconds and transmits the readings over cellular to care teams within minutes. The company's Congestion Index algorithm combines multiple hemodynamic biomarkers to detect worsening heart failure earlier than standard weight-based rules, and its connected Care Platform surfaces monitoring, alerts, and care coordination through a clinical dashboard and a patient portal. Bodyport works with health systems and pharma partners including Geisinger, Boehringer Ingelheim, Stanford, Brigham and Women's Hospital, Duke, and Yale. The company publishes no public developer API; this profile captures its product, portal, and compliance surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bodyport.png
layout: provider
modified: '2026-07-18'
name: Bodyport
nav: Providers
network: true
overview: 'Bodyport is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Heart Failure, Remote Patient Monitoring, and Medical Devices.


  Bodyport''s developer surface includes support and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 12.1
      score: 11.0
      weight: 0.15
    base: 12.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bodyport/bodyport-2026-07-25T203533.png
security:
- kind: domain-security
  name: Bodyport Domain Security
  slug: bodyport-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bodyport
tags:
- Company
- Healthcare
- Heart Failure
- Remote Patient Monitoring
- Medical Devices
- Cardiology
- Digital Health
website: https://www.bodyport.com/
---

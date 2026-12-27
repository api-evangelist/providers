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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.steadymd.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.steadymd.com/telehealth-apis/
- group: operate
  title: ''
  type: Support
  url: https://www.steadymd.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.steadymd.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.steadymd.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docgo.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/steadymd/security/steadymd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steadymd-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/steadymd/llms/steadymd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/steadymd-llms.txt
- group: commercial
  href: https://artifacts.apis.io/steadymd/terms/steadymd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/steadymd-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/steadymd/ai-preferences/steadymd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/steadymd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/steadymd/data-license/steadymd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/steadymd-data-license.yml
created: '2026-07-17'
description: SteadyMD is a telehealth infrastructure and clinical-workforce company (a DocGo company) backed by Lux Capital. It supplies board-certified physicians and nurse practitioners, clinical operations, and 50-state licensing and credentialing, plus technology and telehealth APIs that let healthcare and digital-health partners launch branded, fully managed virtual care. Its APIs cover patient data submission, synchronous and asynchronous consult requests, two-way patient-clinician messaging, intake forms, clinician availability, real-time status updates, document attachments, scheduling, and reporting/SLA retrieval, offered as either a Limited (partner-EMR) or Complete (SteadyMD-EMR) integration. API documentation is provided under a business agreement via a request form; there is no public developer portal or OpenAPI at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/steadymd.png
layout: provider
modified: '2026-07-21'
name: SteadyMD
nav: Providers
network: true
overview: 'SteadyMD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Virtual Care, and Clinical Workforce.


  SteadyMD''s developer surface includes documentation, support, engineering blog, and 8 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/steadymd/steadymd-2026-09-02T160828.png
security:
- kind: domain-security
  name: SteadyMD Domain Security
  slug: steadymd-domain-security
  summary_line: TLSv1.3 · DMARC
slug: steadymd
tags:
- Company
- Healthcare
- Telehealth
- Virtual Care
- Clinical Workforce
- Health Tech
website: https://www.steadymd.com
---

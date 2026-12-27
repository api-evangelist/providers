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
  href: https://artifacts.apis.io/vesta-healthcare/security/vesta-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vesta-healthcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vestahealthcare.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vestahealthcare.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vestahealthcare
- group: company
  title: ''
  type: Careers
  url: https://boards.greenhouse.io/vestahealthcare
created: '2026-07-17'
description: Vesta Healthcare is a clinical and technology services organization for high-need, frail seniors receiving home-based care. It connects caregiver insights to the broader care team, delivering 24/7 telehealth support, remote patient monitoring, and chronic care management. Vesta partners with home care agencies, health plans, and providers to run value-based population health programs that emphasize clinical quality and personalized engagement, with services covered through Medicare, Medicare Supplemental, and many Medicare Advantage plans. The company (formerly HT Health) is backed by Lux Capital. No public developer/API surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vesta-healthcare.png
layout: provider
modified: '2026-07-21'
name: Vesta Healthcare
nav: Providers
network: true
overview: Vesta Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, Telehealth, and Caregivers.
random_paper: 33
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 12.1
      score: 2.4
      weight: 0.15
    base: 5.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.23
  coverage:
    artifact_dirs: 2
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vesta Healthcare Domain Security
  slug: vesta-healthcare-domain-security
  summary_line: no transport/DNS hardening detected
slug: vesta-healthcare
tags:
- Company
- Healthcare
- Home Care
- Telehealth
- Caregivers
- Remote Patient Monitoring
- Chronic Care Management
- Medicare
- Value-Based Care
- Seniors
website: https://www.vestahealthcare.com
---

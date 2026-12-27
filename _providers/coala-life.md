---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Coala Life Agentic Access
  operation_count: 4
  slug: coala-life-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.coalasolutions.com
  baseurl_source: declared
  description: The PatientSessions API from Coala Life — 1 operation(s) for patientsessions.
  name: Coala Life Patient Sessions API
  slug: coala-life-patientsessions-api
- baseURL: https://api.coalasolutions.com
  baseurl_source: declared
  description: The Platform.Api API from Coala Life — 1 operation(s) for platform.api.
  name: Coala Life Platform.Api API
  slug: coala-life-platform-api-api
- baseURL: https://api.coalasolutions.com
  baseurl_source: declared
  description: The Sessions API from Coala Life — 2 operation(s) for sessions.
  name: Coala Life Sessions API
  slug: coala-life-sessions-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/coala-life/capabilities/coala-life-capability-edges.yml
  title: Coala Life Business Capability Map
  type: CapabilityMap
  url: capabilities/coala-life-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/coala-life/vocabulary/coala-life-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coala-life-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coala-life/data-model/coala-life-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coala-life-data-model.yml
- group: agent
  href: https://artifacts.apis.io/coala-life/agentic-access/coala-life-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coala-life-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/coala-life/rules/coala-life-rules.yml
  title: ''
  type: Spectral
  url: rules/coala-life-rules.yml
- group: design
  href: https://artifacts.apis.io/coala-life/errors/coala-life-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coala-life-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coala-life/conformance/coala-life-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coala-life-conformance.yml
- group: other
  href: https://artifacts.apis.io/coala-life/hosts/coala-life-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coala-life-hosts.yml
- group: auth
  href: https://artifacts.apis.io/coala-life/authentication/coala-life-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coala-life-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coala-life/security/coala-life-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coala-life-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coalalife.com/
- group: docs
  title: ''
  type: Documentation
  url: https://coalasolutions.com/en/clinician/our-solution/coala-care-portal/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coalasolutions.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://coalasolutions.com/en/clinician/our-solution/coala-care-app/
- group: start
  title: ''
  type: GettingStarted
  url: https://coalasolutions.com/en/clinician/our-solution/coala-care-portal/
- group: operate
  title: ''
  type: Support
  url: https://coalasolutions.com/en/clinician/support/
- group: company
  title: ''
  type: Blog
  url: https://coalasolutions.com/en/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://coalasolutions.com/en/terms/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coalasolutions.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coalasolutions.com/en/privacy-statement/
- group: commercial
  href: https://artifacts.apis.io/coala-life/terms/coala-life-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coala-life-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coala-life/privacy/coala-life-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coala-life-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coala-life/eligibility/coala-life-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coala-life-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coala-life/data-license/coala-life-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coala-life-data-license.yml
created: '2026-10-12'
description: Coala Life provides remote cardiac monitoring solutions, offering a platform for arrhythmia investigation and long-term ECG monitoring. Their Coala Care Portal and mobile app enable clinicians and patients to access diagnostic-quality ECG data, integrated stethoscope recordings, and algorithm‑enhanced interpretations in real time. The company supports post‑market services for CE‑marked devices and collaborates with healthcare providers to improve cardiac care.
json_schemas:
- name: SessionDtoPagedResult
  property_count: 0
  slug: coala-life-session-dto-paged-result
- name: SessionDto
  property_count: 0
  slug: coala-life-session-dto
layout: provider
modified: '2026-10-12'
name: Coala Life
nav: Providers
network: true
overview: 'Coala Life publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Patient Sessions API, Platform.Api API, and Sessions API. Tagged areas include Company, Healthcare, Cardiology, Remote Monitoring, and Digital Health.


  The Coala Life catalog on APIs.io includes 1 Spectral governance ruleset.


  Coala Life''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 17 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Coala Life API Rules
  rule_count: 6
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 1
  slug: coala-life-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.5
  coverage:
    artifact_dirs: 25
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 45.1
    developer_ergonomics: 55.8
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coala-life/coala-life-2026-11-03T124652.png
security:
- kind: authentication
  name: Coala Life Authentication
  slug: coala-life-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Coala Life Domain Security
  slug: coala-life-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coala-life
tags:
- Company
- Healthcare
- Cardiology
- Remote Monitoring
- Digital Health
website: https://www.coalalife.com/
---

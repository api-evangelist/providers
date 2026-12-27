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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.symplr.com/halo
- group: company
  title: ''
  type: Blog
  url: https://www.symplr.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.symplr.com/customer-support
- group: start
  title: ''
  type: Login
  url: https://www.symplr.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.symplr.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.symplr.com/wp-content/uploads/2025/12/symplr-Solution-Terms-All-Nov-2025.pdf
- group: auth
  href: https://artifacts.apis.io/halo-health-symplr/security/halo-health-symplr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/halo-health-symplr-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.symplr.com/
- group: auth
  href: https://artifacts.apis.io/halo-health-symplr/security/halo-health-symplr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halo-health-symplr-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/halo-health-symplr/terms/halo-health-symplr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/halo-health-symplr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/halo-health-symplr/privacy/halo-health-symplr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/halo-health-symplr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/halo-health-symplr/compliance/halo-health-symplr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/halo-health-symplr-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/halo-health-symplr/data-license/halo-health-symplr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/halo-health-symplr-data-license.yml
created: '2026-07-17'
description: Halo Health, now part of symplr and marketed as symplr Clinical Communications, is a HIPAA-compliant clinical communication and collaboration platform for healthcare organizations. It provides role-based secure messaging, voice communication, critical alert and clinical-alarm notification, and on-call schedule management so care teams can coordinate around patients. The platform integrates with hospital EHR and clinical systems using healthcare interoperability standards - HL7 ADT for patient admit/discharge/transfer events, HL7 ORU for laboratory and radiology results, and SMTP for alerts such as sepsis notifications - rather than through a documented public developer REST API. symplr acquired Halo Health to extend its healthcare operations software portfolio, and the product now sits alongside symplr's broader workforce, compliance, and provider-data solutions.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/halo-health-symplr.png
layout: provider
modified: '2026-07-19'
name: Halo Health (Symplr)
nav: Providers
network: true
overview: 'Halo Health (Symplr) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Communications, Secure Messaging, and Care Collaboration.


  Halo Health (Symplr)''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/halo-health-symplr/halo-health-symplr-2026-07-25T220551.png
security:
- kind: domain-security
  name: Halo Health (Symplr) Domain Security
  slug: halo-health-symplr-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Halo Health (Symplr) Trust Center
  slug: halo-health-symplr-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: halo-health-symplr
tags:
- Company
- Healthcare
- Clinical Communications
- Secure Messaging
- Care Collaboration
- On-Call Scheduling
- HL7
- EHR Integration
- HIPAA
website: https://www.symplr.com/halo
---

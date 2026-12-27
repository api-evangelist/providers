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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/blooming-health/security/blooming-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blooming-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gobloominghealth.com/
- group: company
  title: ''
  type: Blog
  url: https://gobloominghealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://share.hsforms.com/1I3zoBKPdQU2WjswewRv4ewbp9wg
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gobloominghealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gobloominghealth.com/terms-of-service
- group: auth
  title: ''
  type: Compliance
  url: https://gobloominghealth.com/
- group: design
  href: https://artifacts.apis.io/blooming-health/conformance/blooming-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blooming-health-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/blooming-health/terms/blooming-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blooming-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blooming-health/privacy/blooming-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blooming-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blooming-health/compliance/blooming-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/blooming-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/blooming-health/eligibility/blooming-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blooming-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/blooming-health/data-license/blooming-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blooming-health-data-license.yml
created: '2026-07-17'
description: Blooming Health is an AI-powered, omnichannel care-management and community-engagement platform for healthcare and social-services organizations. It lets teams design multilingual care workflows across voice, SMS, and email in minutes — automating screening and needs assessments, service recommendations, outreach, appointment reminders, wellness check-ins, emergency broadcasts, closed-loop referral tracking, and Medicaid/SNAP recertification. The platform integrates with existing EHR/CRM systems and databases via FHIR, HL7, API, and SFTP, and is HIPAA compliant with encryption in transit and at rest, role-based access controls, audit trails, BAAs, and SOC 2 documentation available on request. Blooming Health is a healthcare portfolio company of Insight Partners. It exposes an enterprise integration surface but publishes no public developer portal or API reference.
image: https://framerusercontent.com/images/txlBxuCduJ1VbF1Eu1KcMyt8.png
layout: provider
modified: '2026-07-18'
name: Blooming Health
nav: Providers
network: true
overview: 'Blooming Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Care Management, Community Engagement, and Patient Engagement.


  Blooming Health''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 12.1
      score: 23.0
      weight: 0.15
    base: 17.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.8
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
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blooming-health/blooming-health-2026-07-25T203410.png
security:
- kind: domain-security
  name: Blooming Health Domain Security
  slug: blooming-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: blooming-health
tags:
- Company
- Healthcare
- Care Management
- Community Engagement
- Patient Engagement
- Social Determinants of Health
- Medicaid
- FHIR
- HL7
- Interoperability
- HIPAA
website: https://gobloominghealth.com/
---

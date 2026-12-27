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
  url: https://heymirza.com
- group: operate
  title: ''
  type: Support
  url: https://heymirza.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heymirza.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heymirza.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.heymirza.com/
- group: auth
  title: ''
  type: Security
  url: https://heymirza.com/security
- group: auth
  href: https://artifacts.apis.io/mirza/security/mirza-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mirza-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://heymirza.com/security
- group: auth
  href: https://artifacts.apis.io/mirza/security/mirza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mirza-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hey-mirza
- group: commercial
  href: https://artifacts.apis.io/mirza/terms/mirza-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mirza-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mirza/privacy/mirza-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mirza-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mirza/compliance/mirza-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mirza-compliance.yml
- group: other
  href: https://artifacts.apis.io/mirza/eligibility/mirza-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mirza-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mirza/ai-preferences/mirza-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mirza-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mirza/data-license/mirza-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mirza-data-license.yml
created: '2026-07-17'
description: Mirza is a public benefits infrastructure platform that helps government agencies, health plans and MCOs, health systems, and employers enroll people in social safety-net programs (Medicaid, SNAP, WIC, childcare subsidies, and more) and keep them covered as eligibility rules change. It matches individuals to 200+ benefits across all 50 states, verifies eligibility from existing data rather than paperwork, prevents disenrollment through early exemption detection, and generates audit-ready compliance documentation including H.R.1 Medicaid community-engagement support. Mirza integrates with existing eligibility systems rather than replacing them. Founded in 2020 by Siran Cao and Mel Faxon; backed by 500 Global and others.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mirza.png
layout: provider
modified: '2026-07-20'
name: Mirza
nav: Providers
network: true
overview: 'Mirza is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Public Benefits, Government, Healthcare, and Medicaid.


  Mirza''s developer surface includes support and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 13.3
      score: 20.9
      weight: 0.15
    base: 18.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 16.7
  previous_composite: 19.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mirza/mirza-2026-08-07T183734.png
security:
- kind: domain-security
  name: Mirza Domain Security
  slug: mirza-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mirza Trust Center
  slug: mirza-trust-center
  summary_line: SOC 2 Type II, HIPAA
slug: mirza
tags:
- Company
- Public Benefits
- Government
- Healthcare
- Medicaid
- Eligibility
- Compliance
- Public Sector
website: https://heymirza.com
---

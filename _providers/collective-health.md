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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://collectivehealth.com
- group: company
  title: ''
  type: Blog
  url: https://collectivehealth.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://collectivehealth.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://my.collectivehealth.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://collectivehealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://collectivehealth.com/terms-of-service/
- group: auth
  href: https://artifacts.apis.io/collective-health/security/collective-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/collective-health-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://collectivehealth.com/trust/
- group: design
  href: https://artifacts.apis.io/collective-health/conformance/collective-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/collective-health-conformance.yml
- group: auth
  title: ''
  type: Security
  url: https://collectivehealth.com/responsible-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/collective-health/security/collective-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/collective-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/collective-health/security/collective-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collective-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/collective-health/terms/collective-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/collective-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/collective-health/privacy/collective-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/collective-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/collective-health/compliance/collective-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/collective-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/collective-health/eligibility/collective-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/collective-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/collective-health/ai-preferences/collective-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/collective-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/collective-health/data-license/collective-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/collective-health-data-license.yml
created: '2026-07-17'
description: Collective Health is an independent third-party administrator (TPA) for self-funded employer health benefits, combining plan administration, claims adjudication, payments, care navigation, and member advocacy into a single connected benefits experience. Its Collective TPA platform, member app (My Collective), Benefits Hub partner ecosystem, and Collective AI tools serve employers, benefits leaders, brokers, consultants, and members. The company integrates with network and digital point-solution partners via enrollment file sharing, outbound claims data feeds, and payments, and is HITRUST r2 and SOC 2 Type II certified. It currently publishes no public developer API program; this profile tracks its identity, trust, and security posture in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/collective-health.png
layout: provider
modified: '2026-07-18'
name: Collective Health
nav: Providers
network: true
overview: 'Collective Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Health Benefits, Third-Party Administrator, and Health Insurance.


  Collective Health''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 12.1
      score: 25.1
      weight: 0.15
    base: 22.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.23
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 24.2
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
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/collective-health/collective-health-2026-07-25T210047.png
security:
- kind: domain-security
  name: Collective Health Domain Security
  slug: collective-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Collective Health Vulnerability Disclosure
  slug: collective-health-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Collective Health Trust Center
  slug: collective-health-trust-center
  summary_line: HITRUST r2, SOC 2 Type II
slug: collective-health
tags:
- Company
- Life Sciences
- Health Benefits
- Third-Party Administrator
- Health Insurance
- Healthcare
- Employee Benefits
website: https://collectivehealth.com
---

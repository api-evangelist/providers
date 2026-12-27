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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.virtahealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.virtahealth.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.virtahealth.com/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.virtahealth.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.virtahealth.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.virtahealth.com/security
- group: auth
  href: https://artifacts.apis.io/virta-health/security/virta-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/virta-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/virta-health/security/virta-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/virta-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/virta-health/security/virta-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virta-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/virta-health/terms/virta-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/virta-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/virta-health/privacy/virta-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/virta-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/virta-health/compliance/virta-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/virta-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/virta-health/eligibility/virta-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/virta-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/virta-health/ai-preferences/virta-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/virta-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/virta-health/data-license/virta-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/virta-health-data-license.yml
created: '2026-07-17'
description: Virta Health is a virtual, nutrition-first healthcare company delivering sustainable weight loss and type 2 diabetes reversal. Its program combines personalized nutrition plans, continuous expert health coaching, physician-led medication management, and connected devices, delivered through a consumer mobile app and sold to employers, health plans, and healthcare providers. Virta is HITRUST- and SOC 2 Type II-certified and operates as a HIPAA-covered clinical service. As of this enrichment pass Virta publishes no public developer API, developer portal, or machine-readable specification surface; this profile captures its public identity, security posture, and compliance certifications.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/virta-health.png
layout: provider
modified: '2026-07-21'
name: Virta Health
nav: Providers
network: true
overview: 'Virta Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Telehealth.


  Virta Health''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.68
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/virta-health/virta-health-2026-09-02T170015.png
security:
- kind: domain-security
  name: Virta Health Domain Security
  slug: virta-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Virta Health Vulnerability Disclosure
  slug: virta-health-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Virta Health Trust Center
  slug: virta-health-trust-center
  summary_line: SOC 2 Type II, HITRUST Risk-Based (r2), ISO/IEC 27001:2013, HIPAA, NIST 800-53
slug: virta-health
tags:
- Company
- Health
- Healthcare
- Digital Health
- Telehealth
- Diabetes
- Chronic Care
- Weight Loss
website: https://www.virtahealth.com/
---

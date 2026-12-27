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
  url: https://www.twinhealth.com/
- group: company
  title: ''
  type: About
  url: https://usa.twinhealth.com/company
- group: company
  title: ''
  type: Blog
  url: https://usa.twinhealth.com/resources
- group: company
  title: ''
  type: Careers
  url: https://usa.twinhealth.com/careers
- group: start
  title: ''
  type: SignUp
  url: https://usa.twinhealth.com/get-started
- group: start
  title: ''
  type: Login
  url: https://connect.twinhealth.com/mycare
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usa.twinhealth.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usa.twinhealth.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://usa.twinhealth.com/legal/twin-health-responsible-disclosure-policy
- group: auth
  title: ''
  type: Compliance
  url: https://usa.twinhealth.com/legal/security-and-compliance
- group: auth
  href: https://artifacts.apis.io/twin-health/security/twin-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/twin-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/twin-health/security/twin-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/twin-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/twin-health/security/twin-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twin-health-domain-security.yml
- group: design
  href: https://artifacts.apis.io/twin-health/conformance/twin-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/twin-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/twin-health/llms/twin-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twin-health-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/twinhealth/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/twinhealthusa/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/twinhealthusa
- group: commercial
  href: https://artifacts.apis.io/twin-health/terms/twin-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/twin-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/twin-health/privacy/twin-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/twin-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/twin-health/compliance/twin-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/twin-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/twin-health/eligibility/twin-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/twin-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/twin-health/ai-preferences/twin-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/twin-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/twin-health/data-license/twin-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/twin-health-data-license.yml
created: '2026-07-17'
description: Twin Health is a metabolic health company whose Whole Body Digital Twin uses AI and real-time data from sensors and wearables to deliver personalized daily guidance on food, sleep, activity, and stress, paired with clinician-led care teams, to address type 2 diabetes, prediabetes, and obesity. The service is sold through employers and health plans, with members served via the Twin Health mobile apps and the MyCare by Twin portal. The company publishes no public developer API, portal, or machine-readable surface, but does publish a SOC 2 Type 2 / HIPAA security-and-compliance program and a responsible disclosure policy. Surfaced as a portfolio company of iconiq-capital.
image: https://cdn.prod.website-files.com/6633b8d9a22b8378b3d63b09/67a15d1e98945e56344e13c8_TwinHealth-OpenGraph.png
layout: provider
modified: '2026-07-21'
name: Twin Health
nav: Providers
network: true
overview: 'Twin Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Metabolic Health, Digital Twin, and Diabetes.


  Twin Health''s developer surface includes engineering blog, signup flow, and 22 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 12.1
      score: 22.8
      weight: 0.15
    base: 21.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.94
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 22.9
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
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/twin-health/twin-health-2026-09-02T164627.png
security:
- kind: domain-security
  name: Twin Health Domain Security
  slug: twin-health-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Twin Health Vulnerability Disclosure
  slug: twin-health-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Twin Health Trust Center
  slug: twin-health-trust-center
  summary_line: SOC 2 Type 2, HIPAA
slug: twin-health
tags:
- Company
- Healthcare
- Metabolic Health
- Digital Twin
- Diabetes
- Chronic Care
- Artificial Intelligence
- Health Plans
- Employer Benefits
website: https://www.twinhealth.com/
---

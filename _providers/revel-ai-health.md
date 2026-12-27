---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://revelaihealth.com/
- group: operate
  title: ''
  type: Support
  url: https://www.revelaihealth.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revelaihealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.revelaihealth.com/terms-of-service
- group: auth
  href: https://artifacts.apis.io/revel-ai-health/security/revel-ai-health-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/revel-ai-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/revel-ai-health/security/revel-ai-health-trust-center.yml
  title: ''
  type: Compliance
  url: security/revel-ai-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/revel-ai-health/security/revel-ai-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/revel-ai-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/revel-ai-health/security/revel-ai-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/revel-ai-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/revel-ai-health/security/revel-ai-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revel-ai-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/revel-ai-health/terms/revel-ai-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/revel-ai-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/revel-ai-health/compliance/revel-ai-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/revel-ai-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/revel-ai-health/eligibility/revel-ai-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/revel-ai-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/revel-ai-health/ai-preferences/revel-ai-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/revel-ai-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/revel-ai-health/data-license/revel-ai-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/revel-ai-health-data-license.yml
created: '2026-07-17'
description: RevelAi Health is a healthcare technology company building a conversational AI platform for orthopedic and musculoskeletal care teams. Its AI agent, "kimi," automates patient outreach, triage, clinical documentation, and follow-up across the care episode, supporting value-based care models, quality reporting, and Patient-Reported Outcome Measures (PROM) collection. The platform offers multilingual population-health outreach across voice, text, and email, ambient clinical documentation, and AI-augmented staffing and task management for ambulatory surgery centers, hospitals and health systems, and physician practices. The company is a Techstars portfolio company and maintains SOC 2 Type II and HIPAA compliance programs. This profile was enriched by the API Evangelist pipeline; no public API surface was found.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/revel-ai-health.png
layout: provider
modified: '2026-07-20'
name: Revel Ai Health
nav: Providers
network: true
overview: 'Revel Ai Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Conversational AI, and Value-Based Care.


  Revel Ai Health''s developer surface includes support and 13 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 12.1
      score: 17.3
      weight: 0.15
    base: 14.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/revel-ai-health/revel-ai-health-2026-09-02T153700.png
security:
- kind: domain-security
  name: Revel Ai Health Domain Security
  slug: revel-ai-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Revel Ai Health Vulnerability Disclosure
  slug: revel-ai-health-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Revel Ai Health Trust Center
  slug: revel-ai-health-trust-center
  summary_line: SOC 2 Type II, HIPAA, AAOS PROMs Vendor Program
slug: revel-ai-health
tags:
- Company
- Healthcare
- Artificial Intelligence
- Conversational AI
- Value-Based Care
- Orthopedics
- Digital Health
website: https://revelaihealth.com/
---

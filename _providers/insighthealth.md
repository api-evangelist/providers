---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/insighthealth/plans/insighthealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/insighthealth-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://insighthealth.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.insighthealth.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.insighthealth.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.insighthealth.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.insighthealth.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.insighthealth.ai/privacy
- group: agent
  href: https://artifacts.apis.io/insighthealth/llms/insighthealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insighthealth-llms.txt
- group: agent
  href: https://artifacts.apis.io/insighthealth/well-known/insighthealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insighthealth-well-known.yml
- group: auth
  href: https://artifacts.apis.io/insighthealth/well-known/insighthealth-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/insighthealth-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.insighthealth.ai/security
- group: auth
  href: https://artifacts.apis.io/insighthealth/security/insighthealth-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/insighthealth-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/insighthealth/security/insighthealth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/insighthealth-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.insighthealth.ai/trust-safety
- group: design
  href: https://artifacts.apis.io/insighthealth/conformance/insighthealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insighthealth-conformance.yml
- group: auth
  href: https://artifacts.apis.io/insighthealth/security/insighthealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insighthealth-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/insighthealth/terms/insighthealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/insighthealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/insighthealth/privacy/insighthealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/insighthealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/insighthealth/compliance/insighthealth-compliance.yml
  title: ''
  type: Attestations
  url: compliance/insighthealth-compliance.yml
- group: other
  href: https://artifacts.apis.io/insighthealth/eligibility/insighthealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/insighthealth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/insighthealth/ai-preferences/insighthealth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/insighthealth-ai-preferences.yml
created: '2026-07-17'
description: 'Insight Health builds AI clinical agents that handle the patient-facing workflows clinical staff spend the most time on: phone answering, fax processing, ambient note-taking, intake, follow-up, referral management, and triage. Built by practicing physicians, the platform is HIPAA compliant and SOC 2 Type II certified, and integrates with the major outpatient EHRs via FHIR R4 and HL7v2. Its voice agent Lumi handled the first known autonomous clinical AI conversation with a patient in October 2023, and the company has since handled more than 4 million patient conversations across 60+ medical specialties. Products include Aura AI Scribe, the Aura Anywhere embedded scribe SDK for EHR vendors, AI FrontDesk, AI Fax Agent, Pre-Visit Intake, Follow-up, Referral Management, and Phone Triage agents.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/insighthealth.png
layout: provider
modified: '2026-07-19'
name: Insight Health
nav: Providers
network: true
overview: 'Insight Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Clinical Documentation, and Voice Agents.


  Insight Health''s developer surface includes engineering blog, pricing, support, and 18 more developer resources.'
plans:
- name: Insight Health Plans Pricing
  plan_count: 7
  slug: insighthealth-plans-pricing
random_paper: 28
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 12.1
      score: 25.4
      weight: 0.15
    base: 26.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.53
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 28.5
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insighthealth/insighthealth-2026-07-25T222535.png
security:
- kind: domain-security
  name: Insight Health Domain Security
  slug: insighthealth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Insight Health Vulnerability Disclosure
  slug: insighthealth-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Insight Health Trust Center
  slug: insighthealth-trust-center
  summary_line: SOC 2 Type II, ISO 27001, HIPAA
slug: insighthealth
tags:
- Company
- Healthcare
- Artificial Intelligence
- Clinical Documentation
- Voice Agents
- Electronic Health Records
- HIPAA
- FHIR
- Medical
- Patient Engagement
website: https://insighthealth.ai/
---

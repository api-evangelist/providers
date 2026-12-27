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
  type: Blog
  url: https://captureproof.com/press/
- group: company
  title: ''
  type: Website
  url: https://captureproof.com/
- group: operate
  title: ''
  type: Support
  url: https://captureproof.com/help/
- group: start
  title: ''
  type: SignUp
  url: https://captureproof.com/start/
- group: start
  title: ''
  type: Login
  url: https://web.captureproof.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://captureproof.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://captureproof.com/terms/#Privacy
- group: auth
  title: ''
  type: Compliance
  url: https://captureproof.com/terms/#HIPAA
- group: auth
  title: ''
  type: Security
  url: https://captureproof.com/terms/#HIPAA
- group: design
  href: https://artifacts.apis.io/captureproof/conformance/captureproof-conformance.yml
  title: ''
  type: Conformance
  url: conformance/captureproof-conformance.yml
- group: auth
  href: https://artifacts.apis.io/captureproof/security/captureproof-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/captureproof-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/captureproof/security/captureproof-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/captureproof-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/captureproof/well-known/captureproof-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/captureproof-well-known.yml
- group: agent
  href: https://artifacts.apis.io/captureproof/llms/captureproof-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/captureproof-llms.txt
- group: commercial
  href: https://artifacts.apis.io/captureproof/terms/captureproof-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/captureproof-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/captureproof/privacy/captureproof-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/captureproof-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/captureproof/compliance/captureproof-compliance.yml
  title: ''
  type: Attestations
  url: compliance/captureproof-compliance.yml
- group: other
  href: https://artifacts.apis.io/captureproof/eligibility/captureproof-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/captureproof-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/captureproof/ai-preferences/captureproof-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/captureproof-ai-preferences.yml
created: '2026-07-17'
description: CaptureProof is a HIPAA-compliant visual health record and telemedicine platform for secure photo and video communication between patients and clinicians. Its "Smart Medical Camera" iOS and Android apps let providers and patients capture consistent, medical-quality images and video, automatically organize and compare them chronologically, and layer AI-driven visual biometrics and clinical insight on top for remote patient monitoring, asynchronous ("visual voicemail") care, and post-op and chronic-condition follow-up. CaptureProof supports EHR/EMR integration and SSO handled by its technical team, and bills through remote-monitoring CPT codes. It is HIPAA, GDPR, and Swiss FADP aligned with AES-256 encryption. Backed by Techstars.
image: https://captureproof.com/assets/img/logos/logo_icon_turquoise.png
layout: provider
modified: '2026-10-06'
name: CaptureProof
nav: Providers
network: true
overview: 'CaptureProof is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Medical Imaging, and Remote Patient Monitoring.


  CaptureProof''s developer surface includes engineering blog, support, signup flow, and 16 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 12.1
      score: 22.0
      weight: 0.15
    base: 20.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.06
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 22.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/captureproof/captureproof-2026-07-25T204452.png
security:
- kind: domain-security
  name: CaptureProof Domain Security
  slug: captureproof-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: CaptureProof Vulnerability Disclosure
  slug: captureproof-vulnerability-disclosure
  summary_line: contact published
slug: captureproof
tags:
- Company
- Healthcare
- Telehealth
- Medical Imaging
- Remote Patient Monitoring
- Digital Health
- Artificial Intelligence
- HIPAA
website: https://captureproof.com/
---

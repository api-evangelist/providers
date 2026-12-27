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
- group: auth
  href: https://artifacts.apis.io/us2ai/security/us2ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/us2ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/us2ai/security/us2ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/us2ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/us2ai/security/us2ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us2ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://us2.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.us2.ai/
- group: operate
  title: ''
  type: Support
  url: https://us2.ai/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://us2.ai/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/us2-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us2.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://us2.ai/terms/#privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.us2.ai/
- group: agent
  href: https://artifacts.apis.io/us2ai/llms/us2ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/us2ai-llms.txt
- group: design
  href: https://artifacts.apis.io/us2ai/conformance/us2ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/us2ai-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.us2.ai/
- group: auth
  title: ''
  type: Security
  url: https://us2.ai/security/
- group: commercial
  href: https://artifacts.apis.io/us2ai/terms/us2ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/us2ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/us2ai/privacy/us2ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/us2ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/us2ai/eligibility/us2ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/us2ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/us2ai/ai-preferences/us2ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/us2ai-ai-preferences.yml
created: '2026-07-17'
description: Us2.ai is a Singapore-founded medical AI company (founded 2017 as eko.ai by James Hare, Dr. Carolyn Lam, and Dr. Yoran Hummel) whose FDA-cleared, CE-marked software fully automates echocardiography analysis — taking a routine DICOM echo study and returning a complete structured report with measurements, disease detection (heart failure, cardiac amyloidosis, aortic stenosis, pulmonary hypertension, strain), and findings in seconds, with zero clicks. The platform is vendor-neutral and DICOM-native, deploying via ultrasound OEMs (Fujifilm LISENDO 880), AI marketplaces (Viz.ai, Harrison.ai), cardiology PACS (Merge Cardio via DICOM-SR/HL7), or as a cloud-hosted service with an API for programmatic study submission and result retrieval used by research programs, imaging core labs, and pharma trials (partner-gated; no public API reference is published). Validated in 150+ peer-reviewed publications, cleared in 28+ regulatory markets, and ISO 13485 / ISO 27001:2022, SOC 2 Type II, MDSAP,
  HIPAA, and GDPR compliant. Backed by Partech, Sequoia India, EDBI, and IHH Healthcare.
image: https://us2.ai/favicon.png
layout: provider
modified: '2026-07-21'
name: Us2.ai
nav: Providers
network: true
overview: 'Us2.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Cardiology, Echocardiography, and Artificial Intelligence.


  Us2.ai''s developer surface includes documentation, support, engineering blog, and 16 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 12.1
      score: 30.1
      weight: 0.15
    base: 23.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.18
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 26.2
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
    score: 30.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/us2ai/us2ai-2026-09-02T165223.png
security:
- kind: domain-security
  name: Us2.ai Domain Security
  slug: us2ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Us2.ai Vulnerability Disclosure
  slug: us2ai-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Us2.ai Trust Center
  slug: us2ai-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, ISO 13485, MDSAP, HIPAA, GDPR, NHS DSPT, NHS DTAC
slug: us2ai
tags:
- Company
- Healthcare
- Cardiology
- Echocardiography
- Artificial Intelligence
- Medical Imaging
- DICOM
- Diagnostics
website: https://us2.ai/
---

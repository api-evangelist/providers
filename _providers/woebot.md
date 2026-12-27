---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Gated partner API library for integrating the Woebot Health Platform into a partner's digital front door, EMR, or care pathway. Supports transmission of aggregated data including patient-reported outc
  name: Woebot Health Partner API
  slug: partner-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/woebot/plans/woebot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/woebot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/woebot/rate-limits/woebot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/woebot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/woebot/finops/woebot-finops.yml
  title: ''
  type: FinOps
  url: finops/woebot-finops.yml
- group: auth
  href: https://artifacts.apis.io/woebot/security/woebot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/woebot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/woebot/security/woebot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/woebot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/woebot/security/woebot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/woebot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://woebothealth.com
- group: other
  title: ''
  type: Solutions
  url: https://woebothealth.com/solution/
- group: other
  title: ''
  type: Research
  url: https://woebothealth.com/research/
- group: build
  title: ''
  type: ClinicalEvidence
  url: https://woebothealth.com/clinical-evidence/
- group: other
  title: ''
  type: ForProviders
  url: https://woebothealth.com/providers/
- group: other
  title: ''
  type: ForPayers
  url: https://woebothealth.com/payers/
- group: other
  title: ''
  type: ForEmployers
  url: https://woebothealth.com/employers/
- group: company
  title: ''
  type: About
  url: https://woebothealth.com/about/
- group: company
  title: ''
  type: Newsroom
  url: https://woebothealth.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://woebothealth.com/blog/
- group: company
  title: ''
  type: Careers
  url: https://woebothealth.com/careers/
- group: auth
  title: ''
  type: TrustCenter
  url: https://woebothealth.com/trust/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://woebothealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://woebothealth.com/terms-of-service/
- group: operate
  title: ''
  type: Contact
  url: https://woebothealth.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/woebothealth
- group: company
  title: ''
  type: Twitter
  url: https://x.com/woebothealth
- group: commercial
  href: https://artifacts.apis.io/woebot/terms/woebot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/woebot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/woebot/privacy/woebot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/woebot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/woebot/compliance/woebot-compliance.yml
  title: ''
  type: Attestations
  url: compliance/woebot-compliance.yml
- group: other
  href: https://artifacts.apis.io/woebot/eligibility/woebot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/woebot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/woebot/ai-preferences/woebot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/woebot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/woebot/data-license/woebot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/woebot-data-license.yml
created: '2026-05-23'
description: Woebot Health is a clinical mental health company founded in 2017 by Dr. Alison Darcy that delivers an AI-powered, CBT-based conversational agent ("Woebot") for evidence-based mental health support. The company operates an enterprise (B2B) model, partnering with health systems, payers, employers, and providers to embed Woebot into existing care pathways and digital front doors. The Woebot Health Platform offers a partner API library for transmitting aggregated, validated patient-reported outcomes (PHQ-8/PHQ-9, engagement, satisfaction, topic modeling) into EMRs and value-based care workflows. The partner API is gated to enterprise customers — there is no public REST API, OpenAPI specification, or self-serve developer portal.
finops:
- has_sources: false
  method: generated
  name: Woebot Health Finops
  primary_unit: ''
  service_category: API
  slug: woebot-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/woebot.png
layout: provider
modified: '2026-05-23'
name: Woebot Health
nav: Providers
network: true
overview: 'Woebot Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mental Health, Digital Therapeutics, CBT, Chatbots, and Clinical.


  Woebot Health''s developer surface includes engineering blog and 28 more developer resources.'
plans:
- name: Woebot Health Plans Pricing
  plan_count: 1
  slug: woebot-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Woebot Health Rate Limits
  slug: woebot-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 12.1
      score: 16.7
      weight: 0.15
    base: 19.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.74
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 19.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/woebot/woebot-2026-06-20T201534.png
security:
- kind: domain-security
  name: Woebot Health Domain Security
  slug: woebot-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Woebot Health Vulnerability Disclosure
  slug: woebot-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Woebot Health Trust Center
  slug: woebot-trust-center
  summary_line: HIPAA, GDPR
slug: woebot
tags:
- Mental Health
- Digital Therapeutics
- CBT
- Chatbots
- Clinical
- Healthcare
- B2B
- Enterprise
website: https://woebothealth.com
---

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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/august-ai/llms/august-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/august-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/august-ai/hosts/august-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/august-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/august-ai/vendors/august-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/august-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.meetaugust.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.meetaugust.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meetaugust.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meetaugust.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.meetaugust.ai/
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/august-your-24-7-health-ai/id6746088428
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.augustai.mobileapp
- group: auth
  href: https://artifacts.apis.io/august-ai/security/august-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/august-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/august-ai/terms/august-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/august-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/august-ai/privacy/august-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/august-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/august-ai/eligibility/august-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/august-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/august-ai/ai-preferences/august-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/august-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/august-ai/data-license/august-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/august-ai-data-license.yml
coverage:
  detail: August AI does not publish a developer API or public API documentation.
  evidence:
  - status: 200
    url: https://www.meetaugust.ai/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: August AI is a consumer health-AI companion that helps people understand their symptoms, lab reports, prescriptions, and medications, and connects them to licensed physicians through asynchronous, chat-based telehealth visits. Founded in 2022 by Anuruddh Mishra after a four-month misdiagnosis, August operates as a 24/7 health assistant available on iOS, Android, and WhatsApp, storing lab reports and conversation history in long-term memory to deliver personalized guidance. The service pairs a free AI symptom-assessment experience with paid online doctor consultations from board-certified MDs licensed across all 50 US states. August reports serving millions of users across 160+ countries in 30+ languages, and publishes medical benchmarks including 100% accuracy on the USMLE, 97.4% on MedQA, 99.4% on lab-report document processing, and 100% precision/recall on emergency escalation. It is backed by Accel and Claypond Capital. August is a consumer application and does not currently
  publish a developer API, SDK, or developer portal.
image: https://www.meetaugust.ai/og-image.png
layout: provider
modified: '2026-07-18'
name: August AI
nav: Providers
network: true
overview: 'August AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Health, Telehealth, and Healthcare.


  August AI''s developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 12.1
      score: 6.7
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.71
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/august-ai/august-ai-2026-07-25T201719.png
security:
- kind: domain-security
  name: August AI Domain Security
  slug: august-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: august-ai
tags:
- Company
- Artificial Intelligence
- Health
- Telehealth
- Healthcare
- Health AI
- Medical
- Consumer Health
- Symptom Checker
- WhatsApp
website: https://www.meetaugust.ai/
---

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
- group: auth
  href: https://artifacts.apis.io/validit/security/validit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/validit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://validit.ai/
- group: company
  title: ''
  type: Blog
  url: https://validit.ai/latest-news/
- group: company
  title: ''
  type: BlogRSS
  url: https://validit.ai/feed/
- group: operate
  title: ''
  type: FAQ
  url: https://validit.ai/faq/
- group: operate
  title: ''
  type: Support
  url: https://validit.ai/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ValidItAi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/validitai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://validit.ai/terms-of-use-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://validit.ai/privacy-policy/
- group: design
  href: https://artifacts.apis.io/validit/conformance/validit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/validit-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://validit.ai/faq/
- group: agent
  href: https://artifacts.apis.io/validit/llms/validit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/validit-llms.txt
- group: commercial
  href: https://artifacts.apis.io/validit/terms/validit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/validit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/validit/privacy/validit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/validit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/validit/compliance/validit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/validit-compliance.yml
- group: other
  href: https://artifacts.apis.io/validit/eligibility/validit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/validit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/validit/ai-preferences/validit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/validit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/validit/data-license/validit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/validit-data-license.yml
created: '2026-07-17'
description: Valid.it (Validit.ai) is an AI-based fraud prevention SaaS that lets enterprises, governments, and financial institutions validate users' statements remotely and in real time through a standard smartphone, laptop, or tablet camera. Its patented physio-behavioral AI combines computer vision, signal processing, and PPG bio-signal analytics to detect deepfakes, synthetic identities, and deceptive intent across onboarding, KYC/AML, insurance claim verification, security vetting, and HR screening — delivered as a standalone web-based solution or via API integration. A Techstars portfolio company; no public developer portal or API documentation is published.
image: https://validit.ai/wp-content/uploads/2022/04/cropped-logo2-1.png
layout: provider
modified: '2026-07-21'
name: Valid.it
nav: Providers
network: true
overview: 'Valid.it is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fraud Prevention, Identity Verification, Deepfake Detection, and Deception Detection.


  Valid.it''s developer surface includes engineering blog, FAQ, support, and 16 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.43
      facet: regulatory
      mean: 17.9
      score: 15.0
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.83
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: CA
      standard: pipeda
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: JP
      standard: appi
    - jurisdiction: ZA
      standard: popia
    jurisdictions_satisfied: 4
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/validit/validit-2026-09-02T165328.png
security:
- kind: domain-security
  name: Valid.it Domain Security
  slug: validit-domain-security
  summary_line: TLSv1.3
slug: validit
tags:
- Company
- Fraud Prevention
- Identity Verification
- Deepfake Detection
- Deception Detection
- Artificial Intelligence
- KYC
- Security
website: https://validit.ai/
---

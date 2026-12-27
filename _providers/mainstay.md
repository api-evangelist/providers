---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AdmitHub/Mainstay REST API v1.0 for syncing student and employee records and engagement data between Mainstay and external systems, with Bearer API-token authentication.
  name: Mainstay API
  slug: mainstay-api
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://mainstay.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.mainstay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.api.mainstay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.mainstay.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.mainstay.com/
- group: operate
  title: ''
  type: Support
  url: https://support.mainstay.com/
- group: company
  title: ''
  type: Blog
  url: https://mainstay.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AdmitHub
- group: start
  title: ''
  type: Login
  url: https://app.mainstay.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mainstay.com/termsofuse/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mainstay.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://mainstay.com/security/
- group: auth
  href: https://artifacts.apis.io/mainstay/authentication/mainstay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mainstay-authentication.yml
- group: design
  href: https://artifacts.apis.io/mainstay/conventions/mainstay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mainstay-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mainstay/security/mainstay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mainstay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mainstay/security/mainstay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mainstay-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/mainstay/llms/mainstay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mainstay-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mainstay/terms/mainstay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mainstay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mainstay/privacy/mainstay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mainstay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mainstay/eligibility/mainstay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mainstay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mainstay/ai-preferences/mainstay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mainstay-ai-preferences.yml
created: '2026-07-17'
description: Mainstay (formerly AdmitHub) is a student engagement platform for higher education that delivers human-centered, AI-enhanced conversational coaching to students via SMS text messaging, live chat, web chat, and social messaging. Grounded in behavioral science research, its two-way messaging assistant nudges students through enrollment, registration, financial aid, and academic milestones while giving institutional staff insights and tools to improve engagement, persistence, and outcomes. Mainstay is a Techstars portfolio company. It publishes an API-token authenticated REST API (v1.0, base URL https://api.admithub.com) documented at docs.api.mainstay.com, used to sync student and employee records and engagement data between Mainstay and external systems; tokens are generated from the Mainstay dashboard and presented as Bearer credentials.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mainstay.png
layout: provider
modified: '2026-10-06'
name: Mainstay
nav: Providers
network: true
overview: 'Mainstay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Higher Education, and Conversational AI.


  Mainstay''s developer surface includes documentation, API reference, support, engineering blog, authentication, and 16 more developer resources.'
random_paper: 30
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    base: 27.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.63
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 27.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mainstay/mainstay-2026-07-25T225921.png
security:
- kind: authentication
  name: Mainstay Authentication
  slug: mainstay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mainstay Domain Security
  slug: mainstay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mainstay Trust Center
  slug: mainstay-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, GDPR
slug: mainstay
tags:
- Company
- Education
- EdTech
- Higher Education
- Conversational AI
- Student Engagement
- Chatbots
- Messaging
website: https://www.mainstay.com/
---

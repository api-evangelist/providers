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
- description: Partner-gated API surface exposing Ethos's underwriting and interview engines. Partners can retrieve customized quotes, conduct interviews and instant underwriting, collect required policy and billing
  name: Ethos Partnership API
  slug: ethos-partnership-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.ethos.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ethos.com/api/
- group: company
  title: ''
  type: Blog
  url: https://www.ethos.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.ethos.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ethos.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.ethoslife.com/policies
- group: start
  title: ''
  type: Login
  url: https://app.ethos.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getethos
- group: agent
  href: https://artifacts.apis.io/ethos/llms/ethos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ethos-llms.txt
- group: auth
  href: https://artifacts.apis.io/ethos/authentication/ethos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ethos-authentication.yml
- group: design
  href: https://artifacts.apis.io/ethos/conventions/ethos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ethos-conventions.yml
- group: design
  href: https://artifacts.apis.io/ethos/conformance/ethos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ethos-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ethos/security/ethos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ethos-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://techandethos.medium.com/feed
- group: commercial
  href: https://artifacts.apis.io/ethos/terms/ethos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ethos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ethos/privacy/ethos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ethos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ethos/eligibility/ethos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ethos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ethos/ai-preferences/ethos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ethos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ethos/data-license/ethos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ethos-data-license.yml
created: '2026-07-17'
description: Ethos (Ethos Technologies Inc.) is a modern online life insurance platform founded in 2016 that lets eligible applicants get covered in as little as ten minutes without a medical exam, with coverage up to $3 million. Ethos offers term life, whole life, Indexed Universal Life (IUL), final expense, and guaranteed-issue policies through multiple top-rated carriers, plus wills, trusts, and estate-planning services. Beyond its direct-to-consumer and agent channels, Ethos exposes its underwriting and interview engines to enterprise partners through a set of partnership APIs, allowing partners to retrieve customized quotes, run instant interviews and underwriting, collect policy and billing information, and generate signed policy documents while keeping their own branding and UX. The partner API is gated behind a bearer token generated from a partner API key and tied to an individual application session.
image: https://res.cloudinary.com/getethos/image/upload/v1565983195/00_CMS/Ethos_Life_Insurance_y3fyg1.png
layout: provider
modified: '2026-07-19'
name: Ethos
nav: Providers
network: true
overview: 'Ethos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Life Insurance, Insurtech, and Underwriting.


  Ethos'' developer surface includes engineering blog, support, authentication, and 16 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.17
      facet: regulatory
      mean: 16.6
      score: 15.5
      weight: 0.15
    base: 21.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.45
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 21.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ethos/ethos-2026-07-25T213654.png
security:
- kind: authentication
  name: Ethos Authentication
  slug: ethos-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ethos Domain Security
  slug: ethos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ethos
tags:
- Company
- Insurance
- Life Insurance
- Insurtech
- Underwriting
- Financial Services
- Estate Planning
- Partnership API
- Fintech
- Digital
website: https://www.ethos.com
---

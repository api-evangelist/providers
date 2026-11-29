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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 35
  human_in_the_loop: 6
  name: AnyTax Agentic Access
  operation_count: 65
  slug: anytax-agentic-access
  summary_line: 65 operations · 35 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: The Country API API from AnyTax — 1 operation(s) for country api.
  name: AnyTax Country API
  slug: anytax-country-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: The EÜR API API from AnyTax — 2 operation(s) for eür api.
  name: AnyTax EÜR API
  slug: anytax-e-r-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: The ELSTER Import API API from AnyTax — 4 operation(s) for elster import api.
  name: AnyTax ELSTER Import API
  slug: anytax-elster-import-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: The Estimator API from AnyTax — 2 operation(s) for estimator.
  name: AnyTax Estimator API
  slug: anytax-estimator-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: 'Tax filing lifecycle management: create, retrieve, clone filings and manage filing sections with progress tracking.'
  name: AnyTax Filing API
  slug: anytax-filing-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: Pre-filing eligibility questionnaire, computed server-side. Callable either from your own backend pre-signup (partner bearer token from POST /api/v1/partner/token) or by a logged-in end user (their ow
  name: AnyTax Filing Eligibility Check API
  slug: anytax-filing-eligibility-check-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: 'Questionnaire structure: retrieve hierarchical section trees with completion status for filing navigation.'
  name: AnyTax Navigation API
  slug: anytax-navigation-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: Server-side endpoints to provision and authenticate your end users against your AnyTax partner tenant. Use these to embed tax filing capabilities into your product; all other public APIs are called wi
  name: AnyTax Partner platform API
  slug: anytax-partner-platform-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: The Public API API from AnyTax — 2 operation(s) for public api.
  name: AnyTax Public API
  slug: anytax-public-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: 'Question navigation and retrieval: fetch questions by section, get next unanswered question, and traverse the questionnaire flow.'
  name: AnyTax Question API
  slug: anytax-question-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: 'Tax scenario discovery: list available tax scenarios with their section structure for a given tax year.'
  name: AnyTax Scenario API
  slug: anytax-scenario-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: 'Tax saving tips: retrieve filing-specific tips whose visibility is determined by JEXL expressions over answer values.'
  name: AnyTax Tax Saving Tip API
  slug: anytax-tax-saving-tip-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: 'User profile and settings management: retrieve and update user information and preferences.'
  name: AnyTax User API
  slug: anytax-user-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: 'Wage tax certificate processing: parse and extract data from uploaded Lohnsteuerbescheinigung PDFs.'
  name: AnyTax Wage Tax API
  slug: anytax-wage-tax-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: 'Answer persistence: submit, update, and retrieve user answers for tax filing questions.'
  name: AnyTax Answer API
  slug: anytax-answer-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: 'User authentication endpoints: registration, login with OTP verification, password reset, token refresh, and session management.'
  name: AnyTax Auth API
  slug: anytax-auth-api-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/anytax/agentic-access/anytax-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anytax-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/anytax/rules/anytax-rules.yml
  title: ''
  type: Spectral
  url: rules/anytax-rules.yml
- group: design
  href: https://artifacts.apis.io/anytax/json-ld/anytax-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anytax-context.jsonld
- group: design
  href: https://artifacts.apis.io/anytax/vocabulary/anytax-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anytax-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anytax/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anytax/data-model/anytax-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anytax-data-model.yml
- group: design
  href: https://artifacts.apis.io/anytax/errors/anytax-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anytax-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anytax/conformance/anytax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anytax-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anytax/llms/anytax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anytax-llms.txt
- group: build
  href: https://artifacts.apis.io/anytax/packages/anytax-packages.yml
  title: ''
  type: SDKs
  url: packages/anytax-packages.yml
- group: build
  href: https://artifacts.apis.io/anytax/packages/anytax-packages.yml
  title: ''
  type: Packages
  url: packages/anytax-packages.yml
- group: auth
  href: https://artifacts.apis.io/anytax/authentication/anytax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anytax-authentication.yml
- group: agent
  href: https://artifacts.apis.io/anytax/well-known/anytax-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anytax-well-known.yml
- group: other
  href: https://artifacts.apis.io/anytax/hosts/anytax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anytax-hosts.yml
- group: other
  href: https://artifacts.apis.io/anytax/vendors/anytax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anytax-vendors.yml
- group: auth
  href: https://artifacts.apis.io/anytax/security/anytax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anytax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anytax.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.anytax.io/
- group: company
  title: ''
  type: About
  url: https://www.anytax.io/about
- group: other
  title: ''
  type: Product
  url: https://www.anytax.io/product
- group: operate
  title: ''
  type: FAQ
  url: https://www.anytax.io/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anytax.io/legal-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anytax.io/legal-data
- group: commercial
  href: https://artifacts.apis.io/anytax/terms/anytax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anytax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anytax/privacy/anytax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anytax-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anytax/eligibility/anytax-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anytax-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anytax/ai-preferences/anytax-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anytax-ai-preferences.yml
created: '2026-10-15'
description: AnyTax provides API‑driven tax solutions, offering tax filing, estimation, and planning services through a white‑label integration. Their platform enables banks, financial advisors, and fintechs to embed tax calculations via REST APIs or SDKs, supporting individuals, freelancers, and small businesses. The service focuses on seamless data connectivity, compliance, and customizable tax products, aiming to make tax processes accessible and automated for any financial platform.
image: https://cdn.prod.website-files.com/662904d77100f5a8a3435c37/69018578ea76ff3748606b6f_anytax-logo-Symbol_256.jpg
json_schemas:
- name: CurrentQuestionDto
  property_count: 9
  slug: anytax-current-question-dto
- name: EurAnswerDto
  property_count: 20
  slug: anytax-eur-answer-dto
- name: EvaluateEligibilityResponseDto
  property_count: 6
  slug: anytax-evaluate-eligibility-response-dto
- name: FilingResponseDto
  property_count: 14
  slug: anytax-filing-response-dto
- name: QuestionDto
  property_count: 8
  slug: anytax-question-dto
- name: UserSettingsDto
  property_count: 16
  slug: anytax-user-settings-dto
jsonld:
- class_count: 120
  name: Anytax Context
  property_count: 331
  slug: anytax-context
layout: provider
modified: '2026-10-15'
name: AnyTax
nav: Providers
network: true
overview: 'AnyTax publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Country API, EÜR API, ELSTER Import API, and 13 more. Tagged areas include Fintech, Tax, Integration, Banking, and Tax Planning.


  The AnyTax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AnyTax''s developer surface includes authentication, documentation, FAQ, and 24 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: AnyTax API Rules
  rule_count: 56
  severity_counts:
    error: 45
    hint: 0
    info: 5
    warn: 6
  slug: anytax-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 20.4
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 37.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.01
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 30.4
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/anytax/anytax-2026-11-03T120901.png
security:
- kind: authentication
  name: AnyTax Authentication
  slug: anytax-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: AnyTax Domain Security
  slug: anytax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: anytax-create-and-confirm-filing
  slug: anytax-create-and-confirm-filing
- name: anytax-import-wage-certificates
  slug: anytax-import-wage-certificates
- name: anytax-save-and-add-repeatable-answer
  slug: anytax-save-and-add-repeatable-answer
slug: anytax
tags:
- Fintech
- Tax
- Integration
- Banking
- Tax Planning
- White Label
- Compliance
website: https://anytax.io/
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 6
  name: AnyTax Agentic Access
  operation_count: 65
  slug: anytax-agentic-access
  summary_line: 65 operations · 35 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: The Country API from AnyTax.
  name: AnyTax Country API
  slug: anytax-country-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: The ELSTER Import API from AnyTax.
  name: AnyTax ELSTER Import API
  slug: anytax-elster-import-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: The Estimator API from AnyTax.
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
  description: The Public API from AnyTax.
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
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: The EÜR API API from AnyTax, for eür api.
  name: AnyTax EÜR API
  slug: anytax-eur-api-api
- baseURL: https://api.anytax.io
  baseurl_source: declared
  description: The Supporting documents API from AnyTax, for supporting documents.
  name: AnyTax Supporting documents API
  slug: anytax-supporting-documents-api
artifact_total: 44
common:
- group: other
  href: https://artifacts.apis.io/anytax/capabilities/anytax-capability-edges.yml
  title: AnyTax Business Capability Map
  type: CapabilityMap
  url: capabilities/anytax-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/anytax/rate-limits/anytax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anytax-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/anytax/changelog/anytax-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anytax-changelog.yml
- group: design
  href: https://artifacts.apis.io/anytax/conventions/anytax-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/anytax-conventions.yml
- group: design
  href: https://artifacts.apis.io/anytax/conventions/anytax-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anytax-conventions.yml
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
  url: https://api.anytax.io/v1
- group: company
  title: ''
  type: About
  url: https://www.anytax.io/about
- group: other
  title: ''
  type: Product
  url: https://www.anytax.io/product
- group: other
  title: ''
  type: UseCases
  url: https://www.anytax.io/use-cases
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
- group: docs
  title: ''
  type: APIReference
  url: https://api.anytax.io/v1
- group: build
  title: ''
  type: Integration
  url: https://www.anytax.io/integration
created: '2026-10-15'
description: AnyTax is a German white-label tax platform that lets banks, financial advisors and fintechs embed income-tax filing, estimation and planning into their own products. Its public REST API (base https://api.anytax.io) covers partner user provisioning and SSO, filing lifecycle, questionnaire scenarios, questions and answers, ELSTER import, wage tax certificate parsing, EÜR, supporting documents, tax-saving tips and eligibility checks, documented in an API reference at https://api.anytax.io/v1 with an OpenAPI and llms.txt.
image: https://cdn.prod.website-files.com/662904d77100f5a8a3435c37/69018578ea76ff3748606b6f_anytax-logo-Symbol_256.jpg
json_schemas:
- name: ApiMeta
  property_count: 2
  slug: anytax-api-meta
- name: AuthCurrentUserResponseDto
  property_count: 8
  slug: anytax-auth-current-user-response-dto
- name: AuthOtpSentResponseDto
  property_count: 4
  slug: anytax-auth-otp-sent-response-dto
- name: AuthPasswordChangedResponseDto
  property_count: 4
  slug: anytax-auth-password-changed-response-dto
- name: CurrentQuestionDto
  property_count: 9
  slug: anytax-current-question-dto
- name: EurAnswerDto
  property_count: 20
  slug: anytax-eur-answer-dto
- name: EvaluateEligibilityResponseDto
  property_count: 6
  slug: anytax-evaluate-eligibility-response-dto
- name: FilingDocumentDownloadResponseDto
  property_count: 2
  slug: anytax-filing-document-download-response-dto
- name: FilingDocumentListResponseDto
  property_count: 2
  slug: anytax-filing-document-list-response-dto
- name: FilingDocumentSubmissionListResponseDto
  property_count: 2
  slug: anytax-filing-document-submission-list-response-dto
- name: FilingDocumentSubmissionResponseDto
  property_count: 2
  slug: anytax-filing-document-submission-response-dto
- name: FilingResponseDto
  property_count: 14
  slug: anytax-filing-response-dto
- name: QuestionDto
  property_count: 8
  slug: anytax-question-dto
- name: RegisterDto
  property_count: 5
  slug: anytax-register-dto
- name: ResetPasswordDto
  property_count: 2
  slug: anytax-reset-password-dto
- name: ResetPasswordWithOtpDto
  property_count: 3
  slug: anytax-reset-password-with-otp-dto
- name: SubmitFilingDocumentsDto
  property_count: 2
  slug: anytax-submit-filing-documents-dto
- name: UserSettingsDto
  property_count: 16
  slug: anytax-user-settings-dto
jsonld:
- class_count: 120
  name: Anytax Context
  property_count: 331
  slug: anytax-context
layout: provider
modified: '2026-12-02'
name: AnyTax
nav: Providers
network: true
overview: 'AnyTax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Country API, ELSTER Import API, Estimator API, and 14 more. Tagged areas include Company, Fintech, Tax, Integration, and Banking.


  The AnyTax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AnyTax''s developer surface includes changelog, authentication, documentation, FAQ, API reference, and 30 more developer resources.'
random_paper: 21
rate_limits:
- limit_count: 4
  name: AnyTax Rate Limits
  slug: anytax-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: AnyTax API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 6
  slug: anytax-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 46.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.87
  coverage:
    artifact_dirs: 32
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  url: https://artifacts.apis.io/anytax/skills/anytax-create-and-confirm-filing.md
- name: anytax-import-wage-certificates
  slug: anytax-import-wage-certificates
  url: https://artifacts.apis.io/anytax/skills/anytax-import-wage-certificates.md
- name: anytax-save-and-add-repeatable-answer
  slug: anytax-save-and-add-repeatable-answer
  url: https://artifacts.apis.io/anytax/skills/anytax-save-and-add-repeatable-answer.md
slug: anytax
tags:
- Company
- Fintech
- Tax
- Integration
- Banking
- Tax Planning
- White Label
- Compliance
website: https://anytax.io/
---

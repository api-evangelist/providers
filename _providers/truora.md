---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Truora Agentic Access
  operation_count: 16
  slug: truora-agentic-access
  summary_line: 16 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.checks.truora.com
  baseurl_source: declared
  description: API-key and web integration token management.
  name: Truora Account API
  phrasing_intents:
  - id: createApiKey
    intent: Issue an API key
    question: How do I get a JWT to authenticate server-to-server calls?
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys are registered on my account?
  - id: deleteApiKey
    intent: Revoke an API key
    question: How do I revoke an API key so it stops authenticating requests?
  phrasing_ops: 3
  slug: truora-account-api
- baseURL: https://api.checks.truora.com
  baseurl_source: declared
  description: Background checks on persons, vehicles, and companies across LatAm.
  name: Truora Checks API
  phrasing_intents:
  - id: createCheck
    intent: Start a background check
    question: How do I run a background check on a person, vehicle or company?
  - id: listChecks
    intent: List background checks
    question: Which background checks have I created?
  - id: getCheck
    intent: Get a background check's status and results
    question: Has my background check finished and what were the results?
  - id: deleteCheck
    intent: Delete a background check
    question: Can I remove a background check record from my account?
  - id: getCheckPdf
    intent: Download a background check summary PDF
    question: Can I get a PDF summarizing the background-check results?
  - id: getCheckVariables
    intent: List findings of a background check
    question: What findings were discovered in a background check?
  - id: getCheckAttachments
    intent: Get supporting documents for a background check
    question: Can I download the certificates and supporting documents found in a background check?
  phrasing_ops: 7
  slug: truora-checks-api
- baseURL: https://api.checks.truora.com
  baseurl_source: declared
  description: Recurring re-checks of previously verified subjects.
  name: Truora Continuous Monitoring API
  phrasing_intents:
  - id: createContinuousCheck
    intent: Set up recurring background monitoring
    question: How do I start recurring background monitoring for a subject?
  - id: listContinuousChecks
    intent: List active continuous checks
    question: Which subjects am I currently monitoring for continuous checks?
  phrasing_ops: 2
  slug: truora-continuous-monitoring-api
- baseURL: https://api.checks.truora.com
  baseurl_source: declared
  description: Web and WhatsApp identity verification processes.
  name: Truora Digital Identity API
  phrasing_intents:
  - id: getProcess
    intent: Check a digital identity verification process
    question: Has the digital identity verification process I started finished?
  - id: getProcessResult
    intent: Get the result of an identity verification process
    question: What was the final decision and supporting evidence for an identity verification process?
  phrasing_ops: 2
  slug: truora-digital-identity-api
- baseURL: https://api.checks.truora.com
  baseurl_source: declared
  description: Document, facial, email, and phone validation (KYC).
  name: Truora Validators API
  phrasing_intents:
  - id: createValidation
    intent: Start a KYC validation
    question: How do I verify a user's identity with a document and face scan?
  - id: getValidation
    intent: Get a validation's status and results
    question: Has a user's document and face scan passed validation?
  phrasing_ops: 2
  slug: truora-validators-api
artifact_total: 29
asyncapis:
- description: ''
  name: Truora Webhooks
  slug: truora-webhooks
collections:
- collection_type: postman
  name: Truora Account API
  slug: postman-truora-account-api
- collection_type: postman
  name: Truora Account Checks API
  slug: postman-truora-checks-api
- collection_type: postman
  name: Truora Account Continuous Monitoring API
  slug: postman-truora-continuous-monitoring-api
- collection_type: postman
  name: Truora Account Digital Identity API
  slug: postman-truora-digital-identity-api
- collection_type: postman
  name: Truora Account Validators API
  slug: postman-truora-validators-api
- collection_type: open
  name: Truora Account API
  slug: open-truora-account-api
- collection_type: open
  name: Truora Account Checks API
  slug: open-truora-checks-api
- collection_type: open
  name: Truora Account Continuous Monitoring API
  slug: open-truora-continuous-monitoring-api
- collection_type: open
  name: Truora Account Digital Identity API
  slug: open-truora-digital-identity-api
- collection_type: open
  name: Truora Account Validators API
  slug: open-truora-validators-api
common:
- group: company
  title: ''
  type: Blog
  url: https://blog.truora.com/es
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.truora.com/es/rss.xml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/truora/overview
- group: agent
  href: https://artifacts.apis.io/truora/agentic-access/truora-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/truora-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/truora/security/truora-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/truora-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/truora/security/truora-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/truora-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/truora/security/truora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truora-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/truora/authentication/truora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truora-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/truora
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truora
- group: company
  title: ''
  type: Website
  url: https://www.truora.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.truora.com/
- group: commercial
  href: https://artifacts.apis.io/truora/plans/truora-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truora-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/truora/rate-limits/truora-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truora-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/truora/finops/truora-finops.yml
  title: ''
  type: FinOps
  url: finops/truora-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.truora.com/en
- group: agent
  href: https://artifacts.apis.io/truora/llms/truora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truora-llms.txt
- group: build
  href: https://artifacts.apis.io/truora/packages/truora-packages.yml
  title: ''
  type: Packages
  url: packages/truora-packages.yml
- group: build
  href: https://artifacts.apis.io/truora/packages/truora-packages.yml
  title: ''
  type: SDKs
  url: packages/truora-packages.yml
- group: auth
  href: https://artifacts.apis.io/truora/scopes/truora-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/truora-scopes.yml
- group: design
  href: https://artifacts.apis.io/truora/conventions/truora-conventions.yml
  title: ''
  type: Conventions
  url: conventions/truora-conventions.yml
- group: design
  href: https://artifacts.apis.io/truora/errors/truora-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/truora-problem-types.yml
- group: design
  href: https://artifacts.apis.io/truora/lifecycle/truora-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/truora-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/truora/conformance/truora-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truora-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.truora.com/en/iso-27001-certification
- group: design
  href: https://artifacts.apis.io/truora/data-model/truora-data-model.yml
  title: ''
  type: DataModel
  url: data-model/truora-data-model.yml
- group: agent
  href: https://artifacts.apis.io/truora/mcp/truora-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/truora-mcp.yml
- group: other
  href: https://artifacts.apis.io/truora/overlays/truora-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/truora-overlay.yaml
- group: design
  href: https://artifacts.apis.io/truora/components/truora-components.yml
  title: ''
  type: Components
  url: components/truora-components.yml
- group: design
  href: https://artifacts.apis.io/truora/asyncapi/truora-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/truora-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/truora/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.truora.com/es/politica-de-seguridad
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.truora.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.truora.com/guides/api_integration_guide/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.truora.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.truora.com/en/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://account.truora.com/account#/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truora.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truora.com/en/integral-privacy-notice
- group: operate
  title: ''
  type: Support
  url: https://www.truora.com/en/contact-sales
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/truora-api-docs/workspace/truora-api-docs
- group: commercial
  href: https://artifacts.apis.io/truora/terms/truora-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/truora-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/truora/privacy/truora-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/truora-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/truora/compliance/truora-compliance.yml
  title: ''
  type: Attestations
  url: compliance/truora-compliance.yml
- group: other
  href: https://artifacts.apis.io/truora/eligibility/truora-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/truora-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/truora/ai-preferences/truora-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/truora-ai-preferences.yml
created: '2026-07-17'
description: Truora is a Latin American identity verification and fraud-prevention platform. Its REST APIs run background checks on people, vehicles, and companies across LatAm, validate documents/faces/email/phone for KYC, and orchestrate web and WhatsApp conversational onboarding flows. All requests authenticate with a Truora-API-Key header.
finops:
- has_sources: true
  method: derived
  name: Truora Finops
  primary_unit: ''
  service_category: ''
  slug: truora-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/truora.png
layout: provider
modified: '2026-10-06'
name: Truora
nav: Providers
network: true
overview: 'Truora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Checks API, Continuous Monitoring API, and 2 more. Tagged areas include Identity Verification, KYC, Background Checks, Fraud Prevention, and Latin America.


  The Truora catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Truora''s developer surface includes engineering blog, authentication, documentation, getting-started guide, API reference, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Truora Plans Pricing
  plan_count: 1
  slug: truora-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Truora Rate Limits
  slug: truora-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Truora API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: truora-rules
scopes:
- name: Truora Scopes
  scope_count: 14
  slug: truora-scopes
  summary_line: 14 scopes · authorizationCode/ciba/refreshToken
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.04
  coverage:
    artifact_dirs: 39
    catalog_earned: 51.5
    catalog_earned_first_party: 8.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 57.1
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/truora/truora-2026-08-17T080431.png
security:
- kind: authentication
  name: Truora Authentication
  slug: truora-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Truora Domain Security
  slug: truora-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Truora Vulnerability Disclosure
  slug: truora-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Truora Trust Center
  slug: truora-trust-center
  summary_line: ISO 27001, ISO 30107, GDPR
skill_count: 3
skills:
- name: Launch and read a Digital Identity / WhatsApp verification process
  slug: truora-digital-identity-process
  url: https://artifacts.apis.io/truora/skills/truora-digital-identity-process.md
- name: Run a KYC document or face validation
  slug: truora-kyc-validation
  url: https://artifacts.apis.io/truora/skills/truora-kyc-validation.md
- name: Run a LatAm background check and read the result
  slug: truora-run-background-check
  url: https://artifacts.apis.io/truora/skills/truora-run-background-check.md
slug: truora
tags:
- Identity Verification
- KYC
- Background Checks
- Fraud Prevention
- Latin America
- WhatsApp
website: https://www.truora.com/
---

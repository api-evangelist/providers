---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Signzy Agentic Access
  operation_count: 6
  slug: signzy-agentic-access
  summary_line: 6 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.signzy.app
  baseurl_source: declared
  description: The Authentication API from Signzy — 2 operation(s) for authentication.
  name: Signzy Authentication API
  phrasing_intents:
  - id: login
    intent: Get an access token for the API
    question: How do I get a short-lived access token to call the Signzy API?
  - id: logout
    intent: Invalidate the current access token
    question: How do I log out and invalidate my current access token?
  phrasing_ops: 2
  slug: signzy-authentication-api
- baseURL: https://api.signzy.app
  baseurl_source: declared
  description: The Banking API from Signzy — 1 operation(s) for banking.
  name: Signzy Banking API
  phrasing_intents:
  - id: getPassbookOtp
    intent: Trigger an OTP for a bank passbook verification
    question: How do I start a bank passbook verification by sending an OTP?
  phrasing_ops: 1
  slug: signzy-banking-api
- baseURL: https://api.signzy.app
  baseurl_source: declared
  description: The Identity (India) API from Signzy — 2 operation(s) for identity (india).
  name: Signzy Identity (India) API
  phrasing_intents:
  - id: verifyAadhaar
    intent: Verify an Indian Aadhaar number
    question: Can I validate an Indian Aadhaar number and get masked demographic details back?
  - id: verifyPan
    intent: Verify an Indian PAN number
    question: Can I check a PAN card number against the income-tax database?
  phrasing_ops: 2
  slug: signzy-identity-india-api
- baseURL: https://api.signzy.app
  baseurl_source: declared
  description: The Identity (US) API from Signzy — 1 operation(s) for identity (us).
  name: Signzy Identity (US) API
  phrasing_intents:
  - id: usDocumentIntelligenceAdvance
    intent: Read and authenticate a US ID image
    question: Can I read a US driver's license image and check its authenticity?
  phrasing_ops: 1
  slug: signzy-identity-us-api
artifact_total: 34
asyncapis:
- description: ''
  name: Signzy Webhooks
  slug: signzy-webhooks
collections:
- collection_type: postman
  name: Signzy Verification Authentication API
  slug: postman-signzy-authentication-api
- collection_type: postman
  name: Signzy Verification Authentication Banking API
  slug: postman-signzy-banking-api
- collection_type: postman
  name: Signzy Verification Authentication Identity (India) API
  slug: postman-signzy-identity-india-api
- collection_type: postman
  name: Signzy Verification Authentication Identity (US) API
  slug: postman-signzy-identity-us-api
- collection_type: open
  name: Signzy Verification Authentication API
  slug: open-signzy-authentication-api
- collection_type: open
  name: Signzy Verification Authentication Banking API
  slug: open-signzy-banking-api
- collection_type: open
  name: Signzy Verification Authentication Identity (India) API
  slug: open-signzy-identity-india-api
- collection_type: open
  name: Signzy Verification Authentication Identity (US) API
  slug: open-signzy-identity-us-api
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.signzy.com/contract360/esign-sdk-setup-guide
- group: design
  href: https://artifacts.apis.io/signzy/rules/signzy-rules.yml
  title: ''
  type: Spectral
  url: rules/signzy-rules.yml
- group: design
  href: https://artifacts.apis.io/signzy/json-ld/signzy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signzy-context.jsonld
- group: design
  href: https://artifacts.apis.io/signzy/vocabulary/signzy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signzy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/signzy/asyncapi/signzy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/signzy-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/signzy/security/signzy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/signzy-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/signzy/hosts/signzy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signzy-hosts.yml
- group: build
  href: https://artifacts.apis.io/signzy/integrations/signzy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/signzy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/signzy/vendors/signzy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signzy-vendors.yml
- group: other
  href: https://artifacts.apis.io/signzy/capabilities/signzy-capability-edges.yml
  title: Signzy Business Capability Map
  type: CapabilityMap
  url: capabilities/signzy-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/signzy/overview
- group: agent
  href: https://artifacts.apis.io/signzy/agentic-access/signzy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signzy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/signzy/security/signzy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/signzy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/signzy/security/signzy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signzy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signzy/security/signzy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signzy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/signzy/authentication/signzy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signzy-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signzy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/signzy
- group: company
  title: ''
  type: Website
  url: https://www.signzy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.signzy.com
- group: commercial
  href: https://artifacts.apis.io/signzy/plans/signzy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signzy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/signzy/rate-limits/signzy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signzy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signzy/finops/signzy-finops.yml
  title: ''
  type: FinOps
  url: finops/signzy-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.signzy.com/blogs
- group: agent
  href: https://artifacts.apis.io/signzy/llms/signzy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signzy-llms.txt
- group: build
  href: https://artifacts.apis.io/signzy/packages/signzy-packages.yml
  title: ''
  type: Packages
  url: packages/signzy-packages.yml
- group: build
  href: https://artifacts.apis.io/signzy/packages/signzy-packages.yml
  title: ''
  type: SDKs
  url: packages/signzy-packages.yml
- group: agent
  href: https://artifacts.apis.io/signzy/well-known/signzy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signzy-well-known.yml
- group: agent
  href: https://artifacts.apis.io/signzy/mcp/signzy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/signzy-mcp.yml
- group: other
  href: https://artifacts.apis.io/signzy/overlays/signzy-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/signzy-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/signzy/conformance/signzy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signzy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/signzy/security/signzy-trust-center.yml
  title: ''
  type: Compliance
  url: security/signzy-trust-center.yml
- group: design
  href: https://artifacts.apis.io/signzy/errors/signzy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signzy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signzy/lifecycle/signzy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/signzy-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.signzy.com
- group: design
  href: https://artifacts.apis.io/signzy/conventions/signzy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signzy-conventions.yml
- group: design
  href: https://artifacts.apis.io/signzy/data-model/signzy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signzy-data-model.yml
- group: start
  href: https://artifacts.apis.io/signzy/sandbox/signzy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/signzy-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/signzy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.signzy.com
- group: docs
  title: ''
  type: APIReference
  url: https://www.signzy.com/us/verification-api-marketplace/
- group: operate
  title: ''
  type: Support
  url: https://www.signzy.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.signzy.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.signzy.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://www.signzy.com/contact
- group: build
  href: https://artifacts.apis.io/signzy/collections/signzy.postman_collection.json
  title: ''
  type: Postman
  url: collections/signzy.postman_collection.json
- group: commercial
  href: https://artifacts.apis.io/signzy/terms/signzy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/signzy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/signzy/privacy/signzy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/signzy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/signzy/compliance/signzy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/signzy-compliance.yml
- group: other
  href: https://artifacts.apis.io/signzy/eligibility/signzy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/signzy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/signzy/ai-preferences/signzy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/signzy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/signzy/data-license/signzy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/signzy-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: OpenAPI spec endpoints return 401 Unauthorized requiring an API key.
  evidence:
  - status: 401
    url: https://api.signzy.app/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Signzy is a global identity verification, KYC, KYB and AML compliance platform founded in Bengaluru, India in 2015. Its API marketplace exposes 240+ bespoke verification building blocks - document OCR, liveness and face match, deepfake detection, Aadhaar/PAN and other India checks, US ID and business verification, AML/sanctions/PEP screening, bank verification, Video KYC and Aadhaar eSign - behind a single token-authenticated REST API across India, the US, the Middle East and APAC.
finops:
- has_sources: true
  method: generated
  name: Signzy Finops
  primary_unit: ''
  service_category: Identity and Compliance
  slug: signzy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/signzy.png
json_schemas:
- name: AadhaarRequest
  property_count: 2
  slug: signzy-aadhaar-request
- name: LoginRequest
  property_count: 2
  slug: signzy-login-request
- name: LoginResponse
  property_count: 4
  slug: signzy-login-response
- name: PanRequest
  property_count: 2
  slug: signzy-pan-request
- name: PassbookOtpRequest
  property_count: 3
  slug: signzy-passbook-otp-request
- name: UsDocumentRequest
  property_count: 4
  slug: signzy-us-document-request
- name: UsDocumentResult
  property_count: 7
  slug: signzy-us-document-result
- name: VerificationResult
  property_count: 3
  slug: signzy-verification-result
jsonld:
- class_count: 8
  name: Signzy Context
  property_count: 26
  slug: signzy-context
layout: provider
modified: '2026-07-17'
name: Signzy
nav: Providers
network: true
overview: 'Signzy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Banking API, Identity (India) API, and 1 more. Tagged areas include Identity Verification, KYC, KYB, AML, and Onboarding.


  The Signzy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Signzy''s developer surface includes getting-started guide, authentication, documentation, engineering blog, sandbox, API reference, support, and 45 more developer resources.'
plans:
- name: Signzy Plans Pricing
  plan_count: 2
  slug: signzy-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: Signzy Rate Limits
  slug: signzy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Signzy API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 1
  slug: signzy-rules
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 57.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.93
  coverage:
    artifact_dirs: 47
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 61.0
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 62.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/signzy/signzy-2026-08-17T081859.png
security:
- kind: authentication
  name: Signzy Authentication
  slug: signzy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Signzy Domain Security
  slug: signzy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Signzy Vulnerability Disclosure
  slug: signzy-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Signzy Trust Center
  slug: signzy-trust-center
  summary_line: ISO 27001, SOC 2, GDPR, FATF-aligned
skill_count: 3
skills:
- name: authenticate-with-signzy
  slug: signzy-authenticate
  url: https://artifacts.apis.io/signzy/skills/signzy-authenticate.md
- name: verify-an-indian-identity-aadhaar-pan
  slug: signzy-verify-india-identity
  url: https://artifacts.apis.io/signzy/skills/signzy-verify-india-identity.md
- name: verify-a-us-identity-document
  slug: signzy-verify-us-document
  url: https://artifacts.apis.io/signzy/skills/signzy-verify-us-document.md
slug: signzy
tags:
- Identity Verification
- KYC
- KYB
- AML
- Onboarding
- Compliance
- RegTech
website: https://www.signzy.com/
---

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
  - sandbox
  - '{''url'': ''https://usesmileid.com'', ''status'': 301, ''note'': ''declared website redirects to https://smile.id/ — a different registrable domain (usesmileid.com -> smile.id), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    consent_identity: signal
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
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Smile Identity Agentic Access
  operation_count: 15
  slug: smile-identity-agentic-access
  summary_line: 15 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.smileidentity.com
  baseurl_source: declared
  description: The Authentication API from Smile Identity — 1 operation(s) for authentication.
  name: Smile Identity Authentication API
  phrasing_intents:
  - id: getV3Token
    intent: Get a short-lived JWT for v3 API calls
    question: How do I get a JWT to authenticate my v3 API requests?
  phrasing_ops: 1
  slug: smile-identity-authentication-api
- baseURL: https://api.smileidentity.com
  baseurl_source: declared
  description: The Biometric Authentication API from Smile Identity — 1 operation(s) for biometric authentication.
  name: Smile Identity Biometric Authentication API
  phrasing_intents:
  - id: v3BiometricAuthentication
    intent: Authenticate a user's selfie biometrically
    question: How do I verify a user by comparing a selfie to their enrolled image?
  phrasing_ops: 1
  slug: smile-identity-biometric-authentication-api
- baseURL: https://api.smileidentity.com
  baseurl_source: declared
  description: The Biometric Enrollment API from Smile Identity — 1 operation(s) for biometric enrollment.
  name: Smile Identity Biometric Enrollment API
  phrasing_intents:
  - id: v3BiometricEnrollment
    intent: Enroll a user's biometric selfie
    question: How do I enroll a user's selfie for future biometric authentication?
  phrasing_ops: 1
  slug: smile-identity-biometric-enrollment-api
- baseURL: https://api.smileidentity.com
  baseurl_source: declared
  description: The Biometric KYC API from Smile Identity — 1 operation(s) for biometric kyc.
  name: Smile Identity Biometric KYC API
  phrasing_intents:
  - id: v3BiometricKycEntry
    intent: Submit a biometric KYC verification
    question: How do I verify a customer's identity with a selfie and liveness check?
  phrasing_ops: 1
  slug: smile-identity-biometric-kyc-api
- baseURL: https://api.smileidentity.com
  baseurl_source: declared
  description: The Callback Replay API from Smile Identity — 1 operation(s) for callback replay.
  name: Smile Identity Callback Replay API
  phrasing_intents:
  - id: replayCallback
    intent: Replay a verification callback
    question: How do I resend the callback for a completed verification?
  phrasing_ops: 1
  slug: smile-identity-callback-replay-api
- baseURL: https://api.smileidentity.com
  baseurl_source: declared
  description: The Document Verification API from Smile Identity — 1 operation(s) for document verification.
  name: Smile Identity Document Verification API
  phrasing_intents:
  - id: v3DocumentVerificationEntry
    intent: Verify a user's identity with a selfie and ID
    question: How do I verify a user's identity by comparing their selfie to their ID photo?
  phrasing_ops: 1
  slug: smile-identity-document-verification-api
- baseURL: https://api.smileidentity.com
  baseurl_source: declared
  description: The Enhanced Document Verification API from Smile Identity — 1 operation(s) for enhanced document verification.
  name: Smile Identity Enhanced Document Verification API
  phrasing_intents:
  - id: v3EnhancedDocumentVerificationEntry
    intent: Verify a user's identity with a selfie and ID
    question: How do I verify a customer's identity by comparing their selfie to their ID photo?
  phrasing_ops: 1
  slug: smile-identity-enhanced-document-verification-api
- baseURL: https://api.smileidentity.com
  baseurl_source: declared
  description: The Enhanced KYC API from Smile Identity — 1 operation(s) for enhanced kyc.
  name: Smile Identity Enhanced KYC API
  phrasing_intents:
  - id: submitEnhancedKyc
    intent: Submit an Enhanced KYC verification
    question: How do I verify a user's national ID against the ID authority?
  phrasing_ops: 1
  slug: smile-identity-enhanced-kyc-api
- baseURL: https://api.smileidentity.com
  baseurl_source: declared
  conformant_ops: 3
  description: The Services API from Smile Identity — 4 operation(s) for services.
  name: Smile Identity Services API
  phrasing_intents:
  - id: getBankCodes
    intent: List bank codes for account verification
    question: Which bank codes can I use for bank-account-based identity verification?
  - id: getSupportedIdTypes
    intent: List KYC ID types and their fields
    question: What ID types can I verify a customer with, and what fields does each need?
  - id: getIdStatus
    intent: Check availability of an ID type in a country
    question: Is the BVN ID type currently available in Nigeria?
  - id: getSupportedDocuments
    intent: List supported identity documents
    question: Which documents can I verify a customer's identity with?
  phrasing_ops: 4
  slug: smile-identity-services-api
- baseURL: https://api.smileidentity.com
  baseurl_source: declared
  description: The Smart Selfie Compare API from Smile Identity — 1 operation(s) for smart selfie compare.
  name: Smile Identity Smart Selfie Compare API
  phrasing_intents:
  - id: v3SmartSelfieCompare
    intent: Compare a selfie against an ID photo
    question: How do I verify a customer's face matches their ID photo?
  phrasing_ops: 1
  slug: smile-identity-smart-selfie-compare-api
- baseURL: https://api.smileidentity.com
  baseurl_source: declared
  description: The Users API from Smile Identity — 1 operation(s) for users.
  name: Smile Identity Users API
  phrasing_intents:
  - id: reportUserFraud
    intent: Flag or clear a user as fraudulent
    question: How do I mark a user as fraudulent after a fake account is caught?
  phrasing_ops: 1
  slug: smile-identity-users-api
- baseURL: https://api.smileidentity.com
  baseurl_source: declared
  description: The Verification Status API from Smile Identity — 1 operation(s) for verification status.
  name: Smile Identity Verification Status API
  phrasing_intents:
  - id: getVerificationStatus
    intent: Check a verification job's status
    question: Has my verification job finished processing?
  phrasing_ops: 1
  slug: smile-identity-verification-status-api
artifact_total: 33
asyncapis:
- description: ''
  name: Smile Identity Verification Webhooks
  slug: smile-identity-verification-webhooks
collections:
- collection_type: open
  name: Smile ID V3 Authentication API
  slug: open-smile-identity-authentication-api
- collection_type: open
  name: Smile ID V3 Authentication Biometric Authentication API
  slug: open-smile-identity-biometric-authentication-api
- collection_type: open
  name: Smile ID V3 Authentication Biometric Enrollment API
  slug: open-smile-identity-biometric-enrollment-api
- collection_type: open
  name: Smile ID V3 Authentication Biometric KYC API
  slug: open-smile-identity-biometric-kyc-api
- collection_type: open
  name: Smile ID V3 Authentication Callback Replay API
  slug: open-smile-identity-callback-replay-api
- collection_type: open
  name: Smile ID V3 Authentication Document Verification API
  slug: open-smile-identity-document-verification-api
- collection_type: open
  name: Smile ID V3 Authentication Enhanced Document Verification API
  slug: open-smile-identity-enhanced-document-verification-api
- collection_type: open
  name: Smile ID V3 Authentication Enhanced KYC API
  slug: open-smile-identity-enhanced-kyc-api
- collection_type: open
  name: Smile ID V3 Authentication Services API
  slug: open-smile-identity-services-api
- collection_type: open
  name: Smile ID V3 Authentication Smart Selfie Compare API
  slug: open-smile-identity-smart-selfie-compare-api
- collection_type: open
  name: Smile ID V3 Authentication Users API
  slug: open-smile-identity-users-api
- collection_type: open
  name: Smile ID V3 Authentication Verification Status API
  slug: open-smile-identity-verification-status-api
common:
- group: other
  href: https://artifacts.apis.io/smile-identity/capabilities/smile-identity-capability-edges.yml
  title: Smile Identity Business Capability Map
  type: CapabilityMap
  url: capabilities/smile-identity-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/smile-identity/overlays/smile-identity-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/smile-identity-v3-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/smile-identity/security/smile-identity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smile-identity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usesmileid.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.usesmileid.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usesmileid.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.usesmileid.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usesmileid.com/getting-started/run-your-first-test-job
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smileidentity
- group: company
  title: ''
  type: Blog
  url: https://usesmileid.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://portal.usesmileid.com
- group: commercial
  title: ''
  type: Pricing
  url: https://usesmileid.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usesmileid.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usesmileid.com/legal/terms-and-conditions
- group: build
  title: ''
  type: Postman
  url: https://docs.usesmileid.com/integration-options/rest-api/postman-collections
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.usesmileid.com/developer-resources/overview/changelog
- group: agent
  href: https://artifacts.apis.io/smile-identity/llms/smile-identity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smile-identity-llms.txt
- group: build
  href: https://artifacts.apis.io/smile-identity/packages/smile-identity-packages.yml
  title: ''
  type: Packages
  url: packages/smile-identity-packages.yml
- group: build
  href: https://artifacts.apis.io/smile-identity/packages/smile-identity-packages.yml
  title: ''
  type: SDKs
  url: packages/smile-identity-packages.yml
- group: auth
  href: https://artifacts.apis.io/smile-identity/authentication/smile-identity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smile-identity-authentication.yml
- group: design
  href: https://artifacts.apis.io/smile-identity/errors/smile-identity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smile-identity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smile-identity/conventions/smile-identity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smile-identity-conventions.yml
- group: design
  href: https://artifacts.apis.io/smile-identity/lifecycle/smile-identity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smile-identity-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smile-identity/asyncapi/smile-identity-verification-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/smile-identity-verification-webhooks.yml
- group: design
  href: https://artifacts.apis.io/smile-identity/conformance/smile-identity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smile-identity-conformance.yml
- group: start
  href: https://artifacts.apis.io/smile-identity/sandbox/smile-identity-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/smile-identity-sandbox.yml
- group: design
  href: https://artifacts.apis.io/smile-identity/components/smile-identity-components.yml
  title: ''
  type: Components
  url: components/smile-identity-components.yml
- group: design
  href: https://artifacts.apis.io/smile-identity/data-model/smile-identity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smile-identity-data-model.yml
- group: operate
  href: https://artifacts.apis.io/smile-identity/changelog/smile-identity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/smile-identity-changelog.yml
- group: agent
  href: https://artifacts.apis.io/smile-identity/mcp/smile-identity-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/smile-identity-mcp.yml
- group: agent
  href: https://artifacts.apis.io/smile-identity/agentic-access/smile-identity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smile-identity-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/smile-identity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/smileidentity/api-reference/blob/ee22a25c4c7b9e433e4fb5422f305b30773a8c2b/.spectral.yaml
created: '2026-07-17'
description: Smile Identity (Smile ID) is Africa's leading digital identity verification, fraud detection, AML and KYC/KYB compliance platform. Its V3 REST API and v12 mobile/web SDKs let businesses onboard and authenticate users across all 54 African countries and beyond, covering thousands of ID types and documents. Products include Biometric KYC, Document Verification, Enhanced Document Verification, Basic and Enhanced KYC, Business Verification (KYB), SmartSelfie registration/authentication/compare, phone and address verification, and AML monitoring. Verifications run against government and institutional data sources, with passive/active liveness, and results delivered synchronously and via asynchronous callback webhooks.
image: https://cdn.prod.website-files.com/69cecfcd51ce55fce000c092/6a198a55c9d40279f94b33a4_Smile-Favicon.png
layout: provider
modified: '2026-07-21'
name: Smile Identity
nav: Providers
network: true
overview: 'Smile Identity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Authentication API, Biometric Authentication API, Biometric Enrollment API, and 9 more. Tagged areas include Company, Identity Verification, KYC, KYB, and Biometrics.


  The Smile Identity catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Smile Identity''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, pricing, changelog, and 26 more developer resources.'
random_paper: 17
rules:
- authorship: provider
  effective_rule_count: 42
  extends:
  - spectral:oas
  name: Smile Identity — api reference rules
  rule_count: 1
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 1
  slug: smile-identity-api-reference-spectral-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 17.9
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 45.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.69
  coverage:
    artifact_dirs: 32
    catalog_earned: 52.0
    catalog_earned_first_party: 15.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 50.0
    contract_quality: 57.7
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/smile-identity/smile-identity-2026-08-17T081942.png
security:
- kind: authentication
  name: Smile Identity Authentication
  slug: smile-identity-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Smile Identity Domain Security
  slug: smile-identity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Run a Biometric KYC verification
  slug: smile-identity-biometric-kyc
  url: https://artifacts.apis.io/smile-identity/skills/smile-identity-biometric-kyc.md
- name: Run a Document Verification
  slug: smile-identity-document-verification
  url: https://artifacts.apis.io/smile-identity/skills/smile-identity-document-verification.md
- name: Run an Enhanced KYC (no-biometrics) verification
  slug: smile-identity-enhanced-kyc
  url: https://artifacts.apis.io/smile-identity/skills/smile-identity-enhanced-kyc.md
- name: Enroll and authenticate a user with SmartSelfie
  slug: smile-identity-smartselfie-auth
  url: https://artifacts.apis.io/smile-identity/skills/smile-identity-smartselfie-auth.md
slug: smile-identity
tags:
- Company
- Identity Verification
- KYC
- KYB
- Biometrics
- Liveness Detection
- Document Verification
- AML
- Fraud Prevention
- Compliance
- Onboarding
- Africa
website: https://usesmileid.com
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Authologic Agentic Access
  operation_count: 14
  slug: authologic-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 1
apis:
- description: The Authologic Identity API enables businesses to initiate identity verification processes and receive results programmatically. Supports document verification, eID, Bank ID, and biometric liveness ch
  name: Authologic Identity API
  slug: authologic-identity-api
- description: The Authologic Data Verification API enables verification of personal data against authoritative sources including government databases and credit bureaus.
  name: Authologic Data Verification API
  slug: authologic-data-verification-api
- description: The Authologic Enquiry API enables background checks and identity enquiries against national and international data sources for enhanced due diligence.
  name: Authologic Enquiry API
  slug: authologic-enquiry-api
- baseURL: https://api.authologic.com
  baseurl_source: declared
  description: 4. Advanced methods.
  name: Authologic Advanced API
  phrasing_intents:
  - id: deleteConversation
    intent: Block or delete a verification conversation
    question: How do I expire a verification process so the user is redirected?
  phrasing_ops: 1
  slug: authologic-advanced-api
- baseURL: https://api.authologic.com
  baseurl_source: declared
  description: '7. Product: Affordability assessment'
  name: Authologic Affordability assessment API
  phrasing_intents:
  - id: getAffordability
    intent: Get affordability assessment info for a conversation
    question: How do I see the affordability assessment settings for a conversation?
  phrasing_ops: 1
  slug: authologic-affordability-assessment-api
- baseURL: https://api.authologic.com
  baseurl_source: declared
  description: The Authologic AML API enables Anti-Money Laundering screening combined with identity verification in a single integrated flow for KYC/AML compliance.
  name: Authologic AML API
  phrasing_intents:
  - id: getAMLList
    intent: Get AML list results for a conversation
    question: What did the AML lists find about the user in a conversation?
  - id: cancelAMLSubscription
    intent: Stop AML monitoring for a conversation
    question: How do I stop AML monitoring for a conversation?
  phrasing_ops: 2
  slug: authologic-aml-api
- baseURL: https://api.authologic.com
  baseurl_source: declared
  description: '2. Product: Bank Transactions'
  name: Authologic Bank API
  phrasing_intents:
  - id: getBankTransactions
    intent: List a user's bank transactions
    question: How do I see the transactions a user shared in a conversation?
  - id: getBankTransactionsStats
    intent: Get statistics on shared bank transactions
    question: What statistics are available for the bank transactions a user shared?
  - id: getBankTransactionsAccounts
    intent: List accounts whose transactions were shared
    question: Which bank accounts did the user share transactions from?
  phrasing_ops: 3
  slug: authologic-bank-api
- baseURL: https://api.authologic.com
  baseurl_source: declared
  description: 1. Base Methods needed for the verification process.
  name: Authologic Conversation API
  phrasing_intents:
  - id: createConversation
    intent: Start a user identity verification
    question: How do I start a user identity verification process?
  - id: getConversation
    intent: Get a verification process's status
    question: Has the user finished their identity verification?
  phrasing_ops: 2
  slug: authologic-conversation-api
- baseURL: https://api.authologic.com
  baseurl_source: declared
  description: '8. Product: Database Verification'
  name: Authologic Database Verification API
  phrasing_intents:
  - id: getDbV
    intent: Get database verification results for a conversation
    question: What did the database verification find for a conversation?
  phrasing_ops: 1
  slug: authologic-database-verification-api
- baseURL: https://api.authologic.com
  baseurl_source: declared
  description: 6. Enterprise Integration
  name: Authologic Enterprise Integration API
  phrasing_intents:
  - id: nextStep
    intent: Submit user input to the next verification step
    question: How do I send the user's input to the next page of an identity verification flow?
  - id: currentStep
    intent: Get the current verification step
    question: What page is the user on in an identity verification flow?
  phrasing_ops: 2
  slug: authologic-enterprise-integration-api
- baseURL: https://api.authologic.com
  baseurl_source: declared
  description: '5. Advanced: Metadata'
  name: Authologic Metadata API
  phrasing_intents:
  - id: getMetadata
    intent: Get identity metadata from a verification conversation
    question: What information was collected during a user's identity verification?
  - id: getMedia
    intent: Download a media file from a verification conversation
    question: How do I download the photo or video a user uploaded during identity verification?
  phrasing_ops: 2
  slug: authologic-metadata-api
artifact_total: 40
asyncapis:
- description: ''
  name: Authologic Callbacks Webhooks
  slug: authologic-callbacks-webhooks
common:
- group: other
  href: https://artifacts.apis.io/authologic/capabilities/authologic-capability-edges.yml
  title: Authologic Business Capability Map
  type: CapabilityMap
  url: capabilities/authologic-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/authologic/overlays/authologic-customer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/authologic-customer-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/authologic/agentic-access/authologic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/authologic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/authologic/security/authologic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/authologic-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/authologic
- group: company
  title: ''
  type: Website
  url: https://authologic.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.authologic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.authologic.com/docs/developer-documentation/integration-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.authologic.com/docs/developer-documentation/integration-overview
- group: company
  title: ''
  type: Blog
  url: https://authologic.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://omnipanel.authologic.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://authologic.com/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://authologic.com/integrations
- group: auth
  href: https://artifacts.apis.io/authologic/authentication/authologic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/authologic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/authologic/scopes/authologic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/authologic-scopes.yml
- group: design
  href: https://artifacts.apis.io/authologic/conventions/authologic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/authologic-conventions.yml
- group: design
  href: https://artifacts.apis.io/authologic/conventions/authologic-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/authologic-conventions.yml
- group: design
  href: https://artifacts.apis.io/authologic/errors/authologic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/authologic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/authologic/errors/authologic-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/authologic-error-codes.yml
- group: design
  href: https://artifacts.apis.io/authologic/lifecycle/authologic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/authologic-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.authologic.com/docs/integration/deprecations
- group: design
  href: https://artifacts.apis.io/authologic/conformance/authologic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/authologic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/authologic/conformance/authologic-conformance.yml
  title: ''
  type: Compliance
  url: conformance/authologic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/authologic/security/authologic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/authologic-trust-center.yml
- group: build
  href: https://artifacts.apis.io/authologic/packages/authologic-packages.yml
  title: ''
  type: Packages
  url: packages/authologic-packages.yml
- group: build
  href: https://artifacts.apis.io/authologic/packages/authologic-packages.yml
  title: ''
  type: SDKs
  url: packages/authologic-packages.yml
- group: design
  href: https://artifacts.apis.io/authologic/components/authologic-components.yml
  title: ''
  type: Components
  url: components/authologic-components.yml
- group: start
  href: https://artifacts.apis.io/authologic/sandbox/authologic-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/authologic-sandbox.yml
- group: design
  href: https://artifacts.apis.io/authologic/asyncapi/authologic-callbacks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/authologic-callbacks-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/authologic/well-known/authologic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/authologic-well-known.yml
- group: agent
  href: https://artifacts.apis.io/authologic/mcp/authologic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/authologic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/authologic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/authologic/llms/authologic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/authologic-llms.txt
- group: commercial
  href: https://artifacts.apis.io/authologic/plans/authologic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/authologic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/authologic/rate-limits/authologic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/authologic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/authologic/finops/authologic-finops.yml
  title: ''
  type: FinOps
  url: finops/authologic-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.authologic.com/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.authologic.com/
- group: operate
  title: ''
  type: Support
  url: mailto:tech-support@authologic.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://authologic.com/terms-of-use/
- group: operate
  href: https://artifacts.apis.io/authologic/deprecation/authologic-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/authologic-deprecation-policy.yml
created: '2025-05-02'
description: Authologic is an identity verification platform providing businesses with a single API to aggregate multiple ID verification methods including government-issued digital IDs, Bank IDs, document OCR, liveness checks, and AML screening. It supports seamless KYC/KYB workflow integration for businesses across multiple countries.
features:
- description: One API integration provides access to multiple identity verification methods without separate integrations per provider.
  name: Single API Integration
- description: Native support for government-issued digital IDs and Bank IDs across multiple European countries for high-trust verification.
  name: eID and Bank ID Support
- description: Automated document scanning with OCR and biometric liveness detection to prevent spoofing and fraud.
  name: Document OCR and Liveness
- description: Integrated anti-money laundering screening against sanctions lists, PEP databases, and adverse media sources.
  name: AML Screening
- description: No-integration verification flow using a hosted link for simple verification without technical implementation.
  name: OmniLink
- description: Compose verification workflows from modular steps combining document, biometric, data, and AML checks.
  name: Modular Workflows
finops:
- has_sources: true
  method: derived
  name: Authologic Finops
  primary_unit: ''
  service_category: ''
  slug: authologic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/authologic.png
integrations:
- description: Integration with national eID infrastructures across multiple European countries for government-backed identity verification.
  name: European eID Networks
- description: Connection to Bank ID systems in Poland, Sweden, Norway, and other markets for bank-verified identity assurance.
  name: Bank ID Systems
- description: Designed to integrate alongside existing KYC/AML infrastructure as modular workflow components.
  name: Existing KYC Workflows
layout: provider
mcp_servers:
- description: Authologic publishes no MCP server. This is a DERIVED candidate tool list computed from the 14 operations of the published Authologic Customer API (OpenAPI 3.1.0, API version 1.1) — what an MCP server
  name: Authologic MCP Server
  slug: authologic-mcp-yml
modified: '2026-09-14'
name: Authologic
nav: Providers
network: true
overview: 'Authologic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Advanced API, Affordability assessment API, AML API, and 8 more. Tagged areas include AML, Digital Identity, eID, Identity Verification, and KYB.


  The Authologic catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Authologic''s developer surface includes developer portal, documentation, getting-started guide, engineering blog, signup flow, authentication, sandbox, and 34 more developer resources.'
plans:
- name: Authologic Plans Pricing
  plan_count: 0
  slug: authologic-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Authologic Rate Limits
  slug: authologic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Authologic API Rules
  rule_count: 68
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 7
  slug: authologic-rules
scopes:
- name: Authologic Scopes
  scope_count: 0
  slug: authologic-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.36
      facet: regulatory
      mean: 17.9
      score: 33.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.24
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 70.9
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eidas
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/authologic/authologic-2026-06-20T172610.png
security:
- kind: authentication
  name: Authologic Authentication
  slug: authologic-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Authologic Domain Security
  slug: authologic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Authologic Trust Center
  slug: authologic-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 22301, eIDAS non-qualified trust service provider (EAA issuance)
skill_count: 3
skills:
- name: authologic-retrieve-bank-transactions
  slug: authologic-retrieve-bank-transactions
  url: https://artifacts.apis.io/authologic/skills/authologic-retrieve-bank-transactions.md
- name: authologic-run-identity-verification
  slug: authologic-run-identity-verification
  url: https://artifacts.apis.io/authologic/skills/authologic-run-identity-verification.md
- name: authologic-screen-aml-lists
  slug: authologic-screen-aml-lists
  url: https://artifacts.apis.io/authologic/skills/authologic-screen-aml-lists.md
slug: authologic
solutions:
- description: Complete KYC solution for banks, fintechs, and payment providers with AML screening and document verification.
  name: Financial Services KYC
- description: Aggregate multiple ID verification methods via single API for flexible identity assurance across user populations.
  name: Digital Identity Verification
tags:
- AML
- Digital Identity
- eID
- Identity Verification
- KYB
- KYC
- Liveness Check
use_cases:
- description: Verify customer identities during registration and onboarding for financial services, fintech, and regulated industries.
  name: Customer Onboarding KYC
- description: Combine identity verification with AML screening to meet financial institution compliance requirements.
  name: AML Compliance
- description: Verify business identities and beneficial owners for B2B onboarding and corporate due diligence.
  name: Business Verification (KYB)
- description: Verify user ages using official ID documents for age-restricted products and services.
  name: Age Verification
website: https://authologic.com/
---

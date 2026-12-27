---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: Verihubs Agentic Access
  operation_count: 53
  slug: verihubs-agentic-access
  summary_line: 53 operations · 49 acting
api_count: 11
apis:
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Get information about Bank Account Verification
  name: Verihubs Bank Account Verification API
  slug: verihubs-bank-account-verification-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: The Blocked Numbers API from Verihubs, for blocked numbers.
  name: Verihubs Blocked Numbers API
  slug: verihubs-blocked-numbers-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Get information about Electronic Certificate Issuance
  name: Verihubs Electronic Certificate Issuance Service API
  slug: verihubs-electronic-certificate-issuance-service-api
- baseURL: https://api.verihubs.com
  baseurl_source: declared
  description: Get information about Face API
  name: Verihubs Face API
  slug: verihubs-face-api
- baseURL: https://api.verihubs.com
  baseurl_source: declared
  description: The ID Forgery API from Verihubs, for id forgery.
  name: Verihubs ID Forgery API
  slug: verihubs-id-forgery-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Get information about Identity Verification
  name: Verihubs ID Verification Service API
  slug: verihubs-id-verification-service-api
- baseURL: https://api.verihubs.com
  baseurl_source: declared
  description: Get information about KTP API (Sandbox)
  name: Verihubs KTP API
  slug: verihubs-ktp-api
- baseURL: https://api.verihubs.com
  baseurl_source: declared
  description: Get information about KTP Synchronous API
  name: Verihubs KTP - Synchronous API
  slug: verihubs-ktp-synchronous-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Verify a Philippine Land Transportation Office (LTO) driver's license.
  name: Verihubs LTO Driver's License API
  slug: verihubs-lto-driver-s-license-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Verify a Philippine National Bureau of Investigation (NBI) clearance.
  name: Verihubs NBI Clearance API
  slug: verihubs-nbi-clearance-api
- baseURL: https://api.verihubs.com
  baseurl_source: declared
  description: Get information about OCR Document Scanning API
  name: Verihubs OCR Document Scanning API
  slug: verihubs-ocr-document-scanning-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Verify a Philippine Professional Regulation Commission (PRC) registered professional by license number or by name.
  name: Verihubs Professional Regulation Commission (PRC) API
  slug: verihubs-professional-regulation-commission-prc-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Get information about Electronic Certificate Issuance
  name: Verihubs Sandbox - Electronic Certificate Issuance Service API
  slug: verihubs-sandbox-electronic-certificate-issuance-service-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Get information about ID Verification service.
  name: Verihubs Sandbox - ID Verification API
  slug: verihubs-sandbox-id-verification-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Get information about PhilSys (Philippine Identification System) verification in sandbox mode
  name: Verihubs Sandbox - PhilSys API
  slug: verihubs-sandbox-philsys-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Get information about SMS Notifications and Promotions API
  name: Verihubs Sandbox - SMS Notifications and Promotions API
  slug: verihubs-sandbox-sms-notifications-and-promotions-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Get information about SMS OTP API
  name: Verihubs Sandbox - SMS OTP API
  slug: verihubs-sandbox-sms-otp-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: The Sandbox - WhatsApp Message API from Verihubs, for sandbox - whatsapp message.
  name: Verihubs Sandbox - WhatsApp Message API
  slug: verihubs-sandbox-whatsapp-message-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: The Sandbox - WhatsApp OTP API from Verihubs, for sandbox - whatsapp otp.
  name: Verihubs Sandbox - WhatsApp OTP API
  slug: verihubs-sandbox-whatsapp-otp-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Get information about SMS Notifications and Promotions API
  name: Verihubs SMS Notifications and Promotions API
  slug: verihubs-sms-notifications-and-promotions-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Get information about SMS OTP & SMS Notifications and Promotions API
  name: Verihubs SMS & OTP API
  slug: verihubs-sms-otp-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Verify a Philippine Social Security System (SSS) number.
  name: Verihubs Social Security System (SSS) API
  slug: verihubs-social-security-system-sss-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Check the registered status of the associated NPWP based on NIK or NPWP.
  name: Verihubs Tax Number Verification API
  slug: verihubs-tax-number-verification-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: Get information about your user by utilizing Verihubs vast public datasource.
  name: Verihubs Watchlist Screening Service API
  slug: verihubs-watchlist-screening-service-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: The WhatsApp Bulk Message API from Verihubs, for whatsapp bulk message.
  name: Verihubs WhatsApp Bulk Message API
  slug: verihubs-whatsapp-bulk-message-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: The WhatsApp Message API from Verihubs, for whatsapp message.
  name: Verihubs WhatsApp Message API
  slug: verihubs-whatsapp-message-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: The WhatsApp OTP API from Verihubs, for whatsapp otp.
  name: Verihubs WhatsApp OTP API
  slug: verihubs-whatsapp-otp-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: The WhatsApp Session Message API from Verihubs, for whatsapp session message.
  name: Verihubs WhatsApp Session Message API
  slug: verihubs-whatsapp-session-message-api
- baseURL: https://api.verihubs.com/
  baseurl_source: declared
  description: The WhatsApp Templates API from Verihubs, for whatsapp templates.
  name: Verihubs WhatsApp Templates API
  slug: verihubs-whatsapp-templates-api
artifact_total: 85
asyncapis:
- description: ''
  name: Verihubs Webhooks
  slug: verihubs-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.verihubs.com`
- group: agent
  href: https://artifacts.apis.io/verihubs/agentic-access/verihubs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verihubs-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/verihubs/rate-limits/verihubs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/verihubs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/verihubs/rules/verihubs-rules.yml
  title: ''
  type: Spectral
  url: rules/verihubs-rules.yml
- group: design
  href: https://artifacts.apis.io/verihubs/json-ld/verihubs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/verihubs-context.jsonld
- group: design
  href: https://artifacts.apis.io/verihubs/vocabulary/verihubs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verihubs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/verihubs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/verihubs/asyncapi/verihubs-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/verihubs-webhooks.yml
- group: design
  href: https://artifacts.apis.io/verihubs/data-model/verihubs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verihubs-data-model.yml
- group: operate
  href: https://artifacts.apis.io/verihubs/changelog/verihubs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/verihubs-changelog.yml
- group: design
  href: https://artifacts.apis.io/verihubs/conventions/verihubs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/verihubs-conventions.yml
- group: start
  href: https://artifacts.apis.io/verihubs/sandbox/verihubs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/verihubs-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/verihubs/authentication/verihubs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verihubs-authentication.yml
- group: operate
  href: https://artifacts.apis.io/verihubs/lifecycle/verihubs-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/verihubs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/verihubs/lifecycle/verihubs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/verihubs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/verihubs/errors/verihubs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/verihubs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/verihubs/errors/verihubs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verihubs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verihubs/conformance/verihubs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verihubs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verihubs/llms/verihubs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verihubs-llms.txt
- group: build
  href: https://artifacts.apis.io/verihubs/mcp/verihubs-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/verihubs-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/verihubs/mcp/verihubs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/verihubs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/verihubs/well-known/verihubs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verihubs-well-known.yml
- group: other
  href: https://artifacts.apis.io/verihubs/hosts/verihubs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/verihubs-hosts.yml
- group: build
  href: https://artifacts.apis.io/verihubs/integrations/verihubs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/verihubs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/verihubs/vendors/verihubs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/verihubs-vendors.yml
- group: build
  href: https://artifacts.apis.io/verihubs/packages/verihubs-packages.yml
  title: ''
  type: SDKs
  url: packages/verihubs-packages.yml
- group: build
  href: https://artifacts.apis.io/verihubs/packages/verihubs-packages.yml
  title: ''
  type: Packages
  url: packages/verihubs-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/verihubs
- group: auth
  href: https://artifacts.apis.io/verihubs/security/verihubs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verihubs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verihubs.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.verihubs.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.verihubs.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.verihubs.com/docs
- group: company
  title: ''
  type: Blog
  url: https://verihubs.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://verihubs.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verihubs.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verihubs.com/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.verihubs.com/
- group: operate
  title: ''
  type: Support
  url: https://verihubs.com/kontak/
- group: start
  title: ''
  type: SignUp
  url: https://docs.verihubs.com/docs/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.verihubs.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/verihubs
- group: other
  title: ''
  type: DataResidency
  url: https://verihubs.com/privacy-policy/
created: '2026-12-24'
description: 'Verihubs (PT Verihubs Inteligensia Nusantara) is a Jakarta-based, Y Combinator-backed SaaS company providing AI identity verification and KYC infrastructure for digital businesses in Indonesia and the Philippines: face recognition, passive and active liveness and deepfake detection, OCR of KTP, NPWP, SIM and passport documents, ID and tax-number verification against legal sources, bank account and electronic certificate checks, watchlist screening, and SMS and WhatsApp OTP and messaging APIs, with a sandbox environment, Liveness and OCR WebSDKs, and mobile SDKs.'
image: https://verihubs.com/favicon192x192.png
json_schemas:
- name: DrivingLicenseVerification
  property_count: 2
  slug: verihubs-driving-license-verification
- name: IdVerification
  property_count: 4
  slug: verihubs-id-verification
- name: SuccessBulk
  property_count: 4
  slug: verihubs-message-http-public-api-schema-response-success-bulk
- name: PhilSys
  property_count: 4
  slug: verihubs-phil-sys
- name: PRCVerification
  property_count: 6
  slug: verihubs-prcverification
- name: ResponseBankAccountVerify
  property_count: 2
  slug: verihubs-response-bank-account-verify
- name: ResponseCompareFace
  property_count: 7
  slug: verihubs-response-compare-face
- name: ResponseDetectFaceLiveness
  property_count: 11
  slug: verihubs-response-detect-face-liveness
- name: ResponseDrivingLicenseVerification
  property_count: 2
  slug: verihubs-response-driving-license-verification
- name: ResponseEnrollFace
  property_count: 12
  slug: verihubs-response-enroll-face
- name: ResponseExtractKTPSync
  property_count: 4
  slug: verihubs-response-extract-ktpsync
- name: TemplatesResponse
  property_count: 6
  slug: verihubs-response-get-whatsapp-templates
- name: ResponseIdVerification
  property_count: 2
  slug: verihubs-response-id-verification
- name: ResponseIDVerification
  property_count: 2
  slug: verihubs-response-idv
- name: ResponseNBIVerification
  property_count: 5
  slug: verihubs-response-nbiverification
- name: ResponsePhilSys
  property_count: 5
  slug: verihubs-response-phil-sys
- name: ResponsePRCVerification
  property_count: 5
  slug: verihubs-response-prcverification
- name: ResponseSearchFace
  property_count: 12
  slug: verihubs-response-search-face
- name: ResponseSendBulkSms
  property_count: 3
  slug: verihubs-response-send-bulk-sms
- name: ResponseSendOTP
  property_count: 5
  slug: verihubs-response-send-otp
- name: ResponseSendSms
  property_count: 4
  slug: verihubs-response-send-sms
- name: ResponseSendMessage
  property_count: 3
  slug: verihubs-response-send-whatsapp-message
- name: ResponseSendOTP
  property_count: 5
  slug: verihubs-response-send-whatsapp-otp
- name: ResponseElectronicCertificateIssuance
  property_count: 2
  slug: verihubs-response-sertel
- name: ResponseSSSVerification
  property_count: 2
  slug: verihubs-response-sssverification
- name: posttaxnikcheck
  property_count: 2
  slug: verihubs-response-tax-niksend200
- name: posttaxnpwpcheck
  property_count: 2
  slug: verihubs-response-tax-npwpcheck200
- name: ResponseVerifyFace
  property_count: 13
  slug: verihubs-response-verify-face
- name: ResponseVerifyOTP
  property_count: 1
  slug: verihubs-response-verify-otp
- name: ResponseVerifyOTP
  property_count: 1
  slug: verihubs-response-verify-whatsapp-otp
- name: ResponseWatchlist
  property_count: 2
  slug: verihubs-response-watchlist
- name: SearchFace
  property_count: 11
  slug: verihubs-search-face
- name: SendBulkMessage
  property_count: 5
  slug: verihubs-send-bulk-message
- name: SendBulkSms
  property_count: 4
  slug: verihubs-send-bulk-sms
- name: SendOtp
  property_count: 6
  slug: verihubs-send-otp
- name: SendSms
  property_count: 4
  slug: verihubs-send-sms
- name: SendWhatsappMessage
  property_count: 5
  slug: verihubs-send-whatsapp-message
- name: SendWhatsappOtp
  property_count: 8
  slug: verihubs-send-whatsapp-otp
- name: ElectronicCertificateIssuance
  property_count: 8
  slug: verihubs-sertel
- name: VerifyOtp
  property_count: 3
  slug: verihubs-verify-otp
- name: VerifyWhatsappOtp
  property_count: 3
  slug: verihubs-verify-whatsapp-otp
- name: WatchlistScreeningService
  property_count: 5
  slug: verihubs-watchlist
jsonld:
- class_count: 120
  name: Verihubs Context
  property_count: 77
  slug: verihubs-context
layout: provider
mcp_servers:
- description: Remote MCP server hosted on the Verihubs ReadMe developer portal (docs.verihubs.com), enabled in the portal's agent settings (mcp state enabled, with Cursor / config / command connect options). It exp
  name: Verihubs documentation MCP server
  slug: verihubs-documentation-mcp-server
modified: '2026-12-24'
name: Verihubs
nav: Providers
network: true
overview: 'Verihubs publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Bank Account Verification API, Blocked Numbers API, Electronic Certificate Issuance Service API, and 26 more. Tagged areas include Company, Identity Verification, KYC, Biometrics, and Face Recognition.


  The Verihubs catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Verihubs'' developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 36 more developer resources.'
plans:
- name: Verihubs Plans Pricing
  plan_count: 0
  slug: verihubs-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 6
  name: Verihubs Rate Limits
  slug: verihubs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Verihubs API Rules
  rule_count: 52
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 11
  slug: verihubs-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 20.4
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.25
  coverage:
    artifact_dirs: 28
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 73.5
    developer_ergonomics: 71.5
    discoverability: 80.0
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Verihubs Authentication
  slug: verihubs-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Verihubs Domain Security
  slug: verihubs-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: verihubs-enroll-and-verify-face
  slug: verihubs-enroll-and-verify-face
  url: https://artifacts.apis.io/verihubs/skills/verihubs-enroll-and-verify-face.md
- name: verihubs-ktp-extract-and-forgery
  slug: verihubs-ktp-extract-and-forgery
  url: https://artifacts.apis.io/verihubs/skills/verihubs-ktp-extract-and-forgery.md
- name: verihubs-ocr-document-scanning
  slug: verihubs-ocr-document-scanning
  url: https://artifacts.apis.io/verihubs/skills/verihubs-ocr-document-scanning.md
- name: verihubs-sms-otp-verification
  slug: verihubs-sms-otp-verification
  url: https://artifacts.apis.io/verihubs/skills/verihubs-sms-otp-verification.md
- name: verihubs-whatsapp-otp-verification
  slug: verihubs-whatsapp-otp-verification
  url: https://artifacts.apis.io/verihubs/skills/verihubs-whatsapp-otp-verification.md
slug: verihubs
tags:
- Company
- Identity Verification
- KYC
- Biometrics
- Face Recognition
- Liveness Detection
- OCR
- Fraud Prevention
- OTP
- SMS
- WhatsApp
- Indonesia
- Philippines
website: https://verihubs.com
---

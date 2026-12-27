---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 6
  name: MetaMap Agentic Access
  operation_count: 53
  slug: metamap-agentic-access
  summary_line: 53 operations · 51 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.prod.metamap.com
  baseurl_source: declared
  description: The Authentication API from MetaMap — 2 operation(s) for authentication.
  name: MetaMap Authentication API
  phrasing_intents:
  - id: authentication-token
    intent: Get an access token for the upload wait time API
    question: How do I get an access token for the Skip Verification Upload Wait Time API?
  - id: authentication
    intent: Get an access token with client credentials
    question: How do I get an access token using my client ID and secret?
  phrasing_ops: 2
  slug: metamap-authentication-api
- baseURL: https://api.prod.metamap.com
  baseurl_source: declared
  description: The Background Checks API from MetaMap — 2 operation(s) for background checks.
  name: MetaMap Background Checks API
  phrasing_intents:
  - id: brazil-court-records
    intent: Check a person for Brazilian court records
    question: How do I check someone for court records in Brazil?
  - id: mexico-court-records
    intent: Check a person for Mexican court records
    question: How do I check someone for court records in Mexico?
  phrasing_ops: 2
  slug: metamap-background-checks-api
- baseURL: https://api.prod.metamap.com
  baseurl_source: declared
  description: The Credit Checks API from MetaMap — 1 operation(s) for credit checks.
  name: MetaMap Credit Checks API
  phrasing_intents:
  - id: brazil-credit-check
    intent: Check a user's credit score in Brazil
    question: How do I pull a Serasa credit score for a Brazilian user?
  phrasing_ops: 1
  slug: metamap-credit-checks-api
- baseURL: https://api.prod.metamap.com
  baseurl_source: declared
  description: The Custom Watchlists API from MetaMap — 1 operation(s) for custom watchlists.
  name: MetaMap Custom Watchlists API
  phrasing_intents:
  - id: upload-custom-watchlist
    intent: Upload a custom watchlist
    question: How do I upload my own list of watchlist names to MetaMap?
  phrasing_ops: 1
  slug: metamap-custom-watchlists-api
- baseURL: https://api.prod.metamap.com
  baseurl_source: declared
  description: The Email Checks API from MetaMap — 2 operation(s) for email checks.
  name: MetaMap Email Checks API
  phrasing_intents:
  - id: email-ownership
    intent: Send an OTP to verify email ownership
    question: How do I confirm a user actually owns the email address they gave?
  - id: email-risk
    intent: Get a behavioral risk score for an email address
    question: How risky is a given email address based on its behavior?
  phrasing_ops: 2
  slug: metamap-email-checks-api
- baseURL: https://api.prod.metamap.com
  baseurl_source: declared
  description: The GovChecks API from MetaMap — 34 operation(s) for govchecks.
  name: MetaMap GovChecks API
  phrasing_intents:
  - id: govcheck-ghana-verify-card-facematch
    intent: Verify a Ghana Card with face match
    question: Can I verify a Ghana national ID and match the face to the photo?
  - id: govcheck-ghana-verify-card
    intent: Verify a Ghana Card number
    question: Can I check a Ghana national ID against the NIA database?
  - id: govcheck-mexico-pep
    intent: Check if a Mexican person is a PEP
    question: Is a Mexican national a Politically Exposed Person?
  - id: govcheck-mexico-rfc
    intent: Validate a Mexican RFC or CURP
    question: Can I validate a Mexican taxpayer's RFC or CURP?
  - id: govcheck-paraguay-rcp
    intent: Verify a Paraguayan civil ID
    question: Can I verify a Paraguayan national ID against the RCP database?
  - id: govchecks-brazil-cnpj-extended-validation
    intent: Validate a Brazilian CNPJ
    question: Can I validate a Brazilian company's CNPJ number?
  - id: govchecks-brazil-cpf-light
    intent: Verify a Brazilian CPF number
    question: Can I verify a Brazilian CPF number?
  - id: govchecks-brazil-cpf-validation
    intent: Validate a Brazilian CPF with full identity
    question: Can I verify a Brazilian CPF with full name and birth date?
  phrasing_ops: 34
  slug: metamap-govchecks-api
- baseURL: https://api.prod.metamap.com
  baseurl_source: declared
  description: The Phone Checks API from MetaMap — 2 operation(s) for phone checks.
  name: MetaMap Phone Checks API
  phrasing_intents:
  - id: phone-ownership
    intent: Send an SMS OTP to verify phone ownership
    question: How do I confirm someone actually owns the phone number I have on file?
  - id: phone-risk
    intent: Assess behavioral risk from a phone number
    question: Can I check whether a phone number is high-risk before verifying a user?
  phrasing_ops: 2
  slug: metamap-phone-checks-api
- baseURL: https://api.prod.metamap.com
  baseurl_source: declared
  description: The Verifications API from MetaMap — 7 operation(s) for verifications.
  name: MetaMap Verifications API
  phrasing_intents:
  - id: delete-verification
    intent: Delete a verification
    question: How do I delete a verification that was started by mistake?
  - id: download-verifications
    intent: Download verification results as PDF
    question: How do I get verification results as a PDF file?
  - id: get-verification-media
    intent: Download verification media
    question: How do I download the documents, photos or videos a user uploaded for verification?
  - id: send-inputs
    intent: Send documents or selfies for verification
    question: How do I upload a selfie or ID document for a user's verification?
  - id: skip-verification-upload
    intent: Skip waiting for a document photo upload
    question: How do I skip the wait time when a user uploads the back of their ID?
  - id: start-verification
    intent: Start a new verification
    question: How do I start a new user verification?
  - id: update-verification-status
    intent: Update a verification's status
    question: How do I mark a verification as rejected or postponed?
  phrasing_ops: 7
  slug: metamap-verifications-api
- baseURL: https://api.prod.metamap.com
  baseurl_source: declared
  description: The Watchlist Checks API from MetaMap — 1 operation(s) for watchlist checks.
  name: MetaMap Watchlist Checks API
  phrasing_intents:
  - id: comply-advantage
    intent: Check a person or company against watchlists
    question: Is this person on any sanctions or PEP watchlists?
  phrasing_ops: 1
  slug: metamap-watchlist-checks-api
- baseURL: https://api.prod.metamap.com
  baseurl_source: declared
  description: The Webhooks API from MetaMap — 1 operation(s) for webhooks.
  name: MetaMap Webhooks API
  phrasing_intents:
  - id: retrieve-webhook-resource-data-1
    intent: Get webhook resource data
    question: How do I fetch the webhook resource data for a verification?
  phrasing_ops: 1
  slug: metamap-webhooks-api
artifact_total: 87
collections:
- collection_type: postman
  name: MetaMap Authentication API
  slug: postman-metamap-authentication-api
- collection_type: postman
  name: MetaMap Authentication Background Checks API
  slug: postman-metamap-background-checks-api
- collection_type: postman
  name: MetaMap Authentication Credit Checks API
  slug: postman-metamap-credit-checks-api
- collection_type: postman
  name: MetaMap Authentication Custom Watchlists API
  slug: postman-metamap-custom-watchlists-api
- collection_type: postman
  name: MetaMap Authentication Email Checks API
  slug: postman-metamap-email-checks-api
- collection_type: postman
  name: MetaMap Authentication GovChecks API
  slug: postman-metamap-govchecks-api
- collection_type: postman
  name: MetaMap Authentication Phone Checks API
  slug: postman-metamap-phone-checks-api
- collection_type: postman
  name: MetaMap Authentication Verifications API
  slug: postman-metamap-verifications-api
- collection_type: postman
  name: MetaMap Authentication Watchlist Checks API
  slug: postman-metamap-watchlist-checks-api
- collection_type: postman
  name: MetaMap Authentication Webhooks API
  slug: postman-metamap-webhooks-api
- collection_type: open
  name: MetaMap Authentication API
  slug: open-metamap-authentication-api
- collection_type: open
  name: MetaMap Authentication Background Checks API
  slug: open-metamap-background-checks-api
- collection_type: open
  name: MetaMap Authentication Credit Checks API
  slug: open-metamap-credit-checks-api
- collection_type: open
  name: MetaMap Authentication Custom Watchlists API
  slug: open-metamap-custom-watchlists-api
- collection_type: open
  name: MetaMap Authentication Email Checks API
  slug: open-metamap-email-checks-api
- collection_type: open
  name: MetaMap Authentication GovChecks API
  slug: open-metamap-govchecks-api
- collection_type: open
  name: MetaMap Authentication Phone Checks API
  slug: open-metamap-phone-checks-api
- collection_type: open
  name: MetaMap Authentication Verifications API
  slug: open-metamap-verifications-api
- collection_type: open
  name: MetaMap Authentication Watchlist Checks API
  slug: open-metamap-watchlist-checks-api
- collection_type: open
  name: MetaMap Authentication Webhooks API
  slug: open-metamap-webhooks-api
- collection_type: open
  name: MetaMap API
  slug: open-metamap
common:
- group: other
  href: https://artifacts.apis.io/metamap/capabilities/metamap-capability-edges.yml
  title: MetaMap Business Capability Map
  type: CapabilityMap
  url: capabilities/metamap-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.metamap.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/metamap/overview
- group: agent
  href: https://artifacts.apis.io/metamap/agentic-access/metamap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/metamap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/metamap/security/metamap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metamap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/metamap/authentication/metamap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metamap-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://metamap.com
- group: company
  title: About MetaMap
  type: AboutUs
  url: https://metamap.com/about-metamap
- group: docs
  title: Why MetaMap
  type: Documentation
  url: https://metamap.com/why-metamap
- group: docs
  title: Verification Tools Library
  type: Documentation
  url: https://metamap.com/verification-tools-library
- group: docs
  title: Industries
  type: Documentation
  url: https://metamap.com/all-industries
- group: docs
  title: KYC & AML Compliance
  type: Documentation
  url: https://metamap.com/kyc-solutions-aml-compliance/
- group: docs
  title: Banking KYC
  type: Documentation
  url: https://metamap.com/banking-industry-kyc-solutions/
- group: docs
  title: Fintech KYC
  type: Documentation
  url: https://metamap.com/fintech-kyc-solutions/
- group: docs
  title: Lending & Payments KYC
  type: Documentation
  url: https://metamap.com/lending-payments-kyc-solutions/
- group: docs
  title: Telco KYC
  type: Documentation
  url: https://metamap.com/telecommunication-kyc-solutions/
- group: docs
  title: Transportation KYC
  type: Documentation
  url: https://metamap.com/transportation-kyc-solutions/
- group: operate
  title: Contact Sales
  type: Contact
  url: https://metamap.com/contact-metamap
- group: docs
  title: Careers
  type: Documentation
  url: https://metamap.com/careers
- group: company
  title: Press & Media
  type: Press
  url: https://metamap.com/press-and-media/
- group: docs
  title: Resources
  type: Documentation
  url: https://metamap.com/resources-home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metamap.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.metamap.com
- group: start
  title: MetaMap Dashboard
  type: Signup
  url: https://dashboard.getmati.com/
- group: docs
  title: Developer Integration Settings
  type: Documentation
  url: https://dashboard.getmati.com/dev
- group: docs
  title: MetaMap Developer Hub
  type: Documentation
  url: https://docs.metamap.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.metamap.com/docs/getting-started
- group: docs
  title: Dashboard Guide
  type: Documentation
  url: https://docs.metamap.com/docs/dashboard
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamap.com/docs/single-sign-on
- group: docs
  title: Workflows (metamaps)
  type: Documentation
  url: https://docs.metamap.com/docs/metamaps
- group: docs
  title: Tools (merits)
  type: Documentation
  url: https://docs.metamap.com/docs/merits
- group: docs
  title: MetaMap Button & SDK
  type: Documentation
  url: https://docs.metamap.com/docs/metamap-button
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamap.com/docs/verification-results
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamap.com/docs/custom-encryption
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamap.com/docs/sdk-customization
- group: docs
  title: Document Verification
  type: Documentation
  url: https://docs.metamap.com/docs/document-verification
- group: docs
  title: Biometric Verification
  type: Documentation
  url: https://docs.metamap.com/docs/biometrics
- group: docs
  title: Government Check
  type: Documentation
  url: https://docs.metamap.com/docs/govcheck
- group: docs
  title: GovChecks by Country
  type: Documentation
  url: https://docs.metamap.com/docs/list-of-government-checks-by-country
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamap.com/docs/location-intelligence
- group: docs
  title: Customer Access Management
  type: Documentation
  url: https://docs.metamap.com/docs/uam
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamap.com/docs/facematch
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamap.com/docs/email-check
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamap.com/docs/phone-check
- group: docs
  title: Watchlist Check
  type: Documentation
  url: https://docs.metamap.com/docs/anti-money-laundering
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamap.com/docs/custom-watchlists
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamap.com/docs/e-signature
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamap.com/docs/credit-check
- group: docs
  title: Tax Check
  type: Documentation
  url: https://docs.metamap.com/docs/tax-data
- group: docs
  title: Court Records
  type: Documentation
  url: https://docs.metamap.com/docs/background-check
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamap.com/docs/video-agreement-1
- group: docs
  title: On-Demand Configuration
  type: Documentation
  url: https://docs.metamap.com/docs/on-demand-configuration-odc
- group: design
  title: Webhooks Overview
  type: Webhooks
  url: https://docs.metamap.com/docs/webhooks
- group: design
  title: Webhook Specifications
  type: Webhooks
  url: https://docs.metamap.com/docs/webhook-specifications
- group: operate
  title: ''
  type: FAQ
  url: https://docs.metamap.com/docs/webhook-faq
- group: design
  title: Webhook & Step Errors
  type: ErrorCodes
  url: https://docs.metamap.com/docs/errors
- group: build
  title: SDK Overview
  type: SDKs
  url: https://docs.metamap.com/docs/sdk
- group: start
  title: Web Quick Start
  type: GettingStarted
  url: https://docs.metamap.com/docs/quick-start-6
- group: build
  title: Android SDK Guide
  type: SDKs
  url: https://docs.metamap.com/docs/android
- group: build
  title: iOS SDK Guide
  type: SDKs
  url: https://docs.metamap.com/docs/ios
- group: build
  title: Flutter Plugin Quick Start
  type: SDKs
  url: https://docs.metamap.com/docs/quick-start-1
- group: build
  title: React Native Plugin Quick Start
  type: SDKs
  url: https://docs.metamap.com/docs/quick-start-3
- group: operate
  title: Android SDK Changelog
  type: ChangeLog
  url: https://docs.metamap.com/docs/android-changelog
- group: operate
  title: iOS SDK Changelog
  type: ChangeLog
  url: https://docs.metamap.com/docs/ios-changelog
- group: build
  title: GetMetaMap GitHub Organization
  type: GitHubOrganization
  url: https://github.com/GetMetaMap
- group: build
  title: MetaMap Android SDK
  type: SDKs
  url: https://github.com/GetMetaMap/metamap-android-sdk
- group: build
  title: MetaMap iOS SDK
  type: SDKs
  url: https://github.com/GetMetaMap/metamap-ios-sdk
- group: build
  title: MetaMap Flutter Plugin
  type: SDKs
  url: https://github.com/GetMetaMap/metamap-flutter-plugin
- group: build
  title: MetaMap React Native Plugin
  type: SDKs
  url: https://github.com/GetMetaMap/metamap-reactnative-plugin
- group: build
  title: MetaMap Cordova / Ionic Plugin
  type: SDKs
  url: https://github.com/GetMetaMap/metamap-cordova-plugin
- group: build
  title: MetaMap Capacitor Plugin
  type: SDKs
  url: https://github.com/GetMetaMap/metamap-capacitor-plugin
- group: build
  title: MetaMap Mobile Examples
  type: CodeExamples
  url: https://github.com/GetMetaMap/metamap-mobile-examples
- group: build
  title: MetaMap Android Kotlin Demo
  type: CodeExamples
  url: https://github.com/GetMetaMap/metamap-android-demo-kotlin
- group: build
  title: MetaMap Web Apps Demo
  type: CodeExamples
  url: https://github.com/GetMetaMap/metamap-demo-web-apps
- group: build
  title: iOS App with Web SDK Integration
  type: CodeExamples
  url: https://github.com/GetMetaMap/iOS_app_with_web_sdk_integration
- group: build
  title: Android App with Web SDK Integration
  type: CodeExamples
  url: https://github.com/GetMetaMap/android_app_with_web_sdk_integration
- group: build
  title: Mati Python Client (legacy)
  type: SDKs
  url: https://github.com/GetMetaMap/mati-python
- group: build
  title: Mati Ruby Client (legacy)
  type: SDKs
  url: https://github.com/GetMetaMap/mati_ruby
- group: build
  title: Mati Node.js Helper (archived)
  type: SDKs
  url: https://github.com/GetMetaMap/mati-node
- group: commercial
  title: Sales-Led Pricing
  type: Pricing
  url: https://metamap.com/contact-metamap
- group: start
  title: ''
  type: Signup
  url: https://dashboard.getmati.com/
- group: start
  title: ''
  type: Sandbox
  url: https://dashboard.getmati.com/
- group: operate
  title: ''
  type: Forums
  url: https://docs.metamap.com/discuss
- group: commercial
  href: https://artifacts.apis.io/metamap/plans/metamap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metamap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/metamap/rate-limits/metamap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/metamap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/metamap/finops/metamap-finops.yml
  title: ''
  type: FinOps
  url: finops/metamap-finops.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/metamap/trust/home
- group: design
  title: ''
  type: Webhooks
  url: https://docs.metamap.com/docs/biometric-verification-webhooks
- group: design
  title: ''
  type: Webhooks
  url: https://docs.metamap.com/docs/document-verification-webhooks
- group: design
  title: ''
  type: Webhooks
  url: https://docs.metamap.com/docs/location-intelligence-webhooks
- group: design
  title: ''
  type: Webhooks
  url: https://docs.metamap.com/docs/customer-access-management-webhooks
- group: design
  title: ''
  type: Webhooks
  url: https://docs.metamap.com/docs/custom-watchlist-webhooks
- group: design
  title: ''
  type: Webhooks
  url: https://docs.metamap.com/docs/email-check-webhooks
- group: design
  title: ''
  type: Webhooks
  url: https://docs.metamap.com/docs/phone-check-webhooks
- group: design
  title: ''
  type: Webhooks
  url: https://docs.metamap.com/docs/video-agreement-webhooks
- group: design
  title: ''
  type: Webhooks
  url: https://docs.metamap.com/docs/webhook-messages
- group: company
  title: ''
  type: Blog
  url: https://metamap.com/feed/
created: '2026-05-25'
description: MetaMap (formerly Mati) is an identity verification platform founded in 2017 in San Francisco and headquartered there, serving 600+ companies across 50+ countries with a focus on Latin America, Africa, and other emerging markets. The platform combines document verification, biometric liveness, facematch, watchlist screening, behavioral risk signals, and 40+ government-database "GovChecks" to power KYC, AML compliance, customer onboarding, authentication, and financial risk management workflows for banks, fintechs, lenders, telcos, and transportation providers. Developers integrate via a REST API on api.prod.metamap.com, configurable workflows ("metamaps"), webhooks, and native SDKs for Web, iOS, Android, Flutter, React Native, Cordova, and Capacitor. MetaMap joined Incode in 2024 to expand identity-verification coverage globally.
examples:
- key_count: 2
  name: MetaMap Authentication Example
  slug: metamap-authentication-example
- key_count: 2
  name: MetaMap Comply Advantage Example
  slug: metamap-comply-advantage-example
- key_count: 2
  name: MetaMap Govcheck Mexico Curp Example
  slug: metamap-govcheck-mexico-curp-example
- key_count: 2
  name: MetaMap Start Verification Example
  slug: metamap-start-verification-example
features:
- Customer onboarding with configurable verification workflows ("Metamaps")
- Document verification with reading, alteration detection, and validity scoring
- Biometric verification with liveness detection and selfie capture
- Facematch service for biometric comparison between document and selfie or two arbitrary faces
- 40+ Government Database Checks (GovChecks) across LatAm, Africa, and Asia
- GovChecks - Brazil (CPF, CPF-light, CNPJ extended validation)
- GovChecks - Chile (Registro Civil)
- GovChecks - Colombia (Civil Registry, Migration, RUES, PPT, Unified Legal Search)
- GovChecks - Costa Rica (TSE)
- GovChecks - Dominican Republic (RNC)
- GovChecks - Mexico (CURP, INE, RFC, RFC Status, PEP)
- GovChecks - Panama (TSE with optional facematch)
- GovChecks - Paraguay (RCP)
- GovChecks - Peru (GovCheck, Migration Institute, SUNAT)
- GovChecks - Uruguay (Registro Civil)
- GovChecks - Ghana (Ghana Card with optional facematch)
- GovChecks - Kenya (BRS, IPRS)
- GovChecks - Nigeria (NIN, VIN, Driver License, CAC, TIN, CAC Affiliates)
- GovChecks - Philippines (UMID / SSN)
- Watchlist screening via Comply Advantage (international sanctions, PEPs, adverse media)
- Custom Watchlist upload and check
- Email Check (ownership OTP and behavioral risk scoring)
- Phone Check (SMS OTP ownership and risk scoring)
- Credit Check (Brazil Serasa integration)
- Background Checks (Mexico and Brazil court records)
- Location Intelligence (geo-restriction and VPN detection)
- Customer Access Management (re-verification of existing biometric identities)
- E-Signature with identity authentication
- Video Agreement capture
- Tax Check against tax-agency records
- Custom Input and Custom Document templates
- Webhook delivery of all verification, step, and error events
- On-Demand Configuration (ODC) for runtime metamap selection
- SDK Cooldown to prevent duplicate verifications from a single origin
- Custom Encryption for verification payloads
- Web button and direct-link integration plus iOS, Android, Flutter, React Native, Cordova, and Capacitor SDKs
- PDF download of verification results
- Verification media (documents, photos, videos) retrieval via signed URLs
- Identity dashboard with verification review, audit logs, and SSO
finops:
- has_sources: true
  method: generated
  name: MetaMap Finops
  primary_unit: verification
  service_category: Identity Verification and Compliance
  slug: metamap-finops
  template: false
image: https://files.readme.io/8daff99-MetaMap_logo.svg
json_schemas:
- name: MetaMap GovCheck
  property_count: 4
  slug: metamap-govcheck
- name: MetaMap Verification
  property_count: 10
  slug: metamap-verification
- name: MetaMap Webhook Event
  property_count: 7
  slug: metamap-webhook
json_structures:
- name: MetaMap Verification Structure
  property_count: 10
  slug: metamap-verification-structure
jsonld:
- class_count: 0
  name: Metamap Context
  property_count: 10
  slug: metamap-context
layout: provider
modified: '2026-05-25'
name: MetaMap
nav: Providers
network: true
overview: 'MetaMap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, Background Checks API, Credit Checks API, and 7 more. Tagged areas include Identity Verification, KYC, AML, Compliance, and Biometrics.


  The MetaMap catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  MetaMap''s developer surface includes authentication, developer portal, documentation, signup flow, getting-started guide, FAQ, changelog, and 90 more developer resources.'
plans:
- name: MetaMap Plans Pricing
  plan_count: 2
  slug: metamap-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: MetaMap Rate Limits
  slug: metamap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: MetaMap — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: metamap-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: MetaMap API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 1
    info: 0
    warn: 4
  slug: metamap-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 13.3
      score: 15.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.93
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 61.6
    developer_ergonomics: 66.3
    discoverability: 67.9
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - latin-america
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/metamap/metamap-2026-06-20T185250.png
security:
- kind: authentication
  name: MetaMap Authentication
  slug: metamap-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: MetaMap Domain Security
  slug: metamap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metamap
tags:
- Identity Verification
- KYC
- AML
- Compliance
- Biometrics
- Document Verification
- Face Matching
- Liveness
- Gov Check
- Watchlist
- Background Checks
- Credit Check
- Risk Management
- Fraud Prevention
- Onboarding
- Latin America
- Africa
- Mobile SDK
website: https://www.metamap.com/
---

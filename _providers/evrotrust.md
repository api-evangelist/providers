---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 99
  human_in_the_loop: 0
  name: Evrotrust Agentic Access
  operation_count: 104
  slug: evrotrust-agentic-access
  summary_line: 104 operations · 99 acting
api_count: 1
apis:
- baseURL: https://v.evrotrust.com/vendor
  baseurl_source: declared
  description: The All Signing API from Evrotrust — 32 operation(s) for all signing.
  name: Evrotrust All Signing API
  slug: evrotrust-all-signing-api
- baseURL: https://v.evrotrust.com/vendor
  baseurl_source: declared
  description: The e-Authentication API from Evrotrust — 1 operation(s) for e-authentication.
  name: Evrotrust E Authentication API
  phrasing_intents:
  - id: post_document-auth-online
    intent: Start an online eAuthentication request
    question: How do I start an online eAuthentication request for a user with Evrotrust?
  phrasing_ops: 1
  slug: evrotrust-e-authentication-api
- baseURL: https://v.evrotrust.com/vendor
  baseurl_source: declared
  description: The e-Delivery API from Evrotrust — 3 operation(s) for e-delivery.
  name: Evrotrust E Delivery API
  phrasing_intents:
  - id: post_delivery-online
    intent: Send a document for delivery
    question: How do I send a file to a user through Evrotrust e-delivery?
  - id: post_delivery-receipts-download
    intent: Download delivery receipts for a transaction
    question: How can I get the receipts for a document delivery transaction?
  - id: post_delivery-receipts-status
    intent: Check delivery status of sent documents
    question: Has the recipient received the document I sent for delivery?
  phrasing_ops: 3
  slug: evrotrust-e-delivery-api
- baseURL: https://v.evrotrust.com/vendor
  baseurl_source: declared
  description: The e-Signatures API from Evrotrust — 6 operation(s) for e-signatures.
  name: Evrotrust E Signatures API
  phrasing_intents:
  - id: readyOfflineHashCertificate
    intent: Report a one-time signing certificate hash
    question: Is my one-time signing certificate hash ready?
  - id: readyGroupOfflineDocument
    intent: Report a one-time signing document group
    question: Is the one-time signing document group ready?
  - id: readyGroupDocument
    intent: Report a document group status
    question: Has the document group been signed, rejected or withdrawn?
  - id: readyDocumentOffline
    intent: Report a one-time signing document status
    question: Is my one-time sign document now signed, rejected or expired?
  - id: readyDocument
    intent: Report a document's status
    question: Has a document been signed, rejected, expired or failed face recognition?
  - id: post_user-identification-status
    intent: Check a user's identification status
    question: Has the user been identified and is ready to sign?
  phrasing_ops: 6
  slug: evrotrust-e-signatures-api
- baseURL: https://v.evrotrust.com/vendor
  baseurl_source: declared
  description: The Evrotrust eID (Registered Users) API from Evrotrust — 4 operation(s) for evrotrust eid (registered users).
  name: Evrotrust Evrotrust eID (Registered Users) API
  phrasing_intents:
  - id: post_document-doc-identification
    intent: Get a natural person's eID data
    question: How do I fetch a natural person's eID data with name and address?
  - id: post_document-doc-identification-lpis
    intent: Get a legal entity's eID data
    question: How do I get the eID data of a company for a vendor callback?
  - id: post_user-certificate-get
    intent: Get a registered user's certificate
    question: Can I get the certificate of a registered Evrotrust user from their identification number and country?
  - id: post_user-check-extended
    intent: Check a user's registration status
    question: How can I tell whether a person is a registered Evrotrust user?
  phrasing_ops: 4
  slug: evrotrust-evrotrust-eid-registered-users-api
- baseURL: https://v.evrotrust.com/vendor
  baseurl_source: declared
  description: The Ident Lite (Advanced, Basic) API from Evrotrust — 5 operation(s) for ident lite (advanced, basic).
  name: Evrotrust Ident Lite (Advanced, Basic) API
  phrasing_intents:
  - id: post_onetimeidentification-getdata
    intent: Get data for a one-time ID check
    question: How do I fetch the data behind a one-time identification reference?
  - id: post_onetimeidentification-mobilesdk-getdatajwt
    intent: Get user data from a mobile SDK eID
    question: How do I get the user data collected by the mobile SDK after an eID?
  - id: post_onetimeidentification-mobilesdk-status
    intent: Check a mobile SDK eID status
    question: Has the user completed the eID flow in the mobile SDK yet?
  - id: post_onetimeidentification-status
    intent: Check a one-time identification status
    question: Is a one-time identification request finished, and for which user and country?
  - id: post_onetimeidentification-validaterefid
    intent: Validate an identification reference ID
    question: Is my identification reference ID valid before I start an eID?
  phrasing_ops: 5
  slug: evrotrust-ident-lite-advanced-basic-api
- baseURL: https://v.evrotrust.com/vendor
  baseurl_source: declared
  description: The One-time Signatures (Documents) API from Evrotrust — 20 operation(s) for one-time signatures (documents).
  name: Evrotrust One-time Signatures (Documents) API
  slug: evrotrust-one-time-signatures-documents-api
- baseURL: https://v.evrotrust.com/vendor
  baseurl_source: declared
  description: The One-time Signatures (Hash) API from Evrotrust — 28 operation(s) for one-time signatures (hash).
  name: Evrotrust One-time Signatures (Hash) API
  phrasing_intents:
  - id: post_hash-certificate-check
    intent: Check a one-time certificate's status
    question: Is the one-time signing certificate for a transaction ready yet?
  - id: post_hash-certificate-check-1
    intent: Check a one-time certificate status (check-1)
    question: Is there a second check-1 variant for one-time certificate status?
  - id: post_hash-certificate-get
    intent: Get a one-time signing certificate
    question: How do I retrieve the one-time certificate issued for a transaction?
  - id: post_hash-certificate-get-1
    intent: Get a one-time signing certificate (get-1)
    question: Is there a get-1 variant for fetching a one-time certificate?
  - id: post_hash-group-certificate-check
    intent: Check a group certificate's status
    question: Has the certificate for a group signing transaction been issued?
  - id: post_hash-group-certificate-check-1
    intent: Check a group certificate status (check-1)
    question: Is there a group certificate check-1 variant?
  - id: post_hash-group-certificate-get
    intent: Get a group of certificates
    question: How do I download all certificates in a group?
  - id: post_hash-group-certificate-get-1
    intent: Get a group of certificates (legacy)
    question: Is there an older bulk endpoint for certificates?
  phrasing_ops: 28
  slug: evrotrust-one-time-signatures-hash-api
- baseURL: https://v.evrotrust.com/vendor
  baseurl_source: declared
  description: The Signing via App/SDK (Documents) API from Evrotrust — 3 operation(s) for signing via app/sdk (documents).
  name: Evrotrust Signing via App/SDK (Documents) API
  phrasing_intents:
  - id: post_document-doc-online
    intent: eSign a single document
    question: How do I sign one document online through the app SDK?
  - id: post_document-group-online
    intent: Sign a group of documents electronically
    question: How do I send a batch of documents to a customer for electronic signature?
  - id: post_document-withdraw
    intent: Withdraw a signed document file
    question: Can I withdraw a file I previously sent for signature?
  phrasing_ops: 3
  slug: evrotrust-signing-via-app-sdk-documents-api
- baseURL: https://v.evrotrust.com/vendor
  baseurl_source: declared
  description: The Signing via App/SDK (Hash) API from Evrotrust — 2 operation(s) for signing via app/sdk (hash).
  name: Evrotrust Signing via App/SDK (Hash) API
  phrasing_intents:
  - id: post_document-group-hash-online
    intent: eSign a group of documents by hash
    question: How do I send a batch of documents for e-signing by hash?
  - id: post_document-hash-online
    intent: Send a document hash for online e-signing
    question: How do I send a document's hash to be signed online with Evrotrust?
  phrasing_ops: 2
  slug: evrotrust-signing-via-app-sdk-hash-api
artifact_total: 30
common:
- group: auth
  href: https://artifacts.apis.io/evrotrust/well-known/evrotrust-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evrotrust-status-security.txt
- group: build
  href: https://artifacts.apis.io/evrotrust/integrations/evrotrust-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/evrotrust-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/evrotrust/capabilities/evrotrust-capability-edges.yml
  title: Evrotrust Business Capability Map
  type: CapabilityMap
  url: capabilities/evrotrust-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/evrotrust/agentic-access/evrotrust-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evrotrust-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/evrotrust/plans/evrotrust-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evrotrust-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/evrotrust/rules/evrotrust-rules.yml
  title: ''
  type: Spectral
  url: rules/evrotrust-rules.yml
- group: design
  href: https://artifacts.apis.io/evrotrust/json-ld/evrotrust-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/evrotrust-context.jsonld
- group: design
  href: https://artifacts.apis.io/evrotrust/vocabulary/evrotrust-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evrotrust-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/evrotrust/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/evrotrust/data-model/evrotrust-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evrotrust-data-model.yml
- group: design
  href: https://artifacts.apis.io/evrotrust/components/evrotrust-components.yml
  title: ''
  type: Components
  url: components/evrotrust-components.yml
- group: design
  href: https://artifacts.apis.io/evrotrust/conventions/evrotrust-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evrotrust-conventions.yml
- group: start
  href: https://artifacts.apis.io/evrotrust/sandbox/evrotrust-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/evrotrust-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/evrotrust/authentication/evrotrust-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evrotrust-authentication.yml
- group: design
  href: https://artifacts.apis.io/evrotrust/lifecycle/evrotrust-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evrotrust-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/evrotrust/errors/evrotrust-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evrotrust-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evrotrust/conformance/evrotrust-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evrotrust-conformance.yml
- group: other
  href: https://artifacts.apis.io/evrotrust/overlays/evrotrust-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evrotrust-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/evrotrust/llms/evrotrust-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evrotrust-llms.txt
- group: agent
  href: https://artifacts.apis.io/evrotrust/well-known/evrotrust-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evrotrust-well-known.yml
- group: other
  href: https://artifacts.apis.io/evrotrust/hosts/evrotrust-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evrotrust-hosts.yml
- group: other
  href: https://artifacts.apis.io/evrotrust/vendors/evrotrust-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evrotrust-vendors.yml
- group: build
  href: https://artifacts.apis.io/evrotrust/packages/evrotrust-packages.yml
  title: ''
  type: SDKs
  url: packages/evrotrust-packages.yml
- group: build
  href: https://artifacts.apis.io/evrotrust/packages/evrotrust-packages.yml
  title: ''
  type: Packages
  url: packages/evrotrust-packages.yml
- group: company
  title: ''
  type: Website
  url: https://evrotrust.com
- group: auth
  href: https://artifacts.apis.io/evrotrust/security/evrotrust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evrotrust-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.evrotrust.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evrotrust.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.evrotrust.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.evrotrust.com/docs/get-started
- group: operate
  title: ''
  type: StatusPage
  url: https://status.evrotrust.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.evrotrust.com/
- group: operate
  title: ''
  type: Support
  url: https://evrotrust.com/support/
- group: company
  title: ''
  type: Blog
  url: https://evrotrust.com/blog/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://evrotrust.com/release-notes/
- group: auth
  title: ''
  type: Compliance
  url: https://evrotrust.com/compliance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evrotrust
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evrotrust/
- group: start
  title: ''
  type: Login
  url: https://portal.evrotrust.com/
- group: operate
  title: ''
  type: ContactSales
  url: https://evrotrust.com/contact-sales/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evrotrust.com/website-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evrotrust.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/evrotrust/terms/evrotrust-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evrotrust-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evrotrust/privacy/evrotrust-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evrotrust-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evrotrust/compliance/evrotrust-compliance.yml
  title: ''
  type: Attestations
  url: compliance/evrotrust-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/evrotrust/data-license/evrotrust-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evrotrust-data-license.yml
created: '2026-10-18'
description: Evrotrust is a European qualified trust service provider (QTSP) under eIDAS offering remote qualified electronic signatures (QES), an EU-notified electronic identification (eID) scheme for KYC/AML-compliant customer verification, electronic timestamps, electronic registered delivery and free validation of electronic signatures and seals. It serves financial services, public sector, telecom, insurance, healthcare, education and iGaming, and publishes developer documentation, an API reference and a Web SDK at docs.evrotrust.com.
finops:
- has_sources: true
  method: derived
  name: Evrotrust Finops
  primary_unit: subscription
  service_category: ''
  slug: evrotrust-finops
  template: false
image: https://files.readme.io/554d7570aaad6a49e760e45fd3cfccc325344adc4616c9fa0d3e36edfd34439b-evrotrust-logo.svg
json_schemas:
- name: DataDocumentGroupOfflineReady
  property_count: 3
  slug: evrotrust-data-document-group-offline-ready
- name: DataDocumentGroupReady
  property_count: 5
  slug: evrotrust-data-document-group-ready
- name: DataDocumentOfflineReady
  property_count: 3
  slug: evrotrust-data-document-offline-ready
- name: DataDocumentReady
  property_count: 4
  slug: evrotrust-data-document-ready
- name: DataHashOfflineCertificateReady
  property_count: 2
  slug: evrotrust-data-hash-offline-certificate-ready
jsonld:
- class_count: 5
  name: Evrotrust Context
  property_count: 5
  slug: evrotrust-context
layout: provider
modified: '2026-10-18'
name: Evrotrust
nav: Providers
network: true
overview: 'Evrotrust publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including All Signing API, E Authentication API, E Delivery API, and 7 more. Tagged areas include Company, Trust Services, E-Signature, Digital Identity, and eIDAS.


  The Evrotrust catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Evrotrust''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 39 more developer resources.'
plans:
- name: Evrotrust Plans Pricing
  plan_count: 4
  slug: evrotrust-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Evrotrust Rate Limits
  slug: evrotrust-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Evrotrust API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 7
  slug: evrotrust-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 15.1
      score: 25.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.67
  coverage:
    artifact_dirs: 43
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 69.1
    contract_governance: 35.6
    contract_quality: 65.7
    developer_ergonomics: 56.4
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eidas
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/evrotrust/evrotrust-2026-11-03T131709.png
security:
- kind: authentication
  name: Evrotrust Authentication
  slug: evrotrust-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Evrotrust Domain Security
  slug: evrotrust-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 7
skills:
- name: evrotrust-deliver-document
  slug: evrotrust-deliver-document
  url: https://artifacts.apis.io/evrotrust/skills/evrotrust-deliver-document.md
- name: evrotrust-one-time-identification
  slug: evrotrust-one-time-identification
  url: https://artifacts.apis.io/evrotrust/skills/evrotrust-one-time-identification.md
- name: evrotrust-one-time-sign-document
  slug: evrotrust-one-time-sign-document
  url: https://artifacts.apis.io/evrotrust/skills/evrotrust-one-time-sign-document.md
- name: evrotrust-one-time-signatures-documents
  slug: evrotrust-one-time-signatures-documents
  url: https://artifacts.apis.io/evrotrust/skills/evrotrust-one-time-signatures-documents.md
- name: evrotrust-registered-delivery
  slug: evrotrust-registered-delivery
  url: https://artifacts.apis.io/evrotrust/skills/evrotrust-registered-delivery.md
- name: evrotrust-sign-document-in-app
  slug: evrotrust-sign-document-in-app
  url: https://artifacts.apis.io/evrotrust/skills/evrotrust-sign-document-in-app.md
- name: evrotrust-sign-document-via-hash
  slug: evrotrust-sign-document-via-hash
  url: https://artifacts.apis.io/evrotrust/skills/evrotrust-sign-document-via-hash.md
slug: evrotrust
tags:
- Company
- Trust Services
- E-Signature
- Digital Identity
- eIDAS
- KYC
- Identity Verification
- Timestamping
- Compliance
website: https://evrotrust.com
---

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
  - '{''url'': ''https://www.ubble.ai/'', ''status'': 301, ''note'': ''declared website redirects to https://www.checkout.com/products/identity-verification — a different registrable domain (ubble.ai -> checkout.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    pagination_ratio: paginated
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
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.ubble.ai
  baseurl_source: declared
  description: The Address document verifications (Coming soon) API from Ubble — 8 operation(s) for address document verifications (coming soon).
  name: Ubble Address document verifications (Coming soon) API
  phrasing_intents:
  - id: create_address_document_verification
    intent: Start an address document verification
    question: How do I verify a customer's address using a utility bill or bank statement?
  - id: retrieve_address_document_verification
    intent: Get an address document verification
    question: What are the results of an address document verification?
  - id: anonymize_address_document_verification
    intent: Anonymize an address document verification
    question: How do I remove personal data from an address verification?
  - id: list_attempts_address_document_verification
    intent: List attempts of an address verification
    question: Which attempts have been made on an address document verification?
  - id: create_address_document_verification_attempt
    intent: Submit an address document for verification
    question: How do I upload a utility bill as proof of address?
  - id: fetch_attempts_address_document_verification
    intent: Get an address verification attempt
    question: What did the customer submit in one attempt of an address verification?
  - id: fetch_asset_address_document_verification_attempt
    intent: Get assets of an address verification attempt
    question: Can I download the image the customer uploaded for an address verification?
  - id: notify_address_document_verification
    intent: Request a webhook for an address verification
    question: How do I get a webhook notification for an address verification?
  phrasing_ops: 9
  slug: ubble-address-document-verifications-coming-soon-api
- baseURL: https://api.ubble.ai
  baseurl_source: declared
  description: AML verification endpoints documentation.
  name: Ubble AML verifications API
  phrasing_intents:
  - id: create_aml_verification
    intent: Start an AML verification
    question: How do I check a customer's identity against sanctions lists?
  - id: retrieve_aml_verification
    intent: Get an AML verification result
    question: Did the AML check on this customer come back clean?
  phrasing_ops: 2
  slug: ubble-aml-verifications-api
- baseURL: https://api.ubble.ai
  baseurl_source: declared
  description: The Applicants API from Ubble — 3 operation(s) for applicants.
  name: Ubble Applicants API
  phrasing_intents:
  - id: create_applicant
    intent: Create an applicant object
    question: How do I start a new applicant object for identity verification?
  - id: retrieve_applicant
    intent: Get an applicant's record
    question: What details are stored for a particular applicant?
  - id: update_applicant
    intent: Update an applicant's details
    question: Can I change an applicant's email after creation?
  - id: anonymize_applicant
    intent: Anonymize an applicant's personal data
    question: How do I erase an applicant's personal data?
  phrasing_ops: 4
  slug: ubble-applicants-api
- baseURL: https://api.ubble.ai
  baseurl_source: declared
  description: The Bank document verifications (Coming soon) API from Ubble — 8 operation(s) for bank document verifications (coming soon).
  name: Ubble Bank document verifications (Coming soon) API
  phrasing_intents:
  - id: create_bank_document_verification
    intent: Start a bank document verification
    question: How do I verify a user's bank statement for identity?
  - id: retrieve_bank_document_verification
    intent: Get a bank document verification result
    question: What were the results of a bank document verification?
  - id: anonymize_bank_document_verification
    intent: Anonymize a bank document verification
    question: How do I remove personal data from a bank document verification?
  - id: list_attempts_bank_document_verification
    intent: List attempts of a bank document verification
    question: Which attempts were made on a bank document verification?
  - id: create_bank_document_verification_attempt
    intent: Submit a bank document verification attempt
    question: How do I upload a bank statement for a verification?
  - id: fetch_attempts_bank_document_verification
    intent: Get one bank document verification attempt
    question: What did a single bank document verification attempt return?
  - id: fetch_asset_bank_document_verification_attempt
    intent: Get assets of a bank document attempt
    question: Can I download the bank statement image from a verification attempt?
  - id: notify_bank_document_verification
    intent: Request a webhook for a bank document verification
    question: How do I trigger a webhook with the latest bank document verification event?
  phrasing_ops: 9
  slug: ubble-bank-document-verifications-coming-soon-api
- baseURL: https://api.ubble.ai
  baseurl_source: declared
  description: The Business applicants API from Ubble — 2 operation(s) for business applicants.
  name: Ubble Business applicants API
  phrasing_intents:
  - id: create_business_applicant
    intent: Create a business applicant
    question: How do I add a new business applicant for identity verification?
  - id: retrieve_business_applicant
    intent: Get a business applicant
    question: What details are stored on a business applicant?
  phrasing_ops: 2
  slug: ubble-business-applicants-api
- baseURL: https://api.ubble.ai
  baseurl_source: declared
  description: The Company document verifications (Coming soon) API from Ubble — 8 operation(s) for company document verifications (coming soon).
  name: Ubble Company document verifications (Coming soon) API
  phrasing_intents:
  - id: create_company_document_verification
    intent: Start a company document verification
    question: How do I verify the documents of a company account?
  - id: retrieve_company_document_verification
    intent: Get a company document verification
    question: What are the results of a company document verification?
  - id: anonymize_company_document_verification
    intent: Anonymize a company document verification
    question: Can I remove personal data from a company document verification?
  - id: list_attempts_company_document_verification
    intent: List attempts of a company document verification
    question: What attempts have been made on a company document verification?
  - id: create_company_document_verification_attempt
    intent: Submit a document for a company verification
    question: How do I upload documents for a company verification?
  - id: fetch_attempts_company_document_verification
    intent: Get one attempt of a company verification
    question: What did a specific attempt of a company document verification return?
  - id: fetch_asset_company_document_verification_attempt
    intent: Get assets of a company verification attempt
    question: Where is the document image from a company verification attempt?
  - id: notify_company_document_verification
    intent: Request a webhook for a company verification
    question: Can I trigger a webhook for a company document verification?
  phrasing_ops: 9
  slug: ubble-company-document-verifications-coming-soon-api
- baseURL: https://api.ubble.ai
  baseurl_source: declared
  description: The Face authentications API from Ubble — 7 operation(s) for face authentications.
  name: Ubble Face authentications API
  phrasing_intents:
  - id: create_face_authentication
    intent: Start a face authentication
    question: How do I start a face authentication for a customer?
  - id: retrieve_face_authentication
    intent: Get face authentication results
    question: What were the results of a face authentication?
  - id: anonymize_face_authentication
    intent: Anonymize a face authentication
    question: How do I remove the personal data from a face authentication?
  - id: list_attempts_face_authentication
    intent: List attempts of a face authentication
    question: What attempts have been made on a face authentication?
  - id: create_attempt_face_authentication
    intent: Start a new attempt on a face authentication
    question: How do I start another attempt on a face authentication?
  - id: fetch_attempts_face_authentication
    intent: Get one attempt of a face authentication
    question: What happened in a specific attempt of a face authentication?
  - id: retrieve_face_authentication_attempt_assets
    intent: Get assets from a face authentication attempt
    question: Where can I download the face images and videos from an attempt?
  - id: notify_face_authentication
    intent: Request a webhook notification for a face authentication
    question: How do I trigger a webhook with the latest event of a face authentication?
  phrasing_ops: 8
  slug: ubble-face-authentications-api
- baseURL: https://api.ubble.ai
  baseurl_source: declared
  description: API for ID document verification
  name: Ubble ID document verifications API
  phrasing_intents:
  - id: create_id_document_verification
    intent: Start an ID document verification
    question: How do I start verifying a customer's ID document?
  - id: retrieve_id_document_verification
    intent: Get an ID document verification
    question: What are the results of an ID document verification?
  - id: anonymize_id_document_verification
    intent: Anonymize an ID document verification
    question: How do I remove the personal data from an ID document verification?
  - id: list_attempts_id_document_verification
    intent: List attempts of an ID document verification
    question: What attempts have been made on an ID document verification?
  - id: create_id_document_verification_attempt
    intent: Start an ID document verification attempt
    question: How do I submit a driver's license or passport for ID verification?
  - id: fetch_attempts_id_document_verification
    intent: Get an ID document verification attempt
    question: What did a customer submit in one attempt of an ID document verification?
  - id: fetch_asset_id_document_verification_attempt
    intent: Get assets of an ID document verification attempt
    question: Where can I download the front and back images of an ID document attempt?
  - id: notify_id_document_verification
    intent: Request a verification webhook
    question: How do I trigger the webhook after a customer finishes verification?
  phrasing_ops: 9
  slug: ubble-id-document-verifications-api
- baseURL: https://api.ubble.ai
  baseurl_source: declared
  description: The Identity verifications API from Ubble — 9 operation(s) for identity verifications.
  name: Ubble Identity verifications API
  phrasing_intents:
  - id: create_and_start_identity_verification
    intent: Create and start an identity verification
    question: How do I start an identity verification and get the verification URL?
  - id: create_identity_verification
    intent: Create an identity verification
    question: How do I create an identity verification without starting it?
  - id: retrieve_identity_verification
    intent: Get an identity verification's results
    question: What were the results of an identity verification?
  - id: anonymize_identity_verification
    intent: Anonymize an identity verification
    question: How do I remove personal data from an identity verification?
  - id: list_attempts
    intent: List attempts of an identity verification
    question: What attempts have been made on an identity verification?
  - id: create_attempt
    intent: Start a new attempt on an identity verification
    question: How do I let a user retry an identity verification?
  - id: fetch_attempts
    intent: Get one attempt of an identity verification
    question: What did a user submit in a specific attempt of an IDV?
  - id: retrieve_identity_verification_attempt_assets
    intent: Get assets from an identity verification attempt
    question: Where can I see the face images and documents a user submitted in an IDV attempt?
  phrasing_ops: 10
  slug: ubble-identity-verifications-api
- baseURL: https://api.ubble.ai
  baseurl_source: declared
  description: The Service status API from Ubble — 1 operation(s) for service status.
  name: Ubble Service status API
  phrasing_intents:
  - id: retrieve_api_health
    intent: Check the verification API health
    question: Is the identity verification API up and responding?
  phrasing_ops: 1
  slug: ubble-service-status-api
- baseURL: https://api.ubble.ai
  baseurl_source: declared
  description: The Website verifications (Coming soon) API from Ubble — 4 operation(s) for website verifications (coming soon).
  name: Ubble Website verifications (Coming soon) API
  phrasing_intents:
  - id: create_website_verification
    intent: Start a website verification
    question: How do I start a verification of a website?
  - id: retrieve_website_verification
    intent: Get a website verification result
    question: What did the website verification find?
  - id: anonymize_website_verification
    intent: Anonymize a website verification
    question: How do I remove personal data from a website verification?
  - id: notify_website_verification
    intent: Request a webhook for a website verification
    question: How do I get a webhook call for a website verification?
  phrasing_ops: 4
  slug: ubble-website-verifications-coming-soon-api
artifact_total: 30
asyncapis:
- description: ''
  name: Ubble Webhooks
  slug: ubble-webhooks
collections:
- collection_type: open
  name: Checkout.com - Identity Verification Address document verifications (Coming soon) Address document verifications (Coming soon) Address document verifications (Coming soon) API
  slug: open-ubble-address-document-verifications-coming-soon-api
- collection_type: open
  name: Checkout.com - Identity Verification Address document verifications (Coming soon) Address document verifications (Coming soon) AML verifications API
  slug: open-ubble-aml-verifications-api
- collection_type: open
  name: Checkout.com - Identity Verification Address document verifications (Coming soon) Address document verifications (Coming soon) Applicants API
  slug: open-ubble-applicants-api
- collection_type: open
  name: Checkout.com - Identity Verification Address document verifications (Coming soon) Address document verifications (Coming soon) Bank document verifications (Coming soon) API
  slug: open-ubble-bank-document-verifications-coming-soon-api
- collection_type: open
  name: Checkout.com - Identity Verification Address document verifications (Coming soon) Address document verifications (Coming soon) Business applicants API
  slug: open-ubble-business-applicants-api
- collection_type: open
  name: Checkout.com - Identity Verification Address document verifications (Coming soon) Address document verifications (Coming soon) Company document verifications (Coming soon) API
  slug: open-ubble-company-document-verifications-coming-soon-api
- collection_type: open
  name: Checkout.com - Identity Verification Address document verifications (Coming soon) Address document verifications (Coming soon) Face authentications API
  slug: open-ubble-face-authentications-api
- collection_type: open
  name: Checkout.com - Identity Verification Address document verifications (Coming soon) Address document verifications (Coming soon) ID document verifications API
  slug: open-ubble-id-document-verifications-api
- collection_type: open
  name: Checkout.com - Identity Verification Address document verifications (Coming soon) Address document verifications (Coming soon) Identity verifications API
  slug: open-ubble-identity-verifications-api
- collection_type: open
  name: Checkout.com - Identity Verification Address document verifications (Coming soon) Address document verifications (Coming soon) Service status API
  slug: open-ubble-service-status-api
- collection_type: open
  name: Checkout.com - Identity Verification Address document verifications (Coming soon) Address document verifications (Coming soon) Website verifications (Coming soon) API
  slug: open-ubble-website-verifications-coming-soon-api
common:
- group: other
  title: Checkout.com
  type: ParentCompany
  url: https://apis.io/providers/checkout-com/
- group: company
  title: ''
  type: Website
  url: https://www.ubble.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.ubble.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ubble.ai/docs/introduction/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ubble.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ubble.ai/docs/introduction/before-you-begin
- group: operate
  title: ''
  type: Support
  url: mailto:support.idv@checkout.com
- group: company
  title: ''
  type: Blog
  url: https://www.checkout.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ubbleai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ubble.ai/
- group: start
  title: ''
  type: Login
  url: https://dashboard.ubble.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.checkout.com/legal/terms-and-policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.checkout.com/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.checkout.com/products/identity-verification
- group: auth
  href: https://artifacts.apis.io/ubble/security/ubble-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ubble-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ubble/security/ubble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubble-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ubble/authentication/ubble-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ubble-authentication.yml
- group: design
  href: https://artifacts.apis.io/ubble/conventions/ubble-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ubble-conventions.yml
- group: design
  href: https://artifacts.apis.io/ubble/errors/ubble-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ubble-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ubble/errors/ubble-response-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/ubble-response-codes.yml
- group: design
  href: https://artifacts.apis.io/ubble/lifecycle/ubble-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ubble-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ubble/changelog/ubble-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ubble-changelog.yml
- group: start
  href: https://artifacts.apis.io/ubble/sandbox/ubble-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ubble-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ubble/components/ubble-components.yml
  title: ''
  type: Components
  url: components/ubble-components.yml
- group: design
  href: https://artifacts.apis.io/ubble/data-model/ubble-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ubble-data-model.yml
- group: design
  href: https://artifacts.apis.io/ubble/asyncapi/ubble-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ubble-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ubble/mcp/ubble-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ubble-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ubble/llms/ubble-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ubble-llms.txt
- group: other
  href: https://artifacts.apis.io/ubble/overlays/ubble-identity-verification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ubble-identity-verification-overlay.yaml
- group: design
  href: https://artifacts.apis.io/ubble/conformance/ubble-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ubble-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ubble/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Ubble is a Paris-founded identity verification company, now part of Checkout.com and operated as the Checkout.com Identity Verification (Identities) solution. Its API at api.ubble.ai powers video-based identity verification, ID document verification, AML screening with ongoing monitoring, biometric face authentication, and address/bank/company document and website verifications, with a hosted capture flow, CloudEvents webhooks signed with ECDSA/SHA-512, and a published OpenAPI 3.0.3 contract.
image: https://raw.githubusercontent.com/ubbleai/docs/main/cko_doc_logo.png
layout: provider
modified: '2026-07-21'
name: Ubble
nav: Providers
network: true
overview: 'Ubble publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Address document verifications (Coming soon) API, AML verifications API, Applicants API, and 8 more. Tagged areas include Company, Identity Verification, KYC, AML, and Biometrics.


  The Ubble catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ubble''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 24 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Ubble API Rules
  rule_count: 45
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 13
  slug: ubble-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 17.9
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.43
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 58.7
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 46.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ubble/ubble-2026-08-17T082623.png
security:
- kind: authentication
  name: Ubble Authentication
  slug: ubble-authentication
  summary_line: http-basic/mutualTLS · 2 schemes
- kind: domain-security
  name: Ubble Domain Security
  slug: ubble-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Ubble Trust Center
  slug: ubble-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: Screen an applicant for AML risk with Ubble
  slug: ubble-aml-screening
  url: https://artifacts.apis.io/ubble/skills/ubble-aml-screening.md
- name: Re-authenticate a returning user with Ubble face authentication
  slug: ubble-face-authentication
  url: https://artifacts.apis.io/ubble/skills/ubble-face-authentication.md
- name: Verify a person's identity with Ubble (Checkout.com Identities API)
  slug: ubble-verify-identity
  url: https://artifacts.apis.io/ubble/skills/ubble-verify-identity.md
slug: ubble
tags:
- Company
- Identity Verification
- KYC
- AML
- Biometrics
- Face Authentication
- Document Verification
- Fraud Prevention
- Compliance
- Fintech
website: https://www.ubble.ai/
---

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
  - sandbox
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
    cli: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Gridlines Agentic Access
  operation_count: 32
  slug: gridline-agentic-access
  summary_line: 32 operations · 16 acting
api_count: 6
apis:
- baseURL: https://api.gridlines.io
  baseurl_source: declared
  description: The Deepfake API from Gridlines — 6 operation(s) for deepfake.
  name: Gridlines Deepfake API
  phrasing_intents:
  - id: post-profile-api-deepfake-image-init
    intent: Check an image for deepfakes
    question: How do I detect if a selfie or ID photo is a deepfake?
  - id: get-profile-api-deepfake-image-status
    intent: Check an image deepfake lookup
    question: Has my image deepfake check finished?
  - id: post-profile-api-deepfake-video-init
    intent: Check a video for deepfakes
    question: Is this video AI-generated or lip-synced?
  - id: get-profile-api-deepfake-video-status
    intent: Check a video deepfake lookup
    question: Has my video deepfake check finished?
  - id: post-profile-api-deepfake-audio-init
    intent: Check an audio clip for deepfakes
    question: Can I verify that this voice recording isn't synthetic?
  - id: get-profile-api-deepfake-audio-status
    intent: Check an audio deepfake lookup
    question: Has my audio deepfake check finished?
  phrasing_ops: 6
  slug: gridline-deepfake-api
- baseURL: https://api.gridlines.io
  baseurl_source: declared
  description: The Digilocker API from Gridlines — 6 operation(s) for digilocker.
  name: Gridlines Digilocker API
  phrasing_intents:
  - id: post-digilocker-init
    intent: Start a DigiLocker ID verification
    question: How do I start a DigiLocker ID verification for a user?
  - id: get-digilocker-issued_files
    intent: List documents issued to the user
    question: Which documents have been issued to the user in DigiLocker?
  - id: post-digilocker-issued_file
    intent: Fetch a specific issued document
    question: How do I download a specific document the user chose from DigiLocker?
  - id: get-digilocker-eaadhaar
    intent: Get the user's e-Aadhaar
    question: How do I fetch the user's e-Aadhaar from DigiLocker?
  - id: post-digilocker-pan-pull-document
    intent: Add a PAN to the user's DigiLocker account
    question: How do I add a PAN to a user's DigiLocker account?
  - id: post-digilocker-verify-account
    intent: Verify a mobile number is linked to DigiLocker
    question: How do I check whether a mobile number is already registered with DigiLocker?
  phrasing_ops: 6
  slug: gridline-digilocker-api
- baseURL: https://api.gridlines.io
  baseurl_source: declared
  description: The E-Sign API from Gridlines — 4 operation(s) for e-sign.
  name: Gridlines E Sign API
  phrasing_intents:
  - id: post-profile-api-esign-init
    intent: Start an e-signature transaction
    question: How do I start a digital signature session for a document?
  - id: post-profile-api-esign-fetch-document-signed
    intent: Get the signed document
    question: Where do I download the document after it is signed?
  - id: post-profile-api-esign-fetch-status
    intent: Check an e-signature transaction status
    question: Has the e-signature transaction completed yet?
  - id: post-profile-api-esign-fetch-audit-trail
    intent: Get the e-signature audit trail
    question: Can I see who signed a document and when?
  phrasing_ops: 4
  slug: gridline-e-sign-api
- baseURL: https://api.gridlines.io
  baseurl_source: declared
  description: The Face Api API from Gridlines — 1 operation(s) for face api.
  name: Gridlines Face API
  phrasing_intents:
  - id: post-face-api-face-verify
    intent: Compare two photos to verify identity
    question: How do I check whether a selfie matches a document photo?
  phrasing_ops: 1
  slug: gridline-face-api-api
- baseURL: https://api.gridlines.io
  baseurl_source: declared
  description: The Individual API from Gridlines — 1 operation(s) for individual.
  name: Gridlines Individual API
  phrasing_intents:
  - id: post-profile-api-individual-educational-document-ocr
    intent: Extract academic details from a degree certificate
    question: How do I read the university, degree and passing year from a degree certificate?
  phrasing_ops: 1
  slug: gridline-individual-api
- baseURL: https://api.gridlines.io
  baseurl_source: declared
  description: The Liveness API from Gridlines — 1 operation(s) for liveness.
  name: Gridlines Liveness API
  phrasing_intents:
  - id: post-liveness-passive-check
    intent: Check a selfie for liveness
    question: Is this selfie of a real person or a screen print?
  phrasing_ops: 1
  slug: gridline-liveness-api
- baseURL: https://api.gridlines.io
  baseurl_source: declared
  description: The Pull Education Documents API from Gridlines — 2 operation(s) for pull education documents.
  name: Gridlines Pull Education Documents API
  phrasing_intents:
  - id: get-digilocker-education-issuers
    intent: List education institutes in DigiLocker
    question: Which education institutes and documents can a user share from their DigiLocker account?
  - id: post-digilocker-education-pull-document
    intent: Pull an education document into DigiLocker
    question: How do I add a degree certificate to a user's DigiLocker account?
  phrasing_ops: 2
  slug: gridline-pull-education-documents-api
- baseURL: https://api.gridlines.io
  baseurl_source: declared
  description: The UIDAI OVSE API from Gridlines — 2 operation(s) for uidai ovse.
  name: Gridlines UIDAI OVSE API
  phrasing_intents:
  - id: post-uidai-api-ovse-generate-qr
    intent: Generate a QR for Aadhaar data extraction
    question: How do I start a two-step Aadhaar data extraction with a QR code?
  - id: get-uidai-api-ovse-status
    intent: Fetch Aadhaar data after QR scan
    question: Did the user accept the Aadhaar data extraction after scanning the QR?
  phrasing_ops: 2
  slug: gridline-uidai-ovse-api
- baseURL: https://api.gridlines.io
  baseurl_source: declared
  description: The Utility API from Gridlines — 6 operation(s) for utility.
  name: Gridlines Utility API
  phrasing_intents:
  - id: post-profile-api-utility-fetch-digipin-from-lat-long
    intent: Convert GPS coordinates to a Digipin
    question: How do I turn a latitude and longitude into a Digipin?
  - id: postProfileApiAddressGeocode
    intent: Geocode a free-text address
    question: How do I turn a street address into latitude and longitude?
  - id: postProfileApiAddressReverseGeocode
    intent: Reverse-geocode GPS coordinates to an address
    question: How do I turn latitude and longitude into a readable address?
  - id: post-profile-api-utility-fetch-lat-long-from-digipin
    intent: Get GPS coordinates from a Digipin
    question: How do I get the latitude and longitude behind a Digipin?
  - id: post-profile-api-utility-fetch-distance-between-digipins
    intent: Calculate the distance between two Digipins
    question: How far apart are two Digipins?
  - id: post-profile-api-utility-string-compare-api
    intent: Compare two strings for similarity
    question: How similar are two names or text fields?
  phrasing_ops: 6
  slug: gridline-utility-api
- baseURL: https://api.gridlines.io
  baseurl_source: declared
  description: The Workflow Mgmt API from Gridlines — 3 operation(s) for workflow mgmt.
  name: Gridlines Workflow Mgmt API
  phrasing_intents:
  - id: postWorkflowMgmtApiApplicationInit
    intent: Start a workflow application
    question: How do I kick off a KYC onboarding journey for a new user?
  - id: getWorkflowMgmtApiApplicationByApplicationIdDetails
    intent: Get full application details
    question: What status is a workflow application in and what checks has it passed?
  - id: getWorkflowMgmtApiApplicationByApplicationId
    intent: Get an application's URL
    question: Where can a user continue their workflow application?
  phrasing_ops: 3
  slug: gridline-workflow-mgmt-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/gridline/capabilities/gridline-capability-edges.yml
  title: Gridlines Business Capability Map
  type: CapabilityMap
  url: capabilities/gridline-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gridline/agentic-access/gridline-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gridline-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gridline/rate-limits/gridline-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gridline-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gridline/rules/gridline-rules.yml
  title: ''
  type: Spectral
  url: rules/gridline-rules.yml
- group: design
  href: https://artifacts.apis.io/gridline/json-ld/gridline-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gridline-context.jsonld
- group: design
  href: https://artifacts.apis.io/gridline/vocabulary/gridline-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gridline-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gridline/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gridline/data-model/gridline-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gridline-data-model.yml
- group: design
  href: https://artifacts.apis.io/gridline/conventions/gridline-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gridline-conventions.yml
- group: design
  href: https://artifacts.apis.io/gridline/conventions/gridline-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gridline-conventions.yml
- group: start
  href: https://artifacts.apis.io/gridline/sandbox/gridline-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gridline-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/gridline/lifecycle/gridline-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gridline-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gridline/lifecycle/gridline-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gridline-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gridline/conformance/gridline-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gridline-conformance.yml
- group: other
  href: https://artifacts.apis.io/gridline/overlays/gridline-aadhaar-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gridline-aadhaar-overlay.yaml
- group: build
  href: https://artifacts.apis.io/gridline/integrations/gridline-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gridline-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/gridline/components/gridline-components.yml
  title: ''
  type: Components
  url: components/gridline-components.yml
- group: auth
  href: https://artifacts.apis.io/gridline/authentication/gridline-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gridline-authentication.yml
- group: design
  href: https://artifacts.apis.io/gridline/errors/gridline-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gridline-problem-types.yml
- group: other
  href: https://artifacts.apis.io/gridline/hosts/gridline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gridline-hosts.yml
- group: other
  href: https://artifacts.apis.io/gridline/vendors/gridline-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gridline-vendors.yml
- group: build
  href: https://artifacts.apis.io/gridline/packages/gridline-packages.yml
  title: ''
  type: SDKs
  url: packages/gridline-packages.yml
- group: build
  href: https://artifacts.apis.io/gridline/packages/gridline-packages.yml
  title: ''
  type: Packages
  url: packages/gridline-packages.yml
- group: auth
  href: https://artifacts.apis.io/gridline/security/gridline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gridlines.io/
- group: docs
  title: ''
  type: Documentation
  url: https://gridlines.stoplight.io/
- group: docs
  title: ''
  type: APIReference
  url: https://gridlines.stoplight.io/
- group: start
  title: ''
  type: Login
  url: https://app.gridlines.io/
- group: operate
  title: ''
  type: Support
  url: https://ongrid.in/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ongrid.in/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ongrid.in/terms-of-service
- group: other
  href: https://artifacts.apis.io/gridline/privacy/gridline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gridline-privacy-policy.yml
created: '2026-10-28'
description: Gridlines is a digital onboarding infrastructure platform, branded "Gridlines by OnGrid" and operated by Handy Online Solutions Private Limited (India), for verifying customers, workers, partners, merchants and borrowers. It offers verification APIs and configurable workflows for identity checks, video KYC, Aadhaar offline verification (OVSE), DigiLocker, eSign and fraud-risk assessment, with SDKs, webhooks/status callbacks and a sandbox documented on its Stoplight developer portal, serving BFSI, lending, insurance, fintech, workforce, mobility/logistics and marketplace businesses.
image: https://gridlines.io/gridlines-logo.png
json_schemas:
- name: E-Sign-Init-Request
  property_count: 2
  slug: gridline-e-sign-init-request
jsonld:
- class_count: 7
  name: Gridline Context
  property_count: 24
  slug: gridline-context
layout: provider
modified: '2026-10-28'
name: Gridlines
nav: Providers
network: true
overview: 'Gridlines publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Deepfake API, Digilocker API, E Sign API, and 7 more. Tagged areas include Company, Onboarding, Identity Verification, KYC, and E-signing.


  The Gridlines catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gridlines'' developer surface includes sandbox, authentication, documentation, API reference, support, and 27 more developer resources.'
plans:
- name: Gridlines Plans Pricing
  plan_count: 0
  slug: gridline-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Gridlines Rate Limits
  slug: gridline-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Gridlines API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 1
  slug: gridline-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 49.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.67
  coverage:
    artifact_dirs: 37
    catalog_earned: 70.2
    catalog_earned_first_party: 8.0
    catalog_gap: 44.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 72.8
    developer_ergonomics: 48.3
    discoverability: 71.4
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/gridline/gridline-2026-11-03T133107.png
security:
- kind: authentication
  name: Gridlines Authentication
  slug: gridline-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Gridlines Domain Security
  slug: gridline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: gridline-aadhaar-ovse-verification
  slug: gridline-aadhaar-ovse-verification
  url: https://artifacts.apis.io/gridline/skills/gridline-aadhaar-ovse-verification.md
- name: gridline-deepfake-check
  slug: gridline-deepfake-check
  url: https://artifacts.apis.io/gridline/skills/gridline-deepfake-check.md
- name: gridline-digilocker-document-fetch
  slug: gridline-digilocker-document-fetch
  url: https://artifacts.apis.io/gridline/skills/gridline-digilocker-document-fetch.md
- name: gridline-esign-document
  slug: gridline-esign-document
  url: https://artifacts.apis.io/gridline/skills/gridline-esign-document.md
- name: gridline-selfie-face-verification
  slug: gridline-selfie-face-verification
  url: https://artifacts.apis.io/gridline/skills/gridline-selfie-face-verification.md
slug: gridline
tags:
- Company
- Onboarding
- Identity Verification
- KYC
- E-signing
- Fraud Prevention
- VideoKYC
- Digital Onboarding
- Fintech
website: https://gridlines.io/
---

---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: HyperVerge Agentic Access
  operation_count: 18
  slug: hyperverge-agentic-access
  summary_line: 18 operations · 11 acting
api_count: 1
apis:
- description: Passive liveness / presentation-attack detection from a single selfie, trained on 850M+ liveness checks. Delivered primarily through HyperVerge's mobile SDKs and the hosted onboarding Workflow; a stan
  name: HyperVerge Liveness Detection
  slug: hyperverge-liveness-api
- baseURL: https://ind-docs.hyperverge.co/v2.0
  baseurl_source: declared
  description: Central/government database verification for Indian documents.
  name: HyperVerge Database Verification API
  phrasing_intents:
  - id: verifyHealthCheck
    intent: Check connectivity to the verification API
    question: Is the verification API up and reachable?
  - id: verifyPAN
    intent: Verify a PAN against name and DOB
    question: Can I confirm a PAN number matches the name and date of birth on file?
  - id: getNameFromPAN
    intent: Get the name registered on a PAN
    question: Who is the registered holder of a given PAN number?
  - id: checkDL
    intent: Verify a driving license
    question: Can I verify a driving license number against a date of birth?
  - id: checkVoterId
    intent: Verify a Voter ID (EPIC) number
    question: Can I verify a Voter ID number?
  - id: checkBankAccount
    intent: Verify a bank account
    question: Can I verify a bank account number and IFSC?
  phrasing_ops: 6
  slug: hyperverge-database-verification-api
- baseURL: https://ind-docs.hyperverge.co/v2.0
  baseurl_source: declared
  description: Selfie-to-ID / selfie-to-selfie face comparison.
  name: HyperVerge Face Match API
  phrasing_intents:
  - id: faceMatchHealthCheck
    intent: Check the face match service is reachable
    question: Is the face match verification service up and responding?
  - id: verifyPair
    intent: Match a selfie against an ID or another selfie
    question: Can I check whether a selfie and an ID photo are of the same person?
  phrasing_ops: 2
  slug: hyperverge-face-match-api
- baseURL: https://ind-docs.hyperverge.co/v2.0
  baseurl_source: declared
  description: Cross-validation of user input against OCR/QR extraction output.
  name: HyperVerge Input Validation API
  phrasing_intents:
  - id: validatePANInput
    intent: Cross-validate a PAN against OCR
    question: How do I check whether a user's entered PAN matches the card's OCR result?
  - id: validateAadhaarInput
    intent: Cross-validate an Aadhaar against OCR or QR
    question: How do I verify an Aadhaar number a user typed against the OCR or QR scan?
  - id: validatePassportInput
    intent: Cross-validate a passport against OCR
    question: How do I confirm a user's entered passport details against the OCR scan?
  - id: validateVoterIdInput
    intent: Cross-validate a Voter ID against OCR
    question: How do I check a user's entered Voter ID against the OCR scan?
  phrasing_ops: 4
  slug: hyperverge-input-validation-api
- baseURL: https://ind-docs.hyperverge.co/v2.0
  baseurl_source: declared
  description: Document OCR and KYC field extraction for Indian identity documents.
  name: HyperVerge KYC OCR API
  phrasing_intents:
  - id: readKYC
    intent: Auto-detect and extract KYC fields from any Indian document
    question: How do I extract name, DOB and ID number from any Indian government ID image?
  - id: readPAN
    intent: Extract fields from an Indian PAN card
    question: Can I extract the name, PAN number and DOB from a PAN card image?
  - id: readAadhaar
    intent: Extract fields from an Indian Aadhaar card
    question: Can I read the name, gender and DOB from an Aadhaar card?
  - id: readPassport
    intent: Extract fields from an Indian passport
    question: Can I extract passport number, name and DOB from an Indian passport image?
  - id: readVoterID
    intent: Extract fields from an Indian Voter ID (EPIC) card
    question: Can I read the name, gender and EPIC number from a Voter ID card?
  phrasing_ops: 5
  slug: hyperverge-kyc-ocr-api
- baseURL: https://ind-docs.hyperverge.co/v2.0
  baseurl_source: declared
  description: Fuzzy and direct field matching.
  name: HyperVerge Matching API
  phrasing_intents:
  - id: matchFields
    intent: Compare two values across identity fields
    question: Can I check whether two names or addresses match across a verification field?
  phrasing_ops: 1
  slug: hyperverge-matching-api
artifact_total: 19
collections:
- collection_type: open
  name: HyperVerge Identity Verification Database Verification API
  slug: open-hyperverge-database-verification-api
- collection_type: open
  name: HyperVerge Identity Verification Database Verification Face Match API
  slug: open-hyperverge-face-match-api
- collection_type: open
  name: HyperVerge Identity Verification Database Verification Input Validation API
  slug: open-hyperverge-input-validation-api
- collection_type: open
  name: HyperVerge Identity Verification Database Verification KYC OCR API
  slug: open-hyperverge-kyc-ocr-api
- collection_type: open
  name: HyperVerge Identity Verification Database Verification Matching API
  slug: open-hyperverge-matching-api
- collection_type: open
  name: HyperVerge Identity Verification API
  slug: open-hyperverge
common:
- group: other
  href: https://artifacts.apis.io/hyperverge/capabilities/hyperverge-capability-edges.yml
  title: HyperVerge Business Capability Map
  type: CapabilityMap
  url: capabilities/hyperverge-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://hyperverge.co/pricing/
- group: company
  title: ''
  type: Blog
  url: https://hyperverge.co/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://hyperverge.co/news/feed/
- group: agent
  href: https://artifacts.apis.io/hyperverge/agentic-access/hyperverge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hyperverge-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hyperverge/security/hyperverge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperverge-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hyperverge/authentication/hyperverge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyperverge-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hyperverge
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hyperverge
- group: company
  title: ''
  type: Website
  url: https://hyperverge.co
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.hyperverge.co/
- group: commercial
  href: https://artifacts.apis.io/hyperverge/plans/hyperverge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperverge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hyperverge/rate-limits/hyperverge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hyperverge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hyperverge/finops/hyperverge-finops.yml
  title: ''
  type: FinOps
  url: finops/hyperverge-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://hyperverge.co/blog/
created: '2026-07-12'
description: HyperVerge is an AI-based identity verification and customer onboarding platform (India-HQ, global) providing document OCR and KYC extraction, face match, passive liveness, government/central database verification, and field matching. Its REST APIs extract and verify Indian identity documents (PAN, Aadhaar, Passport, Voter ID, Driving License), match a selfie against an ID photo, and validate user input against central databases for onboarding, AML, and fraud prevention. APIs are region-hosted (India `ind-*`, plus APAC/other regions) and authenticated with an appId and appKey issued by HyperVerge; enterprise onboarding is required to obtain credentials.
finops:
- has_sources: true
  method: generated
  name: HyperVerge Finops
  primary_unit: ''
  service_category: Identity and Fraud Prevention
  slug: hyperverge-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hyperverge.png
layout: provider
modified: '2026-10-06'
name: HyperVerge
nav: Providers
network: true
overview: 'HyperVerge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Database Verification API, Face Match API, Input Validation API, and 3 more. Tagged areas include Identity Verification, KYC, Face Authentication, Liveness, and Document Verification.


  The HyperVerge catalog on APIs.io includes 1 Spectral governance ruleset.


  HyperVerge''s developer surface includes pricing, engineering blog, authentication, documentation, and 11 more developer resources.'
plans:
- name: HyperVerge Plans Pricing
  plan_count: 3
  slug: hyperverge-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: HyperVerge Rate Limits
  slug: hyperverge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: HyperVerge API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 1
  slug: hyperverge-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 17.9
      score: 7.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.54
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.5
    catalog_earned_first_party: 12.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 57.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hyperverge/hyperverge-2026-07-25T221937.png
security:
- kind: authentication
  name: HyperVerge Authentication
  slug: hyperverge-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: HyperVerge Domain Security
  slug: hyperverge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hyperverge
tags:
- Identity Verification
- KYC
- Face Authentication
- Liveness
- Document Verification
- India
- AML
- Onboarding
- Fraud Prevention
- Artificial Intelligence
website: https://hyperverge.co
---

---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://ekyc-platform-ph-staging.trustingsocial.com/api
  baseurl_source: declared
  description: TrustVision eKYC Platform and service APIs (Initialize, Vision Score, Face Authentication, Behavioral Biometrics, SIM Verification, Mule Account Database) as documented publicly at ekyc.trustingsocial
  name: TrustVision eKYC Platform API
  slug: trusting-social-api
- description: Single-purpose, HMAC-signed eKYC Core endpoints (image/file upload, face compare, liveness, face search/index, ID card OCR, sanity and tampering checks, NFC verification, transactions, metadata) docum
  name: TrustVision eKYC Core API
  slug: ekyc-core-api
artifact_total: 18
common:
- group: design
  href: https://artifacts.apis.io/trusting-social/rules/trusting-social-rules.yml
  title: ''
  type: Spectral
  url: rules/trusting-social-rules.yml
- group: design
  href: https://artifacts.apis.io/trusting-social/json-ld/trusting-social-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trusting-social-context.jsonld
- group: design
  href: https://artifacts.apis.io/trusting-social/vocabulary/trusting-social-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trusting-social-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trusting-social/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trusting-social/data-model/trusting-social-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trusting-social-data-model.yml
- group: design
  href: https://artifacts.apis.io/trusting-social/components/trusting-social-components.yml
  title: ''
  type: Components
  url: components/trusting-social-components.yml
- group: design
  href: https://artifacts.apis.io/trusting-social/conventions/trusting-social-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trusting-social-conventions.yml
- group: start
  href: https://artifacts.apis.io/trusting-social/sandbox/trusting-social-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trusting-social-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/trusting-social/authentication/trusting-social-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trusting-social-authentication.yml
- group: design
  href: https://artifacts.apis.io/trusting-social/lifecycle/trusting-social-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trusting-social-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trusting-social/errors/trusting-social-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/trusting-social-error-codes.yml
- group: design
  href: https://artifacts.apis.io/trusting-social/errors/trusting-social-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trusting-social-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trusting-social/conformance/trusting-social-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trusting-social-conformance.yml
- group: other
  href: https://artifacts.apis.io/trusting-social/overlays/trusting-social-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trusting-social-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trusting-social/llms/trusting-social-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trusting-social-llms.txt
- group: other
  href: https://artifacts.apis.io/trusting-social/hosts/trusting-social-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trusting-social-hosts.yml
- group: other
  href: https://artifacts.apis.io/trusting-social/vendors/trusting-social-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trusting-social-vendors.yml
- group: build
  href: https://artifacts.apis.io/trusting-social/packages/trusting-social-packages.yml
  title: ''
  type: SDKs
  url: packages/trusting-social-packages.yml
- group: build
  href: https://artifacts.apis.io/trusting-social/packages/trusting-social-packages.yml
  title: ''
  type: Packages
  url: packages/trusting-social-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://ekyc.trustingsocial.com/ekyc-core/integration-use-case/index
- group: auth
  href: https://artifacts.apis.io/trusting-social/security/trusting-social-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trusting-social-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trustingsocial.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ekyc.trustingsocial.com/
- group: docs
  title: ''
  type: APIReference
  url: https://ekyc.trustingsocial.com/api-docs/ekyc-platform-api/platform-api/
- group: company
  title: ''
  type: Blog
  url: https://www.trustingsocial.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.trustingsocial.com/contact-us/
- group: company
  title: ''
  type: AboutUs
  url: https://www.trustingsocial.com/about-us/
- group: company
  title: ''
  type: Careers
  url: https://www.trustingsocial.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trustingsocial.com/policy-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trustingsocial.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trustingsocial
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.trustingsocial.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Trusting Social (operated by Trust IQ Pte. Ltd., headquartered at Suntec Tower 2, Singapore) is an AI fintech company that advances data science and technology to deliver financial access for all. It offers AI-powered credit risk, identity and acquisition solutions to the lending industry across India, Indonesia, Vietnam and the Philippines, including Trust Scores for alternative-data underwriting and fraud insights, TrustVision eKYC solutions for digital onboarding with facial recognition, liveness and document checks (exposed through the eKYC Core and eKYC Platform APIs and mobile SDKs), Smart Customer Acquisition for digital lending, and AI agents for enterprises.
image: https://www.trustingsocial.com/static/preview-image-e66fc1e00744916766ee6e82d7117634.jpg
json_schemas:
- name: PostV1FaceAuthUnlockResponse
  property_count: 24
  slug: trusting-social-post-v1-face-auth-unlock-response
- name: PostV1FaceAuthUnregisterResponse
  property_count: 22
  slug: trusting-social-post-v1-face-auth-unregister-response
- name: PostV1MixCompareFacesSyncResponse
  property_count: 10
  slug: trusting-social-post-v1-mix-compare-faces-sync-response
- name: PostV1ReportMuleAccountResponse
  property_count: 9
  slug: trusting-social-post-v1-report-mule-account-response
- name: PostV1SimVerificationSendOtpResponse
  property_count: 10
  slug: trusting-social-post-v1-sim-verification-send-otp-response
- name: PostV1VisionScoreResponse
  property_count: 11
  slug: trusting-social-post-v1-vision-score-response
jsonld:
- class_count: 20
  name: Trusting Social Context
  property_count: 77
  slug: trusting-social-context
layout: provider
modified: '2026-12-24'
name: Trusting Social
nav: Providers
network: true
overview: 'Trusting Social is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including TrustVision eKYC Platform API, and 1 more. Tagged areas include Company, Fintech, Credit Scoring, Identity Verification, and eKYC.


  The Trusting Social catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trusting Social''s developer surface includes sandbox, authentication, getting-started guide, documentation, API reference, engineering blog, support, and 24 more developer resources.'
plans:
- name: Trusting Social Plans Pricing
  plan_count: 0
  slug: trusting-social-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Trusting Social Rate Limits
  slug: trusting-social-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Trusting Social API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: trusting-social-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 32.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.36
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Trusting Social Authentication
  slug: trusting-social-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Trusting Social Domain Security
  slug: trusting-social-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: behavioral-biometrics
  slug: trusting-social-behavioral-biometrics
  url: https://artifacts.apis.io/trusting-social/skills/trusting-social-behavioral-biometrics.md
- name: ekyc-onboarding
  slug: trusting-social-ekyc-onboarding
  url: https://artifacts.apis.io/trusting-social/skills/trusting-social-ekyc-onboarding.md
- name: face-auth-management
  slug: trusting-social-face-auth-management
  url: https://artifacts.apis.io/trusting-social/skills/trusting-social-face-auth-management.md
- name: fraud-signals
  slug: trusting-social-fraud-signals
  url: https://artifacts.apis.io/trusting-social/skills/trusting-social-fraud-signals.md
slug: trusting-social
tags:
- Company
- Fintech
- Credit Scoring
- Identity Verification
- eKYC
- Fraud Prevention
- Artificial Intelligence
- Lending
website: https://www.trustingsocial.com/
---

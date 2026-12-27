---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
- acting_count: 21
  human_in_the_loop: 0
  name: ID Analyzer Agentic Access
  operation_count: 34
  slug: idanalyzer-agentic-access
  summary_line: 34 operations · 21 acting
api_count: 13
apis:
- description: REST API for 1:1 face matching between an identity document photo and a live selfie or uploaded image. Includes passive liveness detection to prevent spoofing with photos, videos, or masks, and deepfa
  name: ID Analyzer Biometric API
  slug: biometric-api
- description: REST API for Anti-Money Laundering (AML) and Politically Exposed Persons (PEP) screening. Searches global sanctions lists, watchlists, and PEP databases to support regulatory compliance obligations.
  name: ID Analyzer AML Screening API
  slug: aml-api
- description: Hosted drop-in KYC verification flow with embedded pages and QR code support. Enables businesses to launch a fully branded identity verification experience without building a front-end, with webhook c
  name: ID Analyzer DocuPass API
  slug: docupass-api
- description: 'REST API for storing, retrieving, updating, and exporting identity verification records with audit trails. Supports GDPR-compliant data lifecycle management including file attachments and transaction '
  name: ID Analyzer Transaction Vault API
  slug: transaction-vault-api
- baseURL: https://api2.idanalyzer.com
  baseurl_source: declared
  description: Account profile and usage
  name: ID Analyzer Account API
  slug: idanalyzer-account-api
- baseURL: https://api2.idanalyzer.com
  baseurl_source: declared
  description: Anti-Money Laundering and sanctions screening
  name: ID Analyzer AML API
  slug: idanalyzer-aml-api
- baseURL: https://api2.idanalyzer.com
  baseurl_source: declared
  description: Face matching and liveness detection
  name: ID Analyzer Biometric API
  slug: idanalyzer-biometric-api
- baseURL: https://api2.idanalyzer.com
  baseurl_source: declared
  description: Contract template management and document generation
  name: ID Analyzer Contract API
  slug: idanalyzer-contract-api
- baseURL: https://api2.idanalyzer.com
  baseurl_source: declared
  description: Hosted KYC verification sessions
  name: ID Analyzer Docupass API
  slug: idanalyzer-docupass-api
- baseURL: https://api2.idanalyzer.com
  baseurl_source: declared
  description: KYC profile management
  name: ID Analyzer Profile API
  slug: idanalyzer-profile-api
- baseURL: https://api2.idanalyzer.com
  baseurl_source: declared
  description: Document scanning and OCR operations
  name: ID Analyzer Scanner API
  slug: idanalyzer-scanner-api
- baseURL: https://api2.idanalyzer.com
  baseurl_source: declared
  description: Transaction record management and export
  name: ID Analyzer Transaction API
  slug: idanalyzer-transaction-api
- baseURL: https://api2.idanalyzer.com
  baseurl_source: declared
  description: Webhook delivery log management
  name: ID Analyzer Webhook API
  slug: idanalyzer-webhook-api
artifact_total: 37
collections:
- collection_type: open
  name: ID Analyzer Scanner Account API
  slug: open-idanalyzer-account-api
- collection_type: open
  name: ID Analyzer Scanner Account AML API
  slug: open-idanalyzer-aml-api
- collection_type: open
  name: ID Analyzer Scanner Account Biometric API
  slug: open-idanalyzer-biometric-api
- collection_type: open
  name: ID Analyzer Scanner Account Contract API
  slug: open-idanalyzer-contract-api
- collection_type: open
  name: ID Analyzer Scanner Account Docupass API
  slug: open-idanalyzer-docupass-api
- collection_type: open
  name: ID Analyzer Scanner Account Profile API
  slug: open-idanalyzer-profile-api
- collection_type: open
  name: ID Analyzer Account Scanner API
  slug: open-idanalyzer-scanner-api
- collection_type: open
  name: ID Analyzer Scanner Account Transaction API
  slug: open-idanalyzer-transaction-api
- collection_type: open
  name: ID Analyzer Scanner Account Webhook API
  slug: open-idanalyzer-webhook-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/id-analyzer/overview
- group: other
  href: https://artifacts.apis.io/idanalyzer/capabilities/idanalyzer-capability-edges.yml
  title: ID Analyzer Business Capability Map
  type: CapabilityMap
  url: capabilities/idanalyzer-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/idanalyzer/agentic-access/idanalyzer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/idanalyzer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/idanalyzer/security/idanalyzer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/idanalyzer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/idanalyzer/security/idanalyzer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idanalyzer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/idanalyzer/authentication/idanalyzer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/idanalyzer-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.idanalyzer.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://developer.idanalyzer.com/docs/about-id-analyzer
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/idanalyzer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/services/products/evith-technology-id-analyzer
- group: company
  title: ''
  type: Blog
  url: https://www.idanalyzer.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.idanalyzer.com/en/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.idanalyzer.com
- group: other
  title: ''
  type: X
  url: https://x.com/idanalyzer
- group: commercial
  href: https://artifacts.apis.io/idanalyzer/plans/idanalyzer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/idanalyzer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/idanalyzer/rate-limits/idanalyzer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/idanalyzer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/idanalyzer/finops/idanalyzer-finops.yml
  title: ''
  type: FinOps
  url: finops/idanalyzer-finops.yml
- group: other
  href: https://artifacts.apis.io/idanalyzer/compliance/idanalyzer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/idanalyzer-compliance.yml
created: '2026-06-13'
description: ID Analyzer is a cloud-based identity verification platform providing REST APIs for extracting and validating data from passports, driver licenses, and ID cards across 190+ countries. Core capabilities include document OCR with anti-forgery detection, biometric face matching and liveness verification, AML/PEP sanctions screening, and a hosted DocuPass KYC onboarding flow. The platform is ISO 27001 certified and compliant with GDPR, HIPAA, and NIST IAL2 standards.
examples:
- key_count: 4
  name: ID Analyzer Aml Example
  slug: idanalyzer-aml-example
- key_count: 4
  name: ID Analyzer Docupass Example
  slug: idanalyzer-docupass-example
- key_count: 4
  name: ID Analyzer Scan Example
  slug: idanalyzer-scan-example
finops:
- has_sources: false
  method: generated
  name: ID Analyzer Finops
  primary_unit: ''
  service_category: ''
  slug: idanalyzer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/idanalyzer.png https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: ID Analyzer AML Search Request
  property_count: 6
  slug: idanalyzer-aml-request
- name: ID Analyzer DocuPass Create Request
  property_count: 19
  slug: idanalyzer-docupass-request
- name: ID Analyzer Scan Request
  property_count: 21
  slug: idanalyzer-scan-request
jsonld:
- class_count: 0
  name: Idanalyzer Context
  property_count: 83
  slug: idanalyzer-context
layout: provider
modified: '2026-06-13'
name: ID Analyzer
nav: Providers
network: true
overview: 'ID Analyzer is listed with 13 APIs on the [APIs.io](https://apis.io/) network, including Account API, AML API, Biometric API, and 10 more. Tagged areas include Identity Verification, KYC, AML, Document OCR, and Biometrics.


  The ID Analyzer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ID Analyzer''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: ID Analyzer Plans Pricing
  plan_count: 5
  slug: idanalyzer-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: ID Analyzer Rate Limits
  slug: idanalyzer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ID Analyzer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: idanalyzer-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 17.9
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.7
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 71.7
    developer_ergonomics: 24.4
    discoverability: 71.4
    operational_transparency: 26.2
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/idanalyzer/idanalyzer-2026-06-20T183201.png
security:
- kind: authentication
  name: ID Analyzer Authentication
  slug: idanalyzer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ID Analyzer Domain Security
  slug: idanalyzer-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: ID Analyzer Trust Center
  slug: idanalyzer-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
slug: idanalyzer
tags:
- Identity Verification
- KYC
- AML
- Document OCR
- Biometrics
- Face Matching
- Fraud Prevention
- Passport
- Driver License
- Liveness Detection
website: https://www.idanalyzer.com/en
---

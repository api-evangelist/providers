---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: API for Foxit eSign documented at the Foxit Developer portal.
  name: Foxit eSign API
  slug: foxit-esign-api
- baseURL: https://na1.fusion.foxit.com
  baseurl_source: declared
  description: The Document Generation API from Foxit eSign — 1 operation(s) for document generation.
  name: Foxit eSign Document Generation API
  slug: foxit-document-generation-api
- baseURL: https://na1.fusion.foxit.com
  baseurl_source: declared
  description: The Documents API from Foxit eSign — 1 operation(s) for documents.
  name: Foxit eSign Documents API
  slug: foxit-documents-api
- baseURL: https://na1.fusion.foxit.com
  baseurl_source: declared
  description: The Foxit ESign API API from Foxit eSign — 1 operation(s) for foxit esign api.
  name: Foxit eSign Foxit ESign API
  slug: foxit-foxit-esign-api-api
- baseURL: https://na1.fusion.foxit.com
  baseurl_source: declared
  description: The Pdf Services API from Foxit eSign — 3 operation(s) for pdf services.
  name: Foxit eSign Pdf Services API
  slug: foxit-pdf-services-api
artifact_total: 17
common:
- group: auth
  href: https://artifacts.apis.io/foxit/well-known/foxit-foxit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/foxit-foxit-security.txt
- group: commercial
  href: https://artifacts.apis.io/foxit/plans/foxit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foxit-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/foxit/rules/foxit-rules.yml
  title: ''
  type: Spectral
  url: rules/foxit-rules.yml
- group: design
  href: https://artifacts.apis.io/foxit/json-ld/foxit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/foxit-context.jsonld
- group: design
  href: https://artifacts.apis.io/foxit/vocabulary/foxit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foxit-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/foxit/data-model/foxit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/foxit-data-model.yml
- group: design
  href: https://artifacts.apis.io/foxit/conformance/foxit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foxit-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foxit/llms/foxit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foxit-llms.txt
- group: auth
  href: https://artifacts.apis.io/foxit/well-known/foxit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/foxit-security.txt
- group: agent
  href: https://artifacts.apis.io/foxit/well-known/foxit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foxit-well-known.yml
- group: other
  href: https://artifacts.apis.io/foxit/hosts/foxit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foxit-hosts.yml
- group: other
  href: https://artifacts.apis.io/foxit/vendors/foxit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foxit-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.foxit.com/trust-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foxit.com/product/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://www.foxit.com/support/refund-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.foxit.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.foxit.com/company/register-partner-deal/
- group: auth
  title: ''
  type: Security
  url: https://www.foxit.com/support/security/
- group: build
  title: ''
  type: SDKs
  url: https://www.foxit.com/sdk/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foxit.com/company/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.foxit.com/ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.foxit.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.foxit.com/
- group: auth
  href: https://artifacts.apis.io/foxit/security/foxit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foxit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/foxit/security/foxit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foxit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foxit.com/
- group: commercial
  href: https://artifacts.apis.io/foxit/terms/foxit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/foxit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/foxit/privacy/foxit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/foxit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/foxit/compliance/foxit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/foxit-compliance.yml
- group: other
  href: https://artifacts.apis.io/foxit/eligibility/foxit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/foxit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/foxit/ai-preferences/foxit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/foxit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/foxit/data-license/foxit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/foxit-data-license.yml
coverage:
  checked: '2026-10-16'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developers.foxit.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-16'
description: Foxit Software provides Foxit eSign, a solution that enables organizations to send, sign, and manage agreements through secure electronic signature workflows. The service is offered to businesses that need to handle legally binding signatures, integrate signing into document processes, and manage signed documents at scale. It is part of Foxit’s broader portfolio of PDF and document productivity tools.
finops:
- has_sources: true
  method: derived
  name: Foxit eSign Finops
  primary_unit: user
  service_category: ''
  slug: foxit-finops
  template: false
image: https://www.foxit.com/assets/images/og-images/thumb.webp
json_schemas:
- name: GetDocumentGenerationApiApiidResponse
  property_count: 2
  slug: foxit-get-document-generation-api-apiid-response
- name: GetPdfServicesApiDocumentsUploadResponse
  property_count: 4
  slug: foxit-get-pdf-services-api-documents-upload-response
- name: GetPdfServicesApiTasksTaskIdResponse
  property_count: 4
  slug: foxit-get-pdf-services-api-tasks-task-id-response
- name: PostDocumentGenerationApiApiidRequest
  property_count: 1
  slug: foxit-post-document-generation-api-apiid-request
- name: PostPdfServicesApiDocumentsUploadResponse
  property_count: 1
  slug: foxit-post-pdf-services-api-documents-upload-response
jsonld:
- class_count: 5
  name: Foxit Context
  property_count: 8
  slug: foxit-context
layout: provider
modified: '2026-10-16'
name: Foxit eSign
nav: Providers
network: true
overview: 'Foxit eSign is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Document Generation API, Documents API, Foxit ESign API, and 2 more. Tagged areas include E-Signature, Document Management, PDF, Cloud APIs, and Enterprise Software.


  The Foxit eSign catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Foxit eSign''s developer surface includes support, signup flow, pricing, engineering blog, documentation, and 27 more developer resources.'
plans:
- name: Foxit eSign Plans Pricing
  plan_count: 2
  slug: foxit-plans-pricing
- name: Foxit eSign Price Estimates
  plan_count: 0
  slug: foxit-price-estimates
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Foxit eSign API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: foxit-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.83
  coverage:
    artifact_dirs: 27
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 27.0
    developer_ergonomics: 23.3
    discoverability: 80.4
    operational_transparency: 28.6
  previous_composite: 46.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/foxit/foxit-2026-11-03T132320.png
security:
- kind: domain-security
  name: Foxit eSign Domain Security
  slug: foxit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Foxit eSign Vulnerability Disclosure
  slug: foxit-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: foxit
tags:
- E-Signature
- Document Management
- PDF
- Cloud APIs
- Enterprise Software
- Workflow Automation
website: https://foxit.com/
---

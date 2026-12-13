---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Azure AI Document Intelligence Agentic Access
  operation_count: 46
  slug: azure-document-intelligence-agentic-access
  summary_line: 46 operations · 25 acting
api_count: 2
apis:
- baseURL: https://<your-resource>.cognitiveservices.azure.com
  baseurl_source: declared
  description: The Custom API from Azure AI Document Intelligence — 8 operation(s) for custom.
  name: Azure AI Document Intelligence Custom API
  slug: azure-document-intelligence-custom-api
- baseURL: https://<your-resource>.cognitiveservices.azure.com
  baseurl_source: declared
  description: The Layout API from Azure AI Document Intelligence — 2 operation(s) for layout.
  name: Azure AI Document Intelligence Layout API
  slug: azure-document-intelligence-layout-api
- baseURL: https://<your-resource>.cognitiveservices.azure.com
  baseurl_source: declared
  description: The Prebuilt API from Azure AI Document Intelligence — 8 operation(s) for prebuilt.
  name: Azure AI Document Intelligence Prebuilt API
  slug: azure-document-intelligence-prebuilt-api
- baseURL: https://<your-resource>.cognitiveservices.azure.com
  baseurl_source: declared
  description: The Document Classifiers API from Azure AI Document Intelligence, for document classifiers.
  name: Azure AI Document Intelligence Document Classifiers API
  slug: azure-document-intelligence-document-classifiers-api
- baseURL: https://<your-resource>.cognitiveservices.azure.com
  baseurl_source: declared
  description: The Document Classifiers:build API from Azure AI Document Intelligence, for document classifiers:build.
  name: Azure AI Document Intelligence Document Classifiers:build API
  slug: azure-document-intelligence-document-classifiers-build-api
- baseURL: https://<your-resource>.cognitiveservices.azure.com
  baseurl_source: declared
  description: The Document Models API from Azure AI Document Intelligence, for document models.
  name: Azure AI Document Intelligence Document Models API
  slug: azure-document-intelligence-document-models-api
- baseURL: https://<your-resource>.cognitiveservices.azure.com
  baseurl_source: declared
  description: The Document Models:authorize Copy API from Azure AI Document Intelligence, for document models:authorize copy.
  name: Azure AI Document Intelligence Document Models:authorize Copy API
  slug: azure-document-intelligence-document-models-authorize-copy-api
- baseURL: https://<your-resource>.cognitiveservices.azure.com
  baseurl_source: declared
  description: The Document Models:build API from Azure AI Document Intelligence, for document models:build.
  name: Azure AI Document Intelligence Document Models:build API
  slug: azure-document-intelligence-document-models-build-api
- baseURL: https://<your-resource>.cognitiveservices.azure.com
  baseurl_source: declared
  description: The Document Models:compose API from Azure AI Document Intelligence, for document models:compose.
  name: Azure AI Document Intelligence Document Models:compose API
  slug: azure-document-intelligence-document-models-compose-api
- baseURL: https://<your-resource>.cognitiveservices.azure.com
  baseurl_source: declared
  description: The DocumentClassifiers:authorizeCopy API from Azure AI Document Intelligence, for documentclassifiers:authorizecopy.
  name: Azure AI Document Intelligence Document Classifiers:authorize Copy API
  slug: azure-document-intelligence-documentclassifiers-authorizecopy-api
- baseURL: https://<your-resource>.cognitiveservices.azure.com
  baseurl_source: declared
  description: The Info API from Azure AI Document Intelligence, for info.
  name: Azure AI Document Intelligence Info API
  slug: azure-document-intelligence-info-api
- baseURL: https://<your-resource>.cognitiveservices.azure.com
  baseurl_source: declared
  description: The Operations API from Azure AI Document Intelligence, for operations.
  name: Azure AI Document Intelligence Operations API
  slug: azure-document-intelligence-operations-api
artifact_total: 56
collections:
- collection_type: open
  name: Document Intelligence (formerly Form Recognizer) DocumentClassifiers API
  slug: open-azure-document-intelligence-documentclassifiers-api
- collection_type: open
  name: Document Intelligence (formerly Form Recognizer) DocumentClassifiers DocumentClassifiers:authorizeCopy API
  slug: open-azure-document-intelligence-documentclassifiers-authorizecopy-api
- collection_type: open
  name: Document Intelligence (formerly Form Recognizer) DocumentClassifiers DocumentClassifiers:build API
  slug: open-azure-document-intelligence-documentclassifiers-build-api
- collection_type: open
  name: Document Intelligence (formerly Form Recognizer) DocumentClassifiers DocumentModels API
  slug: open-azure-document-intelligence-documentmodels-api
- collection_type: open
  name: Document Intelligence (formerly Form Recognizer) DocumentClassifiers DocumentModels:authorizeCopy API
  slug: open-azure-document-intelligence-documentmodels-authorizecopy-api
- collection_type: open
  name: Document Intelligence (formerly Form Recognizer) DocumentClassifiers DocumentModels:build API
  slug: open-azure-document-intelligence-documentmodels-build-api
- collection_type: open
  name: Document Intelligence (formerly Form Recognizer) DocumentClassifiers DocumentModels:compose API
  slug: open-azure-document-intelligence-documentmodels-compose-api
- collection_type: open
  name: Document Intelligence (formerly Form Recognizer) DocumentClassifiers Info API
  slug: open-azure-document-intelligence-info-api
- collection_type: open
  name: Document Intelligence (formerly Form Recognizer) DocumentClassifiers Operations API
  slug: open-azure-document-intelligence-operations-api
- collection_type: open
  name: Document Intelligence (formerly Form Recognizer)
  slug: open-azure-document-intelligence
common:
- group: agent
  href: https://artifacts.apis.io/azure-document-intelligence/well-known/azure-document-intelligence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azure-document-intelligence-well-known.yml
- group: design
  href: https://artifacts.apis.io/azure-document-intelligence/rules/azure-document-intelligence-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-document-intelligence-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-document-intelligence/json-ld/azure-document-intelligence-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-document-intelligence-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-document-intelligence/vocabulary/azure-document-intelligence-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-document-intelligence-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/azure-document-intelligence/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/azure-document-intelligence/data-model/azure-document-intelligence-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-document-intelligence-data-model.yml
- group: operate
  href: https://artifacts.apis.io/azure-document-intelligence/changelog/azure-document-intelligence-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/azure-document-intelligence-changelog.yml
- group: design
  href: https://artifacts.apis.io/azure-document-intelligence/conventions/azure-document-intelligence-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-document-intelligence-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/whats-new
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/azure-document-intelligence/lifecycle/azure-document-intelligence-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-document-intelligence-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azure-document-intelligence/errors/azure-document-intelligence-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-document-intelligence-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azure-document-intelligence/conformance/azure-document-intelligence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-document-intelligence-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azure-document-intelligence/llms/azure-document-intelligence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azure-document-intelligence-llms.txt
- group: auth
  href: https://artifacts.apis.io/azure-document-intelligence/well-known/azure-document-intelligence-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azure-document-intelligence-www-security.txt
- group: other
  href: https://artifacts.apis.io/azure-document-intelligence/hosts/azure-document-intelligence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azure-document-intelligence-hosts.yml
- group: other
  href: https://artifacts.apis.io/azure-document-intelligence/vendors/azure-document-intelligence-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azure-document-intelligence-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-document-intelligence/packages/azure-document-intelligence-packages.yml
  title: ''
  type: Packages
  url: packages/azure-document-intelligence-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.microsoft.com/privacy?icid=DSM_Footer_Company_Privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: other
  href: https://artifacts.apis.io/azure-document-intelligence/capabilities/azure-document-intelligence-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/azure-document-intelligence-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/azure-document-intelligence/agentic-access/azure-document-intelligence-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-document-intelligence-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/azure-document-intelligence/security/azure-document-intelligence-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-document-intelligence-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/azure-document-intelligence/security/azure-document-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-document-intelligence-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/azure-document-intelligence/authentication/azure-document-intelligence-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-document-intelligence-authentication.yml
- group: auth
  href: https://artifacts.apis.io/azure-document-intelligence/scopes/azure-document-intelligence-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-document-intelligence-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/ai-services/ai-document-intelligence
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/document-intelligence/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Azure/azure-rest-api-specs/tree/main/specification/ai/data-plane/DocumentIntelligence
- group: start
  title: ''
  type: AzurePortal
  url: https://portal.azure.com/
- group: commercial
  href: https://artifacts.apis.io/azure-document-intelligence/plans/azure-document-intelligence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-document-intelligence-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/azure-document-intelligence/rate-limits/azure-document-intelligence-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-document-intelligence-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/azure-document-intelligence/finops/azure-document-intelligence-finops.yml
  title: ''
  type: FinOps
  url: finops/azure-document-intelligence-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: operate
  href: https://artifacts.apis.io/azure-document-intelligence/deprecation/azure-document-intelligence-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/azure-document-intelligence-deprecation-policy.yml
created: '2026-05-08'
description: Azure AI Document Intelligence (formerly Form Recognizer) is Microsoft's cloud document understanding service. It exposes prebuilt models for invoices, receipts, IDs, business cards, tax forms and contracts, plus a layout/OCR Read model and a Custom-model framework for fine-tuned extraction. The 2024- 11-30 GA REST API is the current stable surface; preview APIs add Custom Generative Extraction.
finops:
- has_sources: true
  method: generated
  name: Azure AI Document Intelligence Finops
  primary_unit: 1K pages
  service_category: AI / IDP
  slug: azure-document-intelligence-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/azure-document-intelligence.png
json_schemas:
- name: AnalyzeBatchDocumentsRequest
  property_count: 5
  slug: azure-document-intelligence-analyze-batch-documents-request
- name: AnalyzeBatchOperation
  property_count: 7
  slug: azure-document-intelligence-analyze-batch-operation
- name: AnalyzeOperationResult
  property_count: 4
  slug: azure-document-intelligence-analyze-operation-result
- name: AnalyzeOperation
  property_count: 5
  slug: azure-document-intelligence-analyze-operation
- name: AuthorizeClassifierCopyRequest
  property_count: 3
  slug: azure-document-intelligence-authorize-classifier-copy-request
- name: AuthorizeCopyRequest
  property_count: 3
  slug: azure-document-intelligence-authorize-copy-request
- name: BuildDocumentClassifierRequest
  property_count: 5
  slug: azure-document-intelligence-build-document-classifier-request
- name: BuildDocumentModelRequest
  property_count: 8
  slug: azure-document-intelligence-build-document-model-request
- name: ClassifierCopyAuthorization
  property_count: 6
  slug: azure-document-intelligence-classifier-copy-authorization
- name: ComposeDocumentModelRequest
  property_count: 6
  slug: azure-document-intelligence-compose-document-model-request
- name: CopyAuthorizationResult
  property_count: 3
  slug: azure-document-intelligence-copy-authorization-result
- name: CopyOperationResult
  property_count: 4
  slug: azure-document-intelligence-copy-operation-result
- name: CopyRequest
  property_count: 3
  slug: azure-document-intelligence-copy-request
- name: DocumentClassifierDetails
  property_count: 9
  slug: azure-document-intelligence-document-classifier-details
- name: DocumentIntelligenceResourceDetails
  property_count: 1
  slug: azure-document-intelligence-document-intelligence-resource-details
- name: DocumentModelBuildOperationDetails
  property_count: 11
  slug: azure-document-intelligence-document-model-build-operation-details
- name: DocumentModelDetails
  property_count: 15
  slug: azure-document-intelligence-document-model-details
- name: ModelCopyAuthorization
  property_count: 6
  slug: azure-document-intelligence-model-copy-authorization
- name: Model
  property_count: 4
  slug: azure-document-intelligence-model
- name: PagedAnalyzeBatchOperation
  property_count: 2
  slug: azure-document-intelligence-paged-analyze-batch-operation
- name: PagedDocumentClassifierDetails
  property_count: 2
  slug: azure-document-intelligence-paged-document-classifier-details
- name: PagedDocumentIntelligenceOperationDetails
  property_count: 2
  slug: azure-document-intelligence-paged-document-intelligence-operation-details
- name: TrainRequest
  property_count: 4
  slug: azure-document-intelligence-train-request
jsonld:
- class_count: 71
  name: Azure Document Intelligence Context
  property_count: 149
  slug: azure-document-intelligence-context
layout: provider
modified: '2026-05-19'
name: Azure AI Document Intelligence
nav: Providers
network: true
overview: 'Azure AI Document Intelligence publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Custom API, Layout API, Prebuilt API, and 9 more. Tagged areas include Artificial Intelligence, Document AI, Microsoft Azure, Intelligent Document Processing, and OCR.


  The Azure AI Document Intelligence catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure AI Document Intelligence''s developer surface includes changelog, support, engineering blog, getting-started guide, authentication, documentation, pricing, and 34 more developer resources.'
plans:
- name: Azure AI Document Intelligence Plans Pricing
  plan_count: 5
  slug: azure-document-intelligence-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: Azure AI Document Intelligence Rate Limits
  slug: azure-document-intelligence-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Azure AI Document Intelligence API Rules
  rule_count: 50
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 4
  slug: azure-document-intelligence-rules
scopes:
- name: Azure AI Document Intelligence Scopes
  scope_count: 1
  slug: azure-document-intelligence-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 15.1
      score: 33.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.71
  coverage:
    artifact_dirs: 34
    catalog_earned: 71.8
    catalog_earned_first_party: 0.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 58.8
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 61.9
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/azure-document-intelligence/azure-document-intelligence-2026-06-20T172854.png
security:
- kind: authentication
  name: Azure AI Document Intelligence Authentication
  slug: azure-document-intelligence-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Azure AI Document Intelligence Domain Security
  slug: azure-document-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure AI Document Intelligence Vulnerability Disclosure
  slug: azure-document-intelligence-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: analyze-document
  slug: azure-document-intelligence-analyze-document
slug: azure-document-intelligence
tags:
- Artificial Intelligence
- Document AI
- Microsoft Azure
- Intelligent Document Processing
- OCR
- Microsoft
- REST
website: https://azure.microsoft.com/en-us/products/ai-services/ai-document-intelligence
---

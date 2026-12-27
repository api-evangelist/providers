---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: IBM Language Translator Agentic Access
  operation_count: 13
  slug: ibm-translate-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.us-south.language-translator.watson.cloud.ibm.com
  baseurl_source: declared
  description: Operations for translating documents
  name: IBM Language Translator Documents API
  slug: ibm-translate-documents-api
- baseURL: https://api.us-south.language-translator.watson.cloud.ibm.com
  baseurl_source: declared
  description: Operations for listing supported and identifiable languages
  name: IBM Language Translator Languages API
  slug: ibm-translate-languages-api
- baseURL: https://api.us-south.language-translator.watson.cloud.ibm.com
  baseurl_source: declared
  description: Operations for managing translation models
  name: IBM Language Translator Models API
  slug: ibm-translate-models-api
- baseURL: https://api.us-south.language-translator.watson.cloud.ibm.com
  baseurl_source: declared
  description: Operations for translating text
  name: IBM Language Translator Translation API
  slug: ibm-translate-translation-api
artifact_total: 37
collections:
- collection_type: open
  name: IBM Watson Language Translator V3 Documents API
  slug: open-ibm-translate-documents-api
- collection_type: open
  name: IBM Watson Language Translator V3 Documents Languages API
  slug: open-ibm-translate-languages-api
- collection_type: open
  name: IBM Watson Language Translator V3 Documents Models API
  slug: open-ibm-translate-models-api
- collection_type: open
  name: IBM Watson Language Translator V3 Documents Translation API
  slug: open-ibm-translate-translation-api
common:
- group: design
  href: https://artifacts.apis.io/ibm-translate/rules/ibm-translate-rules.yml
  title: ''
  type: Spectral
  url: rules/ibm-translate-rules.yml
- group: design
  href: https://artifacts.apis.io/ibm-translate/rules/ibm-translate-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ibm-translate-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ibm-translate/json-ld/ibm-translate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ibm-translate-context.jsonld
- group: design
  href: https://artifacts.apis.io/ibm-translate/vocabulary/ibm-translate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ibm-translate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ibm-translate/data-model/ibm-translate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ibm-translate-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ibm-translate/security/ibm-translate-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ibm-translate-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ibm-translate/lifecycle/ibm-translate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ibm-translate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ibm-translate/errors/ibm-translate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ibm-translate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ibm-translate/conformance/ibm-translate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ibm-translate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ibm-translate/llms/ibm-translate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ibm-translate-llms.txt
- group: other
  href: https://artifacts.apis.io/ibm-translate/a2a/ibm-translate-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ibm-translate-a2a.yml
- group: auth
  href: https://artifacts.apis.io/ibm-translate/well-known/ibm-translate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ibm-translate-security.txt
- group: agent
  href: https://artifacts.apis.io/ibm-translate/well-known/ibm-translate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ibm-translate-well-known.yml
- group: other
  href: https://artifacts.apis.io/ibm-translate/hosts/ibm-translate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ibm-translate-hosts.yml
- group: other
  href: https://artifacts.apis.io/ibm-translate/vendors/ibm-translate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ibm-translate-vendors.yml
- group: build
  href: https://artifacts.apis.io/ibm-translate/packages/ibm-translate-packages.yml
  title: ''
  type: SDKs
  url: packages/ibm-translate-packages.yml
- group: build
  href: https://artifacts.apis.io/ibm-translate/packages/ibm-translate-packages.yml
  title: ''
  type: Packages
  url: packages/ibm-translate-packages.yml
- group: operate
  href: https://www.ibm.com/support/
  title: ''
  type: Support
  url: https://www.ibm.com/support/?utm_source=developer-site&utm_medium=menu
- group: start
  title: ''
  type: SignUp
  url: https://www.ibm.com/account/reg/signup?formid=urx-54418
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ibm.com/us-en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ibm.com/products/watsonx-orchestrate/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ibm.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ibm.com/search?q=getting%20started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.watson-orchestrate.ibm.com/llms.txt
- group: other
  href: https://artifacts.apis.io/ibm-translate/capabilities/ibm-translate-capability-edges.yml
  title: IBM Language Translator Business Capability Map
  type: CapabilityMap
  url: capabilities/ibm-translate-capability-edges.yml
- group: other
  title: Ibm
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/watson-developer-cloud/python-sdk/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/watson-developer-cloud/python-sdk/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/watson-developer-cloud/python-sdk/blob/master/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/watson-developer-cloud/python-sdk/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/watson-developer-cloud/python-sdk/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/ibm-translate/agentic-access/ibm-translate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ibm-translate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ibm-translate/security/ibm-translate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ibm-translate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ibm-translate/security/ibm-translate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ibm-translate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ibm-translate/authentication/ibm-translate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ibm-translate-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ibm.com/cloud/watson-language-translator
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.ibm.com/apidocs/language-translator
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/watson-developer-cloud
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ibm
- group: company
  title: ''
  type: Blog
  url: https://www.ibm.com/blog/category/watson/
- group: operate
  title: ''
  type: StatusPage
  url: https://cloud.ibm.com/status?component=language-translator&selected=status
- group: other
  title: ''
  type: X
  url: https://x.com/IBMcloud
- group: commercial
  href: https://artifacts.apis.io/ibm-translate/plans/ibm-translate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ibm-translate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ibm-translate/rate-limits/ibm-translate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ibm-translate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ibm-translate/finops/ibm-translate-finops.yml
  title: ''
  type: FinOps
  url: finops/ibm-translate-finops.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.watson-orchestrate.ibm.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.watson-orchestrate.ibm.com/.well-known/skills/index.json
coverage:
  checked: '2026-11-25'
  detail: IBM withdrew Watson Language Translator; its regional API host api.us-south.language-translator.watson.cloud.ibm.com no longer resolves in DNS and the product page now redirects to watsonx Orchestrate.
  evidence:
  - status: 0
    url: https://api.us-south.language-translator.watson.cloud.ibm.com/
  - status: 200
    url: https://www.ibm.com/cloud/watson-language-translator
  reason: defunct
  state: none
created: '2026-06-13'
description: IBM Watson Language Translator was a REST API service for translating text between 35+ languages, detecting input language automatically, and creating custom domain-specific translation models using TMX, XLIFF, or CSV training data. The service supported neural machine translation (NMT) and was available through IBM Cloud. IBM deprecated the service in June 2023 and fully withdrew it in December 2024.
examples:
- key_count: 4
  name: Identify Language
  slug: identify-language
- key_count: 4
  name: List Models
  slug: list-models
- key_count: 4
  name: Translate Text
  slug: translate-text
finops:
- has_sources: true
  method: derived
  name: IBM Language Translator Finops
  primary_unit: subscription
  service_category: ''
  slug: ibm-translate-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ibm-translate.png
json_schemas:
- name: DocumentStatus
  property_count: 12
  slug: document-status
- name: DeleteModelResult
  property_count: 1
  slug: ibm-translate-delete-model-result
- name: DocumentList
  property_count: 1
  slug: ibm-translate-document-list
- name: DocumentStatus
  property_count: 12
  slug: ibm-translate-document-status
- name: IdentifiableLanguages
  property_count: 1
  slug: ibm-translate-identifiable-languages
- name: IdentifiedLanguages
  property_count: 1
  slug: ibm-translate-identified-languages
- name: Languages
  property_count: 1
  slug: ibm-translate-languages
- name: TranslateRequest
  property_count: 4
  slug: ibm-translate-translate-request
- name: TranslationModel
  property_count: 10
  slug: ibm-translate-translation-model
- name: TranslationModels
  property_count: 1
  slug: ibm-translate-translation-models
- name: TranslationResult
  property_count: 5
  slug: ibm-translate-translation-result
- name: TranslationModel
  property_count: 10
  slug: translation-model
- name: TranslateRequest
  property_count: 4
  slug: translation-request
- name: TranslationResult
  property_count: 5
  slug: translation-result
jsonld:
- class_count: 8
  name: context Context
  property_count: 35
  slug: context
- class_count: 15
  name: Ibm Translate Context
  property_count: 37
  slug: ibm-translate-context
layout: provider
modified: '2026-08-21'
name: IBM Language Translator
nav: Providers
network: true
overview: 'IBM Language Translator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Documents API, Languages API, Models API, and 1 more. Tagged areas include Translation, Natural Language Processing, Machine Translation, IBM Watson, and Artificial Intelligence.


  The IBM Language Translator catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  IBM Language Translator''s developer surface includes support, signup flow, pricing, getting-started guide, API reference, authentication, documentation, and 40 more developer resources.'
plans:
- name: IBM Language Translator Plans Pricing
  plan_count: 4
  slug: ibm-translate-plans-pricing
- name: IBM Language Translator Price Estimates
  plan_count: 0
  slug: ibm-translate-price-estimates
random_paper: 11
rate_limits:
- limit_count: 3
  name: IBM Language Translator Rate Limits
  slug: ibm-translate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: IBM Language Translator — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ibm-translate-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: IBM Language Translator API Rules
  rule_count: 69
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 2
  slug: ibm-translate-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 15.1
      score: 25.3
      weight: 0.15
    - against: base
      contribution: 0.43
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.97
  coverage:
    artifact_dirs: 38
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 69.1
    discoverability: 83.9
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 65.0
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ibm-translate/ibm-translate-2026-06-20T183233.png
security:
- kind: authentication
  name: IBM Language Translator Authentication
  slug: ibm-translate-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: IBM Language Translator Domain Security
  slug: ibm-translate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IBM Language Translator Vulnerability Disclosure
  slug: ibm-translate-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: ibm-translate
tags:
- Translation
- Natural Language Processing
- Machine Translation
- IBM Watson
- Artificial Intelligence
- Text Analysis
- Deprecated
website: https://www.ibm.com/cloud/watson-language-translator
---

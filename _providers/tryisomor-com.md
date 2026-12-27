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
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Edmunds Studio Limited Agentic Access
  operation_count: 6
  slug: tryisomor-com-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://tryisomor.com/api/isomor/v1
  baseurl_source: declared
  description: The Capabilities API from Edmunds Studio Limited — 1 operation(s) for capabilities.
  name: Edmunds Studio Limited Capabilities API
  slug: tryisomor-com-capabilities-api
- baseURL: https://tryisomor.com/api/isomor/v1
  baseurl_source: declared
  description: The Files API from Edmunds Studio Limited — 1 operation(s) for files.
  name: Edmunds Studio Limited Files API
  slug: tryisomor-com-files-api
- baseURL: https://tryisomor.com/api/isomor/v1
  baseurl_source: declared
  description: The Quota API from Edmunds Studio Limited — 1 operation(s) for quota.
  name: Edmunds Studio Limited Quota API
  slug: tryisomor-com-quota-api
- baseURL: https://tryisomor.com/api/isomor/v1
  baseurl_source: declared
  description: The Translations API from Edmunds Studio Limited — 3 operation(s) for translations.
  name: Edmunds Studio Limited Translations API
  slug: tryisomor-com-translations-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/tryisomor-com/capabilities/tryisomor-com-capability-edges.yml
  title: Edmunds Studio Limited Business Capability Map
  type: CapabilityMap
  url: capabilities/tryisomor-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tryisomor-com/agentic-access/tryisomor-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tryisomor-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tryisomor-com/plans/tryisomor-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tryisomor-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tryisomor-com/rules/tryisomor-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tryisomor-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tryisomor-com/json-ld/tryisomor-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tryisomor-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tryisomor-com/vocabulary/tryisomor-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tryisomor-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tryisomor-com/data-model/tryisomor-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tryisomor-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tryisomor-com/conventions/tryisomor-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tryisomor-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tryisomor-com/conventions/tryisomor-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tryisomor-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tryisomor-com/errors/tryisomor-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tryisomor-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tryisomor-com/conformance/tryisomor-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tryisomor-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tryisomor-com/llms/tryisomor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryisomor-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tryisomor-com/hosts/tryisomor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tryisomor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryisomor-com/vendors/tryisomor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tryisomor-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryisomor.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryisomor.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tryisomor.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://tryisomor.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://tryisomor.com/docs/api
- group: auth
  href: https://artifacts.apis.io/tryisomor-com/authentication/tryisomor-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tryisomor-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tryisomor-com/security/tryisomor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryisomor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryisomor.com/
created: '2026-11-27'
description: Edmunds Studio Limited operates iSomor, a service that translates PDF documents while preserving the original layout, including charts, tables, formulas, fonts, and styling. It supports text‑based PDFs, scanned PDFs and photos, offering translated or bilingual PDFs for research papers, forms, technical manuals, contracts and other documents. Users can access the service via the web interface or API and receive a limited number of free credits, with additional credit packs available for purchase.
image: https://tryisomor.com/assets/brand/isomor-share-v2.png
json_schemas:
- name: Capabilities
  property_count: 6
  slug: tryisomor-com-capabilities
- name: Quota
  property_count: 6
  slug: tryisomor-com-quota
- name: Results
  property_count: 2
  slug: tryisomor-com-results
- name: TranslationRequest
  property_count: 5
  slug: tryisomor-com-translation-request
- name: Translation
  property_count: 4
  slug: tryisomor-com-translation
- name: UploadedFile
  property_count: 4
  slug: tryisomor-com-uploaded-file
jsonld:
- class_count: 7
  name: Tryisomor Com Context
  property_count: 25
  slug: tryisomor-com-context
layout: provider
modified: '2026-11-27'
name: Edmunds Studio Limited
nav: Providers
network: true
overview: 'Edmunds Studio Limited publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Capabilities API, Files API, Quota API, and 1 more. Tagged areas include PDF Translation, Layout preservation, Document Translation, Bilingual PDFs, and Research Tools.


  The Edmunds Studio Limited catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Edmunds Studio Limited''s developer surface includes pricing, engineering blog, API reference, authentication, and 18 more developer resources.'
plans:
- name: Edmunds Studio Limited Plans Pricing
  plan_count: 3
  slug: tryisomor-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Edmunds Studio Limited API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: tryisomor-com-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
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
    score: 0.0
security:
- kind: authentication
  name: Edmunds Studio Limited Authentication
  slug: tryisomor-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Edmunds Studio Limited Domain Security
  slug: tryisomor-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tryisomor-com
tags:
- PDF Translation
- Layout preservation
- Document Translation
- Bilingual PDFs
- Research Tools
- Technical manuals
website: https://tryisomor.com/
---

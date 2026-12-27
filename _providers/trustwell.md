---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Trustwell Agentic Access
  operation_count: 15
  slug: trustwell-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 1
apis:
- description: The Trustwell Genesis Foods GraphQL API provides programmatic access to food formulation, nutrition analysis, and label generation capabilities. The GraphQL endpoint at api.trustwell.com/genesis suppo
  name: Trustwell Genesis Foods GraphQL API
  slug: trustwell-genesis-foods-graphql-api
- description: The Trustwell Genesis Supplements API provides formulation and regulatory compliance capabilities for dietary supplement manufacturers. Built on the same Genesis Foods GraphQL endpoint, it supports Su
  name: Trustwell Genesis Supplements API
  slug: trustwell-genesis-supplements-api
- baseURL: https://api.trustwell.com/genesis
  baseurl_source: declared
  description: Compliance documentation and requirements
  name: Trustwell Compliance API
  slug: trustwell-compliance-api
- baseURL: https://api.trustwell.com/genesis
  baseurl_source: declared
  description: Product specification management
  name: Trustwell Products API
  slug: trustwell-products-api
- baseURL: https://api.trustwell.com/genesis
  baseurl_source: declared
  description: Quality incident management
  name: Trustwell Quality API
  slug: trustwell-quality-api
- baseURL: https://api.trustwell.com/genesis
  baseurl_source: declared
  description: Recall and withdrawal management
  name: Trustwell Recalls API
  slug: trustwell-recalls-api
- baseURL: https://api.trustwell.com/genesis
  baseurl_source: declared
  description: Supplier relationship management
  name: Trustwell Suppliers API
  slug: trustwell-suppliers-api
- baseURL: https://api.trustwell.com/genesis
  baseurl_source: declared
  description: Farm-to-fork traceability (FSMA 204)
  name: Trustwell Traceability API
  slug: trustwell-traceability-api
artifact_total: 45
collections:
- collection_type: open
  name: Trustwell FoodLogiQ Compliance API
  slug: open-trustwell-compliance-api
- collection_type: open
  name: Trustwell FoodLogiQ API
  slug: open-trustwell-foodlogiq
- collection_type: open
  name: Trustwell FoodLogiQ Compliance Products API
  slug: open-trustwell-products-api
- collection_type: open
  name: Trustwell FoodLogiQ Compliance Quality API
  slug: open-trustwell-quality-api
- collection_type: open
  name: Trustwell FoodLogiQ Compliance Recalls API
  slug: open-trustwell-recalls-api
- collection_type: open
  name: Trustwell FoodLogiQ Compliance Suppliers API
  slug: open-trustwell-suppliers-api
- collection_type: open
  name: Trustwell FoodLogiQ Compliance Traceability API
  slug: open-trustwell-traceability-api
common:
- group: agent
  href: https://artifacts.apis.io/trustwell/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trustwell/rules/trustwell-rules.yml
  title: ''
  type: Spectral
  url: rules/trustwell-rules.yml
- group: design
  href: https://artifacts.apis.io/trustwell/rules/trustwell-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/trustwell-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/trustwell/json-ld/trustwell-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trustwell-context.jsonld
- group: design
  href: https://artifacts.apis.io/trustwell/vocabulary/trustwell-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trustwell-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trustwell/data-model/trustwell-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trustwell-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.trustwell.com/
- group: design
  href: https://artifacts.apis.io/trustwell/errors/trustwell-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trustwell-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trustwell/conformance/trustwell-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustwell-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trustwell/well-known/trustwell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustwell-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustwell/hosts/trustwell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustwell-hosts.yml
- group: build
  href: https://artifacts.apis.io/trustwell/integrations/trustwell-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/trustwell-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trustwell/vendors/trustwell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trustwell-vendors.yml
- group: build
  href: https://artifacts.apis.io/trustwell/packages/trustwell-packages.yml
  title: ''
  type: SDKs
  url: packages/trustwell-packages.yml
- group: build
  href: https://artifacts.apis.io/trustwell/packages/trustwell-packages.yml
  title: ''
  type: Packages
  url: packages/trustwell-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.trustwell.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trustwell.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.trustwell.com/sign-up/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trustwell.com/get-started/
- group: commercial
  href: https://artifacts.apis.io/trustwell/plans/trustwell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trustwell-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trustwell/rate-limits/trustwell-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trustwell-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trustwell/finops/trustwell-finops.yml
  title: ''
  type: FinOps
  url: finops/trustwell-finops.yml
- group: other
  href: https://artifacts.apis.io/trustwell/capabilities/trustwell-capability-edges.yml
  title: Trustwell Business Capability Map
  type: CapabilityMap
  url: capabilities/trustwell-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trustwell/agentic-access/trustwell-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trustwell-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trustwell/security/trustwell-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trustwell-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trustwell/security/trustwell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustwell-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trustwell/authentication/trustwell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustwell-authentication.yml
- group: company
  title: Trustwell Website
  type: Website
  url: https://www.trustwell.com/
- group: docs
  title: Developer Documentation
  type: Documentation
  url: https://docs.trustwell.com/
- group: docs
  title: Genesis API Documentation
  type: Documentation
  url: https://docs.trustwell.com/genesis/api/
- group: start
  title: Trustwell Connect Platform
  type: Portal
  url: https://www.trustwell.com/platform/
- group: other
  title: Products
  type: Products
  url: https://www.trustwell.com/products/
- group: company
  title: Trustwell Blog
  type: Blog
  url: https://blog.trustwell.com/
- group: company
  title: News and Press
  type: News
  url: https://www.trustwell.com/news-and-press/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.trustwell.com/privacy-policy/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.trustwell.com/terms-of-service/
- group: company
  title: Trustwell on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/trustwell-llc
- group: design
  title: Spectral Rules
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/trustwell/refs/heads/main/rules/trustwell-rules.yml
- group: commercial
  href: https://artifacts.apis.io/trustwell/terms/trustwell-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trustwell-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trustwell/privacy/trustwell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trustwell-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trustwell/compliance/trustwell-compliance.yml
  title: ''
  type: Attestations
  url: compliance/trustwell-compliance.yml
- group: other
  href: https://artifacts.apis.io/trustwell/eligibility/trustwell-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trustwell-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/trustwell/data-license/trustwell-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trustwell-data-license.yml
coverage:
  checked: '2026-12-03'
  detail: FoodLogiQ's API reference (the compliance/supplier surface) lives at api.foodlogiq.io as an Apiary embed of project foodlogiqv3, whose Apiary docs now return 404, so the page renders zero text and no contract can be read or generated.
  evidence:
  - status: 200
    url: https://api.foodlogiq.io/
  - status: 404
    url: https://foodlogiqv3.docs.apiary.io/
  - status: 200
    url: https://docs.trustwell.com/genesis/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-16'
description: 'Trustwell is a food industry software company formed from the merger of ESHA Research and FoodLogiQ in 2023, providing the food and beverage industry with an integrated platform covering product formulation, nutrition labeling, regulatory compliance, supply chain management, traceability, quality assurance, and recall management. The Trustwell Connect Platform offers two primary APIs: the Genesis Foods GraphQL API for nutrition analysis, food formulation, and label generation (with support for US, Canadian, EU, Mexican, and Australian regulatory standards), and the FoodLogiQ API for supply chain visibility, compliance management, supplier relationships, and FSMA 204-compliant traceability. Both APIs require X-API-KEY authentication. The platform serves food manufacturers, retailers, restaurants, and distributors across the global food supply chain.'
examples:
- key_count: 2
  name: Trustwell Foodlogiq Create Recall Example
  slug: trustwell-foodlogiq-create-recall-example
- key_count: 2
  name: Trustwell Foodlogiq List Suppliers Example
  slug: trustwell-foodlogiq-list-suppliers-example
- key_count: 2
  name: Trustwell Genesis Foods Query Example
  slug: trustwell-genesis-foods-query-example
finops:
- has_sources: true
  method: generated
  name: Trustwell Finops
  primary_unit: ''
  service_category: Food Safety & Compliance SaaS
  slug: trustwell-finops
  template: false
graphqls:
- description: The Trustwell Genesis Foods GraphQL API provides programmatic access to food formulation, nutrition analysis, and label generation capabilities. The GraphQL endpoint at api.trustwell.com/genesis suppo
  name: Trustwell GraphQL API
  slug: trustwell-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trustwell.png
json_schemas:
- name: FoodItem
  property_count: 13
  slug: trustwell-food-item
- name: ProductInput
  property_count: 4
  slug: trustwell-product-input
- name: QualityIncidentInput
  property_count: 4
  slug: trustwell-quality-incident-input
- name: QualityIncidentListResponse
  property_count: 2
  slug: trustwell-quality-incident-list-response
- name: QualityIncident
  property_count: 16
  slug: trustwell-quality-incident
- name: RecallInput
  property_count: 4
  slug: trustwell-recall-input
- name: Recall
  property_count: 17
  slug: trustwell-recall
- name: SupplierInput
  property_count: 3
  slug: trustwell-supplier-input
- name: SupplierListResponse
  property_count: 3
  slug: trustwell-supplier-list-response
- name: Supplier
  property_count: 12
  slug: trustwell-supplier
json_structures:
- name: Trustwell Food Item Structure
  property_count: 0
  slug: trustwell-food-item-structure
- name: Trustwell Supplier Structure
  property_count: 0
  slug: trustwell-supplier-structure
jsonld:
- class_count: 46
  name: Trustwell Context
  property_count: 6
  slug: trustwell-context
layout: provider
modified: '2026-05-19'
name: Trustwell
nav: Providers
network: true
overview: 'Trustwell publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Compliance API, Products API, Quality API, and 5 more. Tagged areas include Food Industry, Food Safety, Nutrition, Supply Chain, and Food Labeling.


  The Trustwell catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Trustwell''s developer surface includes support, signup flow, getting-started guide, authentication, documentation, developer portal, engineering blog, and 36 more developer resources.'
plans:
- name: Trustwell Plans Pricing
  plan_count: 1
  slug: trustwell-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Trustwell Rate Limits
  slug: trustwell-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Trustwell — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: trustwell-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Trustwell API Rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 3
    warn: 6
  slug: trustwell-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.51
  coverage:
    artifact_dirs: 39
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 62.1
    discoverability: 67.9
    operational_transparency: 19.0
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trustwell/trustwell-2026-06-20T195809.png
security:
- kind: authentication
  name: Trustwell Authentication
  slug: trustwell-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Trustwell Domain Security
  slug: trustwell-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Trustwell Trust Center
  slug: trustwell-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: trustwell-create-and-retrieve-quality-incident
  slug: trustwell-create-and-retrieve-quality-incident
  url: https://artifacts.apis.io/trustwell/skills/trustwell-create-and-retrieve-quality-incident.md
- name: trustwell-create-supplier
  slug: trustwell-create-supplier
  url: https://artifacts.apis.io/trustwell/skills/trustwell-create-supplier.md
- name: trustwell-list-and-create-product
  slug: trustwell-list-and-create-product
  url: https://artifacts.apis.io/trustwell/skills/trustwell-list-and-create-product.md
- name: trustwell-recall-management
  slug: trustwell-recall-management
  url: https://artifacts.apis.io/trustwell/skills/trustwell-recall-management.md
slug: trustwell
tags:
- Food Industry
- Food Safety
- Nutrition
- Supply Chain
- Food Labeling
- Traceability
- Compliance
- Food Technology
- Quality Management
- Recall
- Artificial Intelligence
website: https://www.trustwell.com/
---

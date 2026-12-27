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
    error_semantics: verified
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
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: SimpleLegal Agentic Access
  operation_count: 17
  slug: simplelegal-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- baseURL: https://app.simplelegal.com/api
  baseurl_source: declared
  description: The Cost Codes API from SimpleLegal — 1 operation(s) for cost codes.
  name: SimpleLegal Cost Codes API
  slug: simplelegal-cost-codes-api
- baseURL: https://app.simplelegal.com/api
  baseurl_source: declared
  description: The Invoices API from SimpleLegal — 2 operation(s) for invoices.
  name: SimpleLegal Invoices API
  slug: simplelegal-invoices-api
- baseURL: https://app.simplelegal.com/api
  baseurl_source: declared
  description: The Matters API from SimpleLegal — 2 operation(s) for matters.
  name: SimpleLegal Matters API
  slug: simplelegal-matters-api
- baseURL: https://app.simplelegal.com/api
  baseurl_source: declared
  description: The Payments API from SimpleLegal — 1 operation(s) for payments.
  name: SimpleLegal Payments API
  slug: simplelegal-payments-api
- baseURL: https://app.simplelegal.com/api
  baseurl_source: declared
  description: The Users API from SimpleLegal — 1 operation(s) for users.
  name: SimpleLegal Users API
  slug: simplelegal-users-api
- baseURL: https://app.simplelegal.com/api
  baseurl_source: declared
  description: The Vendors API from SimpleLegal — 2 operation(s) for vendors.
  name: SimpleLegal Vendors API
  slug: simplelegal-vendors-api
artifact_total: 37
collections:
- collection_type: open
  name: SimpleLegal Cost Codes API
  slug: open-simplelegal-cost-codes-api
- collection_type: open
  name: SimpleLegal Cost Codes Invoices API
  slug: open-simplelegal-invoices-api
- collection_type: open
  name: SimpleLegal Cost Codes Matters API
  slug: open-simplelegal-matters-api
- collection_type: open
  name: SimpleLegal Cost Codes Payments API
  slug: open-simplelegal-payments-api
- collection_type: open
  name: SimpleLegal Cost Codes Users API
  slug: open-simplelegal-users-api
- collection_type: open
  name: SimpleLegal Cost Codes Vendors API
  slug: open-simplelegal-vendors-api
- collection_type: open
  name: SimpleLegal API
  slug: open-simplelegal
common:
- group: design
  href: https://artifacts.apis.io/simplelegal/rules/simplelegal-rules.yml
  title: ''
  type: Spectral
  url: rules/simplelegal-rules.yml
- group: design
  href: https://artifacts.apis.io/simplelegal/rules/simplelegal-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/simplelegal-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/simplelegal/json-ld/simplelegal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simplelegal-context.jsonld
- group: design
  href: https://artifacts.apis.io/simplelegal/vocabulary/simplelegal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simplelegal-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simplelegal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simplelegal/data-model/simplelegal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simplelegal-data-model.yml
- group: design
  href: https://artifacts.apis.io/simplelegal/errors/simplelegal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simplelegal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simplelegal/conformance/simplelegal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplelegal-conformance.yml
- group: other
  href: https://artifacts.apis.io/simplelegal/hosts/simplelegal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simplelegal-hosts.yml
- group: build
  href: https://artifacts.apis.io/simplelegal/integrations/simplelegal-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/simplelegal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/simplelegal/vendors/simplelegal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simplelegal-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simplelegal.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simplelegal.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.simplelegal.com/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.onit.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.onit.com/leadership/
- group: commercial
  href: https://artifacts.apis.io/simplelegal/plans/simplelegal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplelegal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simplelegal/rate-limits/simplelegal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simplelegal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simplelegal/finops/simplelegal-finops.yml
  title: ''
  type: FinOps
  url: finops/simplelegal-finops.yml
- group: other
  href: https://artifacts.apis.io/simplelegal/capabilities/simplelegal-capability-edges.yml
  title: SimpleLegal Business Capability Map
  type: X-CapabilityMap
  url: capabilities/simplelegal-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/simplelegal/agentic-access/simplelegal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simplelegal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/simplelegal/security/simplelegal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simplelegal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simplelegal/security/simplelegal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplelegal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/simplelegal/authentication/simplelegal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplelegal-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simplelegal
- group: company
  title: ''
  type: Website
  url: https://www.simplelegal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.simplelegal.com/
- group: company
  title: ''
  type: Blog
  url: https://www.simplelegal.com/blog/
- group: other
  title: ''
  type: Parent Company
  url: https://www.onit.com/products/elm/simplelegal/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/SimpleLegal
- group: operate
  title: ''
  type: Support
  url: https://support.simplelegal.com/
- group: start
  title: ''
  type: CounselGO Vendor Portal
  url: https://www.simplelegal.com/counselgo
- group: commercial
  title: ''
  type: Legal Requests
  url: https://info.simplelegal.com/legal-requests-datasheet
- group: start
  title: ''
  type: Login
  url: https://app.simplelegal.com/
- group: auth
  href: https://artifacts.apis.io/simplelegal/well-known/simplelegal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simplelegal-security.txt
- group: agent
  href: https://artifacts.apis.io/simplelegal/well-known/simplelegal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplelegal-well-known.yml
- group: auth
  href: https://artifacts.apis.io/simplelegal/security/simplelegal-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/simplelegal-vulnerability-disclosure.yml
created: '2025-03-01'
description: SimpleLegal is Onit's mid-market enterprise legal management (ELM) platform trusted by 550+ corporate legal departments. It provides matter management, eBilling, spend management, vendor management, legal requests, and legal operations analytics for in-house legal teams. The SimpleLegal API is organized around REST with predictable, resource-oriented URLs, enabling integration with ERP and finance systems to eliminate duplicate data entry and automate legal operations workflows.
examples:
- key_count: 3
  name: SimpleLegal Create Matter Example
  slug: simplelegal-create-matter-example
- key_count: 3
  name: SimpleLegal Create Vendor Example
  slug: simplelegal-create-vendor-example
- key_count: 3
  name: SimpleLegal List Invoices Example
  slug: simplelegal-list-invoices-example
finops:
- has_sources: false
  method: generated
  name: SimpleLegal Finops
  primary_unit: request
  service_category: API
  slug: simplelegal-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simplelegal.png
json_schemas:
- name: CostCode
  property_count: 6
  slug: simplelegal-cost-code
- name: SimpleLegal Invoice
  property_count: 13
  slug: simplelegal-invoice
- name: SimpleLegal Matter
  property_count: 15
  slug: simplelegal-matter
- name: PaginatedResponse
  property_count: 4
  slug: simplelegal-paginated-response
- name: Payment
  property_count: 7
  slug: simplelegal-payment
- name: User
  property_count: 8
  slug: simplelegal-user
- name: SimpleLegal Vendor
  property_count: 10
  slug: simplelegal-vendor
json_structures:
- name: SimpleLegal Invoice Structure
  property_count: 0
  slug: simplelegal-invoice-structure
- name: SimpleLegal Matter Structure
  property_count: 0
  slug: simplelegal-matter-structure
jsonld:
- class_count: 39
  name: Simplelegal Context
  property_count: 4
  slug: simplelegal-context
layout: provider
modified: '2026-08-08'
name: SimpleLegal
nav: Providers
network: true
overview: 'SimpleLegal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cost Codes API, Invoices API, Matters API, and 3 more. Tagged areas include E-Billing, Enterprise Legal Management, Legal Operations, Matter Management, and Vendor Management.


  The SimpleLegal catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SimpleLegal''s developer surface includes pricing, authentication, documentation, engineering blog, GitHub presence, support, and 31 more developer resources.'
plans:
- name: SimpleLegal Plans Pricing
  plan_count: 3
  slug: simplelegal-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: SimpleLegal Rate Limits
  slug: simplelegal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SimpleLegal — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: simplelegal-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: SimpleLegal API Rules
  rule_count: 8
  severity_counts:
    error: 0
    hint: 0
    info: 3
    warn: 5
  slug: simplelegal-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.99
  coverage:
    artifact_dirs: 30
    catalog_earned: 64.5
    catalog_earned_first_party: 0.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.4
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 65.0
    developer_ergonomics: 27.3
    discoverability: 69.6
    operational_transparency: 21.4
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/simplelegal/simplelegal-2026-06-20T193933.png
security:
- kind: authentication
  name: SimpleLegal Authentication
  slug: simplelegal-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SimpleLegal Domain Security
  slug: simplelegal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SimpleLegal Vulnerability Disclosure
  slug: simplelegal-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: simplelegal-create-and-list-users
  slug: simplelegal-create-and-list-users
  url: https://artifacts.apis.io/simplelegal/skills/simplelegal-create-and-list-users.md
- name: simplelegal-create-and-retrieve-matter
  slug: simplelegal-create-and-retrieve-matter
  url: https://artifacts.apis.io/simplelegal/skills/simplelegal-create-and-retrieve-matter.md
slug: simplelegal
tags:
- E-Billing
- Enterprise Legal Management
- Legal Operations
- Matter Management
- Vendor Management
website: https://www.simplelegal.com/
---

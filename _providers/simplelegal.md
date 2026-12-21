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
  - '{''url'': ''https://www.simplelegal.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.onit.com/products/elm/simplelegal/ — a different registrable domain (simplelegal.com -> onit.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-20'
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
artifact_total: 31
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
  type: CapabilityMap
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
- name: SimpleLegal Invoice
  property_count: 13
  slug: simplelegal-invoice
- name: SimpleLegal Matter
  property_count: 15
  slug: simplelegal-matter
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


  SimpleLegal''s developer surface includes authentication, documentation, engineering blog, GitHub presence, support, and 16 more developer resources.'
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
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.56
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 58.4
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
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
slug: simplelegal
tags:
- E-Billing
- Enterprise Legal Management
- Legal Operations
- Matter Management
- Vendor Management
website: https://www.simplelegal.com/
---

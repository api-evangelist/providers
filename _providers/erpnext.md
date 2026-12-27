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
  - '{''url'': ''https://erpnext.com'', ''status'': 301, ''note'': ''declared website redirects to https://frappe.io/erpnext — a different registrable domain (erpnext.com -> frappe.io), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ERPNext Agentic Access
  operation_count: 9
  slug: erpnext-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://{your-erpnext-instance}/api
  baseurl_source: declared
  description: The Method API from ERPNext — 1 operation(s) for method.
  name: ERPNext Method API
  slug: erpnext-method-api
- baseURL: https://{your-erpnext-instance}/api
  baseurl_source: declared
  description: If you are developing something serious, you may want to use oAuth2.
  name: ERPNext Naive Authentication API
  slug: erpnext-naive-authentication-api
- baseURL: https://{your-erpnext-instance}/api
  baseurl_source: declared
  description: The Resource API from ERPNext — 2 operation(s) for resource.
  name: ERPNext Resource API
  slug: erpnext-resource-api
artifact_total: 22
collections:
- collection_type: open
  name: Frappe / ERPNext Method API
  slug: open-erpnext-method-api
- collection_type: open
  name: Frappe / ERPNext Method Naive Authentication API
  slug: open-erpnext-naive-authentication-api
- collection_type: open
  name: Frappe / ERPNext Method Resource API
  slug: open-erpnext-resource-api
common:
- group: agent
  href: https://artifacts.apis.io/erpnext/agentic-access/erpnext-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/erpnext-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/erpnext/security/erpnext-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/erpnext-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/erpnext/security/erpnext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/erpnext-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/erpnext/authentication/erpnext-authentication.yml
  title: ''
  type: Authentication
  url: authentication/erpnext-authentication.yml
- group: auth
  href: https://artifacts.apis.io/erpnext/scopes/erpnext-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/erpnext-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://erpnext.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.frappe.io/erpnext/introduction
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/frappe
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/erpnext-official
- group: company
  title: ''
  type: Blog
  url: https://frappe.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://frappe.io/erpnext/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://frappecloud.com/monitor
- group: other
  title: ''
  type: X
  url: https://x.com/erpnext
- group: commercial
  href: https://artifacts.apis.io/erpnext/plans/erpnext-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/erpnext-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/erpnext/rate-limits/erpnext-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/erpnext-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/erpnext/finops/erpnext-finops.yml
  title: ''
  type: FinOps
  url: finops/erpnext-finops.yml
created: '2026-06-13'
description: ERPNext is a free and open-source enterprise resource planning (ERP) platform built on the Frappe Framework. It provides a comprehensive REST API for managing accounting, inventory, manufacturing, sales, purchase, HR, and CRM modules. The Frappe Framework auto-generates RESTful endpoints for all DocTypes, supporting standard HTTP methods with JSON responses, token-based authentication, OAuth2, and flexible filtering and pagination.
examples:
- key_count: 1
  name: Customer Doctype
  slug: customer-doctype
- key_count: 1
  name: Doclist Response
  slug: doclist-response
- key_count: 2
  name: Login Request
  slug: login-request
- key_count: 3
  name: Login Response
  slug: login-response
finops:
- has_sources: false
  method: generated
  name: ERPNext Finops
  primary_unit: ''
  service_category: ''
  slug: erpnext-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/erpnext.png
json_schemas:
- name: DocList
  property_count: 1
  slug: doclist
- name: DocType
  property_count: 7
  slug: doctype
jsonld:
- class_count: 10
  name: context Context
  property_count: 4
  slug: context
layout: provider
modified: '2026-06-13'
name: ERPNext
nav: Providers
network: true
overview: 'ERPNext publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Method API, Naive Authentication API, and Resource API. Tagged areas include ERP, Accounting, Inventory, Manufacturing, and Sales.


  The ERPNext catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ERPNext''s developer surface includes authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: ERPNext Plans Pricing
  plan_count: 3
  slug: erpnext-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: ERPNext Rate Limits
  slug: erpnext-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ERPNext — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: erpnext-jsonschema-spectral-rules
scopes:
- name: ERPNext Scopes
  scope_count: 1
  slug: erpnext-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 18.8
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.49
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 55.8
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/erpnext/erpnext-2026-06-20T180820.png
security:
- kind: authentication
  name: ERPNext Authentication
  slug: erpnext-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: ERPNext Domain Security
  slug: erpnext-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ERPNext Vulnerability Disclosure
  slug: erpnext-vulnerability-disclosure
  summary_line: no policy recorded
slug: erpnext
tags:
- ERP
- Accounting
- Inventory
- Manufacturing
- Sales
- CRM
- Human Resources
- Open Source
website: https://erpnext.com
---

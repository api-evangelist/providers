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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: DoorLoop Agentic Access
  operation_count: 96
  slug: doorloop-agentic-access
  summary_line: 96 operations · 49 acting
api_count: 2
apis:
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Accounts API from DoorLoop — 2 operation(s) for accounts.
  name: DoorLoop Accounts API
  slug: doorloop-accounts-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Communications API from DoorLoop — 2 operation(s) for communications.
  name: DoorLoop Communications API
  slug: doorloop-communications-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Expenses API from DoorLoop — 2 operation(s) for expenses.
  name: DoorLoop Expenses API
  slug: doorloop-expenses-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Files API from DoorLoop — 3 operation(s) for files.
  name: DoorLoop Files API
  slug: doorloop-files-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Lease Charges API from DoorLoop — 2 operation(s) for lease charges.
  name: DoorLoop Lease Charges API
  slug: doorloop-lease-charges-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Lease Credits API from DoorLoop — 2 operation(s) for lease credits.
  name: DoorLoop Lease Credits API
  slug: doorloop-lease-credits-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Lease Payments API from DoorLoop — 2 operation(s) for lease payments.
  name: DoorLoop Lease Payments API
  slug: doorloop-lease-payments-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Lease Returned Payments API from DoorLoop — 2 operation(s) for lease returned payments.
  name: DoorLoop Lease Returned Payments API
  slug: doorloop-lease-returned-payments-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Leases API from DoorLoop — 6 operation(s) for leases.
  name: DoorLoop Leases API
  slug: doorloop-leases-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Notes API from DoorLoop — 2 operation(s) for notes.
  name: DoorLoop Notes API
  slug: doorloop-notes-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Owners API from DoorLoop — 2 operation(s) for owners.
  name: DoorLoop Owners API
  slug: doorloop-owners-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Portfolios API from DoorLoop — 2 operation(s) for portfolios.
  name: DoorLoop Portfolios API
  slug: doorloop-portfolios-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Properties API from DoorLoop — 2 operation(s) for properties.
  name: DoorLoop Properties API
  slug: doorloop-properties-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Reports API from DoorLoop — 4 operation(s) for reports.
  name: DoorLoop Reports API
  slug: doorloop-reports-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Tasks API from DoorLoop — 3 operation(s) for tasks.
  name: DoorLoop Tasks API
  slug: doorloop-tasks-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Tenants API from DoorLoop — 2 operation(s) for tenants.
  name: DoorLoop Tenants API
  slug: doorloop-tenants-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Units API from DoorLoop — 2 operation(s) for units.
  name: DoorLoop Units API
  slug: doorloop-units-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Users API from DoorLoop — 3 operation(s) for users.
  name: DoorLoop Users API
  slug: doorloop-users-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Vendor Bills API from DoorLoop — 2 operation(s) for vendor bills.
  name: DoorLoop Vendor Bills API
  slug: doorloop-vendor-bills-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Vendor Credits API from DoorLoop — 2 operation(s) for vendor credits.
  name: DoorLoop Vendor Credits API
  slug: doorloop-vendor-credits-api
- baseURL: https://api.doorloop.com
  baseurl_source: declared
  description: The Vendors API from DoorLoop — 2 operation(s) for vendors.
  name: DoorLoop Vendors API
  slug: doorloop-vendors-api
artifact_total: 52
common:
- group: other
  href: https://artifacts.apis.io/doorloop/capabilities/doorloop-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/doorloop-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/doorloop/agentic-access/doorloop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doorloop-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/doorloop/rules/doorloop-rules.yml
  title: ''
  type: Spectral
  url: rules/doorloop-rules.yml
- group: design
  href: https://artifacts.apis.io/doorloop/json-ld/doorloop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doorloop-context.jsonld
- group: design
  href: https://artifacts.apis.io/doorloop/vocabulary/doorloop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doorloop-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/doorloop/data-model/doorloop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doorloop-data-model.yml
- group: design
  href: https://artifacts.apis.io/doorloop/errors/doorloop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/doorloop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/doorloop/conformance/doorloop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doorloop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/doorloop/llms/doorloop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doorloop-llms.txt
- group: agent
  href: https://artifacts.apis.io/doorloop/mcp/doorloop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/doorloop-mcp.yml
- group: auth
  href: https://artifacts.apis.io/doorloop/well-known/doorloop-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doorloop-status-security.txt
- group: agent
  href: https://artifacts.apis.io/doorloop/well-known/doorloop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doorloop-well-known.yml
- group: other
  href: https://artifacts.apis.io/doorloop/hosts/doorloop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doorloop-hosts.yml
- group: build
  href: https://artifacts.apis.io/doorloop/integrations/doorloop-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/doorloop-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/doorloop/vendors/doorloop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doorloop-vendors.yml
- group: build
  href: https://artifacts.apis.io/doorloop/packages/doorloop-packages.yml
  title: ''
  type: SDKs
  url: packages/doorloop-packages.yml
- group: build
  href: https://artifacts.apis.io/doorloop/packages/doorloop-packages.yml
  title: ''
  type: Packages
  url: packages/doorloop-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doorloop.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://support.doorloop.com/en/
- group: auth
  title: ''
  type: Security
  url: https://www.doorloop.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doorloop.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.doorloop.com/press
- group: start
  title: ''
  type: Login
  url: https://www.doorloop.com/login
- group: auth
  href: https://artifacts.apis.io/doorloop/authentication/doorloop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doorloop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/doorloop/security/doorloop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/doorloop-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/doorloop/security/doorloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doorloop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.doorloop.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.doorloop.com/reference/introduction
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/mezbahalam/doorloop
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/doorloop/
- group: company
  title: ''
  type: Blog
  url: https://www.doorloop.com/blogs/doorloop
- group: commercial
  title: ''
  type: Pricing
  url: https://www.doorloop.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.doorloop.com
- group: other
  title: ''
  type: X
  url: https://x.com/doorloopapp
- group: commercial
  href: https://artifacts.apis.io/doorloop/plans/doorloop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doorloop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/doorloop/rate-limits/doorloop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doorloop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doorloop/finops/doorloop-finops.yml
  title: ''
  type: FinOps
  url: finops/doorloop-finops.yml
created: '2026-06-13'
description: DoorLoop is property management software with a REST API for managing properties, units, leases, rent collection, maintenance requests, accounting, and tenant communication. The API provides two-way access to read and write data across nearly every DoorLoop feature, with predictable resource-oriented URLs, JSON-encoded request and response bodies, and standard HTTP response codes. API access is included on the Premium plan.
finops:
- has_sources: true
  method: derived
  name: DoorLoop Finops
  primary_unit: unit
  service_category: ''
  slug: doorloop-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/doorloop.png
json_schemas:
- name: Account
  property_count: 5
  slug: doorloop-account
- name: communication
  property_count: 17
  slug: doorloop-communication
- name: expense
  property_count: 11
  slug: doorloop-expense
- name: file
  property_count: 10
  slug: doorloop-file
- name: fullLeaseCreateRequest
  property_count: 18
  slug: doorloop-full-lease-create-request
- name: Lease-Payment
  property_count: 21
  slug: doorloop-lease-payment
- name: leaseReversedPayment
  property_count: 7
  slug: doorloop-lease-reversed-payment
- name: journalEntry
  property_count: 6
  slug: doorloop-lease-transaction
- name: mongoId
  property_count: 0
  slug: doorloop-mongo-id
- name: note
  property_count: 7
  slug: doorloop-note
- name: owner
  property_count: 22
  slug: doorloop-owner
- name: profitAndLossReportItem
  property_count: 2
  slug: doorloop-profit-and-loss-report-item
- name: propertyGroup
  property_count: 3
  slug: doorloop-property-group
- name: property
  property_count: 12
  slug: doorloop-property
- name: task
  property_count: 21
  slug: doorloop-task
- name: tenant
  property_count: 25
  slug: doorloop-tenant
- name: unit
  property_count: 15
  slug: doorloop-unit
- name: user
  property_count: 23
  slug: doorloop-user
- name: vendor
  property_count: 23
  slug: doorloop-vendor
- name: vendorTransaction
  property_count: 10
  slug: doorloop-vendor-transaction
jsonld:
- class_count: 31
  name: Doorloop Context
  property_count: 150
  slug: doorloop-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.doorloop.com over HTTP.
  name: DoorLoop MCP Server
  slug: doorloop
modified: '2026-06-13'
name: DoorLoop
nav: Providers
network: true
overview: 'DoorLoop publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Accounts API, Communications API, Expenses API, and 18 more. Tagged areas include Property Management, Real Estate, Leases, Rent Collection, and Maintenance.


  The DoorLoop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DoorLoop''s developer surface includes support, authentication, documentation, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: DoorLoop Plans Pricing
  plan_count: 3
  slug: doorloop-plans-pricing
- name: DoorLoop Price Estimates
  plan_count: 0
  slug: doorloop-price-estimates
random_paper: 20
rate_limits:
- limit_count: 0
  name: DoorLoop Rate Limits
  slug: doorloop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: DoorLoop API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 6
  slug: doorloop-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 56.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.26
  coverage:
    artifact_dirs: 31
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 84.4
    developer_ergonomics: 35.7
    discoverability: 86.7
    operational_transparency: 28.6
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/doorloop/doorloop-2026-06-20T180153.png
security:
- kind: authentication
  name: DoorLoop Authentication
  slug: doorloop-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DoorLoop Domain Security
  slug: doorloop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DoorLoop Vulnerability Disclosure
  slug: doorloop-vulnerability-disclosure
  summary_line: no policy recorded
slug: doorloop
tags:
- Property Management
- Real Estate
- Leases
- Rent Collection
- Maintenance
- Accounting
- Tenant Communication
website: https://www.doorloop.com
---

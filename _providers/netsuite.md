---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: REST-based interface to NetSuite business objects as JSON resources with CRUD operations, SuiteQL high-performance queries, and an OpenAPI 3.0 definition that provides rich object metadata for records
  name: NetSuite SuiteTalk REST Web Services
  slug: suitetalk-rest
- description: Long-standing SOAP-based integration API to NetSuite records and business logic, suitable for bulk operations, custom records, and legacy ERP integration scenarios.
  name: NetSuite SuiteTalk SOAP Web Services
  slug: suitetalk-soap
- description: Framework for exposing custom server-side SuiteScript as REST endpoints hosted in NetSuite, enabling tailored integrations and custom business logic over HTTP.
  name: NetSuite RESTlets
  slug: restlets
- description: REST Web Services API for creating, reading, updating, and deleting NetSuite records such as customers, vendors, sales orders, invoices, items, and journal entries. Authentication uses OAuth 2.0 (auth
  name: Oracle NetSuite SuiteTalk REST Record API
  slug: suitetalk-rest-record-api
- description: REST endpoint for executing SuiteQL (SQL-like) queries against NetSuite records and transactions for reporting and integration use cases. Returns paginated JSON results and uses the same OAuth 2.0 flo
  name: Oracle NetSuite SuiteQL Query API
  slug: suiteql-query-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/netsuite/security/netsuite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netsuite-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/netsuite
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/netsuite
- group: company
  title: ''
  type: Website
  url: https://www.netsuite.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/cloud/saas/netsuite/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.netsuite.com/portal/platform/developer/suitecloud-developer-tools.shtml
- group: other
  title: ''
  type: SuiteTalk Platform
  url: https://www.netsuite.com/portal/platform/developer/suitetalk.shtml
- group: start
  title: ''
  type: Signup
  url: https://www.netsuite.com/portal/forms/free-product-tour.shtml
created: '2026-05-11'
description: Oracle NetSuite is a cloud-based business management suite that combines ERP, financials, CRM, inventory, supply chain, ecommerce, and human capital management into a single platform for mid-market and enterprise companies. NetSuite's SuiteCloud platform exposes both REST web services (SuiteTalk REST, with OpenAPI 3.0 metadata, SuiteQL queries, and CRUD on standard and custom records) and SOAP web services (SuiteTalk SOAP), plus the RESTlets framework for exposing custom server-side SuiteScript as REST endpoints.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/netsuite.png
layout: provider
modified: '2026-05-11'
name: Oracle NetSuite
nav: Providers
network: true
overview: 'Oracle NetSuite is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include ERP, CRM, Finance, Accounting, and Inventory.


  Oracle NetSuite''s developer surface includes documentation, signup flow, and 6 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 13.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.83
  coverage:
    artifact_dirs: 4
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/netsuite/netsuite-2026-06-20T190208.png
security:
- kind: domain-security
  name: Oracle NetSuite Domain Security
  slug: netsuite-domain-security
  summary_line: TLSv1.3 · DMARC
slug: netsuite
tags:
- ERP
- CRM
- Finance
- Accounting
- Inventory
- E-Commerce
- Business Management
- Cloud ERP
website: https://www.netsuite.com/
---

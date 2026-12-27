---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    agent_skills: verified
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 0
  name: Zuper Agentic Access
  operation_count: 69
  slug: zuper-agentic-access
  summary_line: 69 operations · 42 acting
api_count: 1
apis:
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: Asset tracking — lifecycle management, inspection forms, bulk operations, and history
  name: Zuper Assets API
  slug: zuper-assets-api
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: API key generation and base URL discovery
  name: Zuper Authentication API
  slug: zuper-authentication-api
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: Customer relationship management — create, update, search, and manage customer records
  name: Zuper Customers API
  slug: zuper-customers-api
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: Invoice generation, management, and status tracking
  name: Zuper Invoices API
  slug: zuper-invoices-api
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: Job lifecycle management — creation, scheduling, assignment, status updates, and route optimization
  name: Zuper Jobs API
  slug: zuper-jobs-api
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: Customer organization (account) management
  name: Zuper Organizations API
  slug: zuper-organizations-api
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: Multi-job project management with phases, milestones, and dependencies
  name: Zuper Projects API
  slug: zuper-projects-api
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: Service property management and service task assignment
  name: Zuper Properties API
  slug: zuper-properties-api
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: Vendor purchase order management
  name: Zuper Purchase Orders API
  slug: zuper-purchase-orders-api
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: Field team management and assignments
  name: Zuper Teams API
  slug: zuper-teams-api
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: Field staff timesheet and time-off management
  name: Zuper Timesheets API
  slug: zuper-timesheets-api
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: Platform user management and skills tracking
  name: Zuper Users API
  slug: zuper-users-api
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: Vendor management and catalog operations
  name: Zuper Vendors API
  slug: zuper-vendors-api
- baseURL: https://accounts.zuperpro.com/api
  baseurl_source: declared
  description: Webhook registration and event subscription management
  name: Zuper Webhooks API
  slug: zuper-webhooks-api
artifact_total: 43
collections:
- collection_type: open
  name: Zuper REST Assets API
  slug: open-zuper-assets-api
- collection_type: open
  name: Zuper REST Assets Authentication API
  slug: open-zuper-authentication-api
- collection_type: open
  name: Zuper REST Assets Customers API
  slug: open-zuper-customers-api
- collection_type: open
  name: Zuper REST Assets Invoices API
  slug: open-zuper-invoices-api
- collection_type: open
  name: Zuper REST Assets Jobs API
  slug: open-zuper-jobs-api
- collection_type: open
  name: Zuper REST Assets Organizations API
  slug: open-zuper-organizations-api
- collection_type: open
  name: Zuper REST Assets Projects API
  slug: open-zuper-projects-api
- collection_type: open
  name: Zuper REST Assets Properties API
  slug: open-zuper-properties-api
- collection_type: open
  name: Zuper REST Assets Purchase Orders API
  slug: open-zuper-purchase-orders-api
- collection_type: open
  name: Zuper REST Assets Teams API
  slug: open-zuper-teams-api
- collection_type: open
  name: Zuper REST Assets Timesheets API
  slug: open-zuper-timesheets-api
- collection_type: open
  name: Zuper REST Assets Users API
  slug: open-zuper-users-api
- collection_type: open
  name: Zuper REST Assets Vendors API
  slug: open-zuper-vendors-api
- collection_type: open
  name: Zuper REST Assets Webhooks API
  slug: open-zuper-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/zuper/capabilities/zuper-capability-edges.yml
  title: Zuper Business Capability Map
  type: CapabilityMap
  url: capabilities/zuper-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zuper/agentic-access/zuper-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zuper-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zuper/security/zuper-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zuper-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zuper/security/zuper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zuper-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zuper/authentication/zuper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zuper-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.zuper.co/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.zuper.co/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ZuperHQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zuperco/
- group: company
  title: ''
  type: Blog
  url: https://www.zuper.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zuper.co/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zuper.co/
- group: other
  title: ''
  type: X
  url: https://x.com/zuperinc
- group: commercial
  href: https://artifacts.apis.io/zuper/plans/zuper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zuper-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zuper/rate-limits/zuper-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zuper-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zuper/finops/zuper-finops.yml
  title: ''
  type: FinOps
  url: finops/zuper-finops.yml
- group: other
  href: https://artifacts.apis.io/zuper/compliance/zuper-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zuper-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zuperhq/zuper-discovery-kit
created: '2026-06-13'
description: Zuper is an intelligent field service management platform that consolidates job scheduling, dispatching, customer management, invoicing, timesheets, and field team operations into a single AI-powered operating system. The Zuper REST API gives developers programmatic access to all platform data, enabling seamless integration with third-party systems across jobs, assets, projects, inventory, contracts, and financials. Authentication is handled via API keys transmitted through the x-api-key header, with region-specific base URLs discovered at runtime. The API supports over 300 endpoints organized across functional areas including customers, jobs, scheduling, proposals, purchase orders, timesheets, teams, and communications. Zuper also provides a server-side SDK via npm (zuper-sdk) and a Model Context Protocol (MCP) server for AI agent integration.
examples:
- key_count: 3
  name: Zuper Create Customer Example
  slug: zuper-create-customer-example
- key_count: 3
  name: Zuper Create Job Example
  slug: zuper-create-job-example
- key_count: 3
  name: Zuper Get Jobs Example
  slug: zuper-get-jobs-example
finops:
- has_sources: false
  method: generated
  name: Zuper Finops
  primary_unit: ''
  service_category: ''
  slug: zuper-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zuper.png
json_schemas:
- name: Zuper Asset
  property_count: 20
  slug: zuper-asset
- name: Zuper Customer
  property_count: 19
  slug: zuper-customer
- name: Zuper Job
  property_count: 21
  slug: zuper-job
jsonld:
- class_count: 12
  name: Zuper Context
  property_count: 65
  slug: zuper-context
layout: provider
modified: '2026-06-13'
name: Zuper
nav: Providers
network: true
overview: 'Zuper publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Assets API, Authentication API, Customers API, and 11 more. Tagged areas include Field Service Management, Scheduling, Dispatching, Invoicing, and Timesheets.


  The Zuper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zuper''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Zuper Plans Pricing
  plan_count: 3
  slug: zuper-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Zuper Rate Limits
  slug: zuper-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zuper — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: zuper-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.09
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 65.1
    developer_ergonomics: 42.3
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zuper/zuper-2026-06-20T202002.png
security:
- kind: authentication
  name: Zuper Authentication
  slug: zuper-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zuper Domain Security
  slug: zuper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zuper Trust Center
  slug: zuper-trust-center
  summary_line: SOC 2, ISO 27001
slug: zuper
tags:
- Field Service Management
- Scheduling
- Dispatching
- Invoicing
- Timesheets
- Asset Management
- Work Orders
- Customer Management
- Inventory
- Project
website: https://www.zuper.co/
---

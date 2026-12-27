---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Smarfle Agentic Access
  operation_count: 14
  slug: smarfle-com-agentic-access
  summary_line: 14 operations · 5 acting
api_count: 2
apis:
- description: 'Remote MCP server that lets Claude, ChatGPT and other MCP clients read a Smarfle business''s jobs, customers, invoices and services and, when allowed, add customers, update customers, request jobs and '
  name: Smarfle MCP Server
  slug: smarfle-com-mcp
- baseURL: https://www.smarfle.com/api/v1
  baseurl_source: declared
  description: Returns the business and the API key behind the request, so a client can confirm which Smarfle business it is reading and writing.
  name: Smarfle Account API
  slug: smarfle-com-account-api
- baseURL: https://www.smarfle.com/api/v1
  baseurl_source: declared
  description: List, search, create and update the customers and leads of a Smarfle field-service business, with contact details, address, status and tags.
  name: Smarfle Customers API
  slug: smarfle-com-customers-api
- baseURL: https://www.smarfle.com/api/v1
  baseurl_source: declared
  description: List and read invoices by status, customer or job, including line items, totals, due date and payment status.
  name: Smarfle Invoices API
  slug: smarfle-com-invoices-api
- baseURL: https://www.smarfle.com/api/v1
  baseurl_source: declared
  description: List and read scheduled jobs and submit job requests that the business office confirms and schedules in Smarfle.
  name: Smarfle Jobs API
  slug: smarfle-com-jobs-api
- baseURL: https://www.smarfle.com/api/v1
  baseurl_source: declared
  description: List the services a Smarfle business offers, with their prices.
  name: Smarfle Services API
  slug: smarfle-com-services-api
- baseURL: https://www.smarfle.com/api/v1
  baseurl_source: declared
  description: Subscribe to, list and delete webhook endpoints that receive Smarfle events as they happen.
  name: Smarfle Webhooks API
  slug: smarfle-com-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Smarfle Com Webhooks
  slug: smarfle-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/smarfle-com/rate-limits/smarfle-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smarfle-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/conventions/smarfle-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smarfle-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/errors/smarfle-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/smarfle-com-error-codes.yml
- group: build
  href: https://artifacts.apis.io/smarfle-com/integrations/smarfle-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/smarfle-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/smarfle-com/capabilities/smarfle-com-capability-edges.yml
  title: Smarfle Business Capability Map
  type: CapabilityMap
  url: capabilities/smarfle-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smarfle-com/agentic-access/smarfle-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smarfle-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/smarfle-com/plans/smarfle-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smarfle-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/rules/smarfle-com-rules.yml
  title: ''
  type: Spectral
  url: rules/smarfle-com-rules.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/json-ld/smarfle-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smarfle-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/smarfle-com/vocabulary/smarfle-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smarfle-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/smarfle-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/asyncapi/smarfle-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/smarfle-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/data-model/smarfle-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smarfle-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/errors/smarfle-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smarfle-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/conformance/smarfle-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smarfle-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smarfle-com/llms/smarfle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smarfle-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/smarfle-com/well-known/smarfle-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smarfle-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/smarfle-com/hosts/smarfle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smarfle-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/smarfle-com/vendors/smarfle-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smarfle-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.smarfle.com/features/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smarfle.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.smarfle.com/help-center
- group: operate
  title: ''
  type: StatusPage
  url: https://www.smarfle.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smarfle.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smarfle.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.smarfle.com/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.smarfle.com/features/client-portal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smarfle
- group: auth
  href: https://artifacts.apis.io/smarfle-com/authentication/smarfle-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smarfle-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/smarfle-com/security/smarfle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smarfle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smarfle.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.smarfle.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.smarfle.com/api/v1/openapi.json
created: '2026-11-26'
description: Smarfle provides a cloud‑based CRM platform tailored for field service businesses, contractors, and home‑service providers. It combines job scheduling, invoicing, customer communication, and payment processing into a single web and mobile application. Users can manage crews, track jobs, send quotes, collect payments via Stripe links, and automate reminders. The service emphasizes offline access, GPS dispatch, and integration with email, SMS, and voice channels, aiming to streamline operations for trades such as plumbing, HVAC, landscaping, and more.
json_schemas:
- name: Account
  property_count: 3
  slug: smarfle-com-account
- name: CustomerCreate
  property_count: 12
  slug: smarfle-com-customer-create
- name: Customer
  property_count: 13
  slug: smarfle-com-customer
- name: CustomerUpdate
  property_count: 12
  slug: smarfle-com-customer-update
- name: Invoice
  property_count: 21
  slug: smarfle-com-invoice
- name: JobRequest
  property_count: 12
  slug: smarfle-com-job-request
- name: Job
  property_count: 20
  slug: smarfle-com-job
- name: Service
  property_count: 12
  slug: smarfle-com-service
- name: WebhookCreate
  property_count: 3
  slug: smarfle-com-webhook-create
- name: Webhook
  property_count: 7
  slug: smarfle-com-webhook
jsonld:
- class_count: 11
  name: Smarfle Com Context
  property_count: 60
  slug: smarfle-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.smarfle.com requiring OAuth; 12 tools listed.
  name: Smarfle MCP Server
  slug: smarfle-mcp-server
modified: '2026-12-06'
name: Smarfle
nav: Providers
network: true
overview: 'Smarfle publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Customers API, Invoices API, and 4 more. Tagged areas include Company, CRM, Field Service Management, Invoicing, and Scheduling.


  The Smarfle catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Smarfle''s developer surface includes support, pricing, getting-started guide, authentication, documentation, API reference, and 27 more developer resources.'
plans:
- name: Smarfle Plans Pricing
  plan_count: 4
  slug: smarfle-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Smarfle Rate Limits
  slug: smarfle-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Smarfle API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: smarfle-com-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.56
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 45.9
    discoverability: 71.7
    operational_transparency: 45.2
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Smarfle Authentication
  slug: smarfle-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Smarfle Domain Security
  slug: smarfle-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: smarfle-com-create-and-get-customer
  slug: smarfle-com-create-and-get-customer
  url: https://artifacts.apis.io/smarfle-com/skills/smarfle-com-create-and-get-customer.md
- name: smarfle-com-job-workflow
  slug: smarfle-com-job-workflow
  url: https://artifacts.apis.io/smarfle-com/skills/smarfle-com-job-workflow.md
- name: smarfle-com-manage-webhooks
  slug: smarfle-com-manage-webhooks
  url: https://artifacts.apis.io/smarfle-com/skills/smarfle-com-manage-webhooks.md
slug: smarfle-com
tags:
- Company
- CRM
- Field Service Management
- Invoicing
- Scheduling
website: https://www.smarfle.com
---

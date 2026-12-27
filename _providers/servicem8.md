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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: ServiceM8 Agentic Access
  operation_count: 63
  slug: servicem8-agentic-access
  summary_line: 63 operations · 36 acting
api_count: 1
apis:
- baseURL: https://api.servicem8.com/api_1.0
  baseurl_source: declared
  description: Files linked to jobs - photos, PDFs, signed documents.
  name: ServiceM8 Attachments API
  slug: servicem8-attachments-api
- baseURL: https://api.servicem8.com/api_1.0
  baseurl_source: declared
  description: Coloured labels used to tag jobs and clients.
  name: ServiceM8 Badges API
  slug: servicem8-badges-api
- baseURL: https://api.servicem8.com/api_1.0
  baseurl_source: declared
  description: Companies (clients/customers) and their contacts.
  name: ServiceM8 Clients API
  slug: servicem8-clients-api
- baseURL: https://api.servicem8.com/api_1.0
  baseurl_source: declared
  description: Scheduled bookings and recorded time entries on a job.
  name: ServiceM8 Job Activities API
  slug: servicem8-job-activities-api
- baseURL: https://api.servicem8.com/api_1.0
  baseurl_source: declared
  description: People attached to a specific job (billing, site, etc.).
  name: ServiceM8 Job Contacts API
  slug: servicem8-job-contacts-api
- baseURL: https://api.servicem8.com/api_1.0
  baseurl_source: declared
  description: Jobs - the central record for a piece of work.
  name: ServiceM8 Jobs API
  slug: servicem8-jobs-api
- baseURL: https://api.servicem8.com/api_1.0
  baseurl_source: declared
  description: Materials catalog and job material line items.
  name: ServiceM8 Materials API
  slug: servicem8-materials-api
- baseURL: https://api.servicem8.com/api_1.0
  baseurl_source: declared
  description: Workflow stages jobs move through.
  name: ServiceM8 Queues API
  slug: servicem8-queues-api
- baseURL: https://api.servicem8.com/api_1.0
  baseurl_source: declared
  description: Staff members - technicians and office users.
  name: ServiceM8 Staff API
  slug: servicem8-staff-api
- baseURL: https://api.servicem8.com/api_1.0
  baseurl_source: declared
  description: ServiceM8 account records an integration operates against.
  name: ServiceM8 Vendors API
  slug: servicem8-vendors-api
- baseURL: https://api.servicem8.com/api_1.0
  baseurl_source: declared
  description: Object and event webhook subscriptions.
  name: ServiceM8 Webhooks API
  slug: servicem8-webhooks-api
artifact_total: 33
collections:
- collection_type: open
  name: ServiceM8 REST Attachments API
  slug: open-servicem8-attachments-api
- collection_type: open
  name: ServiceM8 REST Attachments Badges API
  slug: open-servicem8-badges-api
- collection_type: open
  name: ServiceM8 REST Attachments Clients API
  slug: open-servicem8-clients-api
- collection_type: open
  name: ServiceM8 REST Attachments Job Activities API
  slug: open-servicem8-job-activities-api
- collection_type: open
  name: ServiceM8 REST Attachments Job Contacts API
  slug: open-servicem8-job-contacts-api
- collection_type: open
  name: ServiceM8 REST Attachments Jobs API
  slug: open-servicem8-jobs-api
- collection_type: open
  name: ServiceM8 REST Attachments Materials API
  slug: open-servicem8-materials-api
- collection_type: open
  name: ServiceM8 REST Attachments Queues API
  slug: open-servicem8-queues-api
- collection_type: open
  name: ServiceM8 REST Attachments Staff API
  slug: open-servicem8-staff-api
- collection_type: open
  name: ServiceM8 REST Attachments Vendors API
  slug: open-servicem8-vendors-api
- collection_type: open
  name: ServiceM8 REST Attachments Webhooks API
  slug: open-servicem8-webhooks-api
- collection_type: open
  name: ServiceM8 REST API
  slug: open-servicem8
common:
- group: other
  href: https://artifacts.apis.io/servicem8/capabilities/servicem8-capability-edges.yml
  title: ServiceM8 Business Capability Map
  type: CapabilityMap
  url: capabilities/servicem8-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/servicem8/agentic-access/servicem8-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/servicem8-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/servicem8/security/servicem8-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/servicem8-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/servicem8/security/servicem8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servicem8-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/servicem8/authentication/servicem8-authentication.yml
  title: ''
  type: Authentication
  url: authentication/servicem8-authentication.yml
- group: auth
  href: https://artifacts.apis.io/servicem8/scopes/servicem8-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/servicem8-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/servicem8
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/servicem8
- group: company
  title: ''
  type: Website
  url: https://www.servicem8.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.servicem8.com/docs
- group: commercial
  href: https://artifacts.apis.io/servicem8/plans/servicem8-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/servicem8-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/servicem8/rate-limits/servicem8-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/servicem8-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/servicem8/finops/servicem8-finops.yml
  title: ''
  type: FinOps
  url: finops/servicem8-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.servicem8.com/feed/
created: '2026-07-03'
description: ServiceM8 is field service and job management software for trade and home-service businesses - electricians, plumbers, HVAC, cleaners, landscapers, and similar contractors. It manages the full job lifecycle from lead and quote through scheduling, dispatch, on-site work, materials, invoicing, and payment. ServiceM8 publishes a documented REST API at https://api.servicem8.com/api_1.0 that exposes its core objects - Jobs, Job Activities, Clients (Companies), Contacts, Staff, Materials, Job Materials, Attachments, Queues, Vendors, and Badges - as plain JSON over HTTP using GET, POST, and DELETE. Private integrations authenticate with an API key (X-API-Key header); public add-ons use OAuth 2.0. Object and event webhook subscriptions push change notifications to a callback URL.
finops:
- has_sources: true
  method: generated
  name: ServiceM8 Finops
  primary_unit: ''
  service_category: Field Service Management Software
  slug: servicem8-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/servicem8.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.servicem8.com over HTTP.
  name: ServiceM8 MCP Server
  slug: servicem8
modified: '2026-07-03'
name: ServiceM8
nav: Providers
network: true
overview: 'ServiceM8 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Attachments API, Badges API, Clients API, and 8 more. Tagged areas include Field Service Management, Job Management, Trade, Scheduling, and Dispatch.


  The ServiceM8 catalog on APIs.io includes 1 Spectral governance ruleset.


  ServiceM8''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: ServiceM8 Plans Pricing
  plan_count: 5
  slug: servicem8-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: ServiceM8 Rate Limits
  slug: servicem8-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: ServiceM8 API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: servicem8-rules
scopes:
- name: ServiceM8 Scopes
  scope_count: 11
  slug: servicem8-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 31.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.24
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.9
    developer_ergonomics: 31.4
    discoverability: 68.3
    operational_transparency: 21.4
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/servicem8/servicem8-2026-09-02T155003.png
security:
- kind: authentication
  name: ServiceM8 Authentication
  slug: servicem8-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: ServiceM8 Domain Security
  slug: servicem8-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ServiceM8 Vulnerability Disclosure
  slug: servicem8-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: servicem8
tags:
- Field Service Management
- Job Management
- Trade
- Scheduling
- Dispatch
- Invoicing
- Home Services
website: https://www.servicem8.com
---

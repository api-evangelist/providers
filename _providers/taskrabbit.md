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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: TaskRabbit Agentic Access
  operation_count: 14
  slug: taskrabbit-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- baseURL: https://{api_subdomain}.partner-platform.taskrabbit.com/2025-12
  baseurl_source: declared
  description: Dolly-based on-demand delivery, quoting, and routing.
  name: TaskRabbit Delivery API
  slug: taskrabbit-delivery-api
- baseURL: https://{api_subdomain}.partner-platform.taskrabbit.com/2025-12
  baseurl_source: declared
  description: Real-time bookable time windows for Home Services projects.
  name: TaskRabbit Home Services Availability API
  slug: taskrabbit-home-services-availability-api
- baseURL: https://{api_subdomain}.partner-platform.taskrabbit.com/2025-12
  baseurl_source: declared
  description: Bid, book, retrieve, cancel, and reschedule Home Services projects.
  name: TaskRabbit Home Services Booking API
  slug: taskrabbit-home-services-booking-api
- baseURL: https://{api_subdomain}.partner-platform.taskrabbit.com/2025-12
  baseurl_source: declared
  description: Partner brand service catalog for Home Services.
  name: TaskRabbit Home Services Catalog API
  slug: taskrabbit-home-services-catalog-api
- baseURL: https://{api_subdomain}.partner-platform.taskrabbit.com/2025-12
  baseurl_source: declared
  description: Pricing and eligibility estimation for Home Services projects.
  name: TaskRabbit Home Services Estimate API
  slug: taskrabbit-home-services-estimate-api
artifact_total: 17
collections:
- collection_type: open
  name: TaskRabbit Partner Delivery API
  slug: open-taskrabbit-delivery-api
- collection_type: open
  name: TaskRabbit Partner Delivery Home Services Availability API
  slug: open-taskrabbit-home-services-availability-api
- collection_type: open
  name: TaskRabbit Partner Delivery Home Services Booking API
  slug: open-taskrabbit-home-services-booking-api
- collection_type: open
  name: TaskRabbit Partner Delivery Home Services Catalog API
  slug: open-taskrabbit-home-services-catalog-api
- collection_type: open
  name: TaskRabbit Partner Delivery Home Services Estimate API
  slug: open-taskrabbit-home-services-estimate-api
common:
- group: agent
  href: https://artifacts.apis.io/taskrabbit/agentic-access/taskrabbit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taskrabbit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/taskrabbit/security/taskrabbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskrabbit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/taskrabbit/authentication/taskrabbit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taskrabbit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/taskrabbit/scopes/taskrabbit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/taskrabbit-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taskrabbit
- group: company
  title: ''
  type: Website
  url: https://www.taskrabbit.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.taskrabbit.com/
- group: commercial
  href: https://artifacts.apis.io/taskrabbit/plans/taskrabbit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taskrabbit-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.taskrabbit.com/blog/
created: '2026-07-03'
description: TaskRabbit is a gig-economy marketplace connecting customers with local, vetted Taskers for furniture assembly, handyman work, moving, and other home services. Ingka Group (IKEA) acquired TaskRabbit in 2017 and has since deepened the integration, including in-store and checkout-time TaskRabbit assembly booking at IKEA. TaskRabbit's original developer story dates to February 2012, when it ran an open API that let third-party to-do apps (Astrid, Producteev) create tasks on a user's behalf; that early open, self-serve API is long gone. In November 2024 TaskRabbit acquired on-demand delivery company Dolly and rebranded its service as TaskRabbit Delivery. Today TaskRabbit operates one gated Partner API program (developer.taskrabbit.com) spanning two live surfaces - Delivery (built on Dolly's pre-existing Partner API, "PAPI") and a newer, 2025-12-versioned Home Services Partner Platform (Estimate, Availability, Bid, Book) that lets approved partners quote, book, and manage TaskRabbit
  projects, including IKEA-style furniture assembly, inside their own apps. Access requires partner approval (TaskRabbit reviews requests within about two business days) and Auth0 OAuth2 client-credentials (machine-to-machine) tokens; there is no public self-serve signup and no published API price list, since commercial terms are negotiated per partner. End-customer pricing on TaskRabbit itself follows a standard Service Fee plus Trust & Support Fee structure layered on top of each Tasker's hourly rate.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taskrabbit.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.taskrabbit.com over HTTP; 3 tools listed.
  name: TaskRabbit MCP Server
  slug: taskrabbit
modified: '2026-07-03'
name: TaskRabbit
nav: Providers
network: true
overview: 'TaskRabbit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Delivery API, Home Services Availability API, Home Services Booking API, and 2 more. Tagged areas include Gig Economy, Handyman, Home Services, Marketplace, and Delivery.


  The TaskRabbit catalog on APIs.io includes 1 Spectral governance ruleset.


  TaskRabbit''s developer surface includes authentication, documentation, engineering blog, and 6 more developer resources.'
plans:
- name: TaskRabbit Plans Pricing
  plan_count: 3
  slug: taskrabbit-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: TaskRabbit API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: taskrabbit-rules
scopes:
- name: TaskRabbit Scopes
  scope_count: 0
  slug: taskrabbit-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.54
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.5
    developer_ergonomics: 30.2
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/taskrabbit/taskrabbit-2026-09-02T162553.png
security:
- kind: authentication
  name: TaskRabbit Authentication
  slug: taskrabbit-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: TaskRabbit Domain Security
  slug: taskrabbit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: taskrabbit
tags:
- Gig Economy
- Handyman
- Home Services
- Marketplace
- Delivery
- Moving
- Partner API
- IKEA
website: https://www.taskrabbit.com
---

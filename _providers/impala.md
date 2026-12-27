---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.impala.travel/v1
  baseurl_source: declared
  description: Making and managing bookings.
  name: Impala Bookings API
  slug: impala-bookings-api
- baseURL: https://api.impala.travel/v1
  baseurl_source: declared
  description: Accessing hotel content, available rooms and rates.
  name: Impala Hotels API
  slug: impala-hotels-api
- baseURL: https://api.impala.travel/v1
  baseurl_source: declared
  description: Getting rates for future dates.
  name: Impala Rate Calendar API
  slug: impala-rate-calendar-api
artifact_total: 11
collections:
- collection_type: open
  name: Impala Hotel Booking Bookings API
  slug: open-impala-bookings-api
- collection_type: open
  name: Impala Hotel Booking Bookings Hotels API
  slug: open-impala-hotels-api
- collection_type: open
  name: Impala Hotel Booking Bookings Rate Calendar API
  slug: open-impala-rate-calendar-api
common:
- group: auth
  href: https://artifacts.apis.io/impala/security/impala-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/impala-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://impala.travel
- group: other
  href: https://artifacts.apis.io/impala/capabilities/impala-capability-edges.yml
  title: Impala Business Capability Map
  type: CapabilityMap
  url: capabilities/impala-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/impala/overlays/impala-hotels-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/impala-hotels-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/impala/authentication/impala-authentication.yml
  title: ''
  type: Authentication
  url: authentication/impala-authentication.yml
- group: build
  href: https://artifacts.apis.io/impala/packages/impala-packages.yml
  title: ''
  type: Packages
  url: packages/impala-packages.yml
- group: build
  href: https://artifacts.apis.io/impala/packages/impala-packages.yml
  title: ''
  type: SDKs
  url: packages/impala-packages.yml
- group: agent
  href: https://artifacts.apis.io/impala/mcp/impala-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/impala-mcp.yml
- group: agent
  href: https://artifacts.apis.io/impala/llms/impala-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/impala-llms.txt
- group: design
  href: https://artifacts.apis.io/impala/conventions/impala-conventions.yml
  title: ''
  type: Conventions
  url: conventions/impala-conventions.yml
- group: design
  href: https://artifacts.apis.io/impala/errors/impala-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/impala-problem-types.yml
- group: design
  href: https://artifacts.apis.io/impala/lifecycle/impala-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/impala-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/impala/conformance/impala-conformance.yml
  title: ''
  type: Conformance
  url: conformance/impala-conformance.yml
- group: design
  href: https://artifacts.apis.io/impala/data-model/impala-data-model.yml
  title: ''
  type: DataModel
  url: data-model/impala-data-model.yml
- group: start
  href: https://artifacts.apis.io/impala/sandbox/impala-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/impala-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/impala/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetImpala
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/getimpala/impala-hotel-booking-api/documentation/fdkbiih/impala-hotel-booking-api
created: '2026-07-17'
description: 'Impala built a single, standardized REST API for the hotel industry — one integration to search availability, read rate plans, and create, amend, and cancel bookings across many property management systems (PMS), so any app could sell hotel rooms and earn commission per booking. Founded in London in 2016 and backed by Speedinvest, Lakestar, and Kima Ventures, Impala shipped a sandbox (with a demo hotel, "The Charleston"), a Postman collection, and PHP/JavaScript wrappers. The company is now defunct: getimpala.com / impala.travel and the API and docs hosts no longer resolve, and the primary domain is held by an unrelated party. This profile preserves the historical OpenAPI (apis.guru impala.travel:hotels 1.003) and pipeline-derived artifacts for the record.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/impala.png
layout: provider
modified: '2026-09-16'
name: Impala
nav: Providers
network: true
overview: 'Impala publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Bookings API, Hotels API, and Rate Calendar API. Tagged areas include Company, Hotels, Travel, Booking, and Hospitality.


  The Impala catalog on APIs.io includes 1 Spectral governance ruleset.


  Impala''s developer surface includes authentication, sandbox, and 16 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Impala API Rules
  rule_count: 70
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 8
  slug: impala-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/impala/impala-2026-07-25T222147.png
security:
- kind: authentication
  name: Impala Authentication
  slug: impala-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Impala Domain Security
  slug: impala-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Retrieve, amend, or cancel a booking
  slug: impala-manage-booking
  url: https://artifacts.apis.io/impala/skills/impala-manage-booking.md
- name: Search hotels and create a booking
  slug: impala-search-and-book
  url: https://artifacts.apis.io/impala/skills/impala-search-and-book.md
slug: impala
tags:
- Company
- Hotels
- Travel
- Booking
- Hospitality
- Payments
- Defunct
website: https://impala.travel
---

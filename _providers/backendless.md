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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Backendless Agentic Access
  operation_count: 26
  slug: backendless-agentic-access
  summary_line: 26 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.backendless.com/{app-id}/{rest-api-key}/data
  baseurl_source: declared
  description: Server-side key/value cache.
  name: Backendless Cache API
  slug: backendless-cache-api
- baseURL: https://api.backendless.com/{app-id}/{rest-api-key}/data
  baseurl_source: declared
  description: Invocation of custom serverless API services.
  name: Backendless CloudCode API
  slug: backendless-cloudcode-api
- baseURL: https://api.backendless.com/{app-id}/{rest-api-key}/data
  baseurl_source: declared
  description: Thread-safe atomic counters.
  name: Backendless Counters API
  slug: backendless-counters-api
- baseURL: https://api.backendless.com/{app-id}/{rest-api-key}/data
  baseurl_source: declared
  description: CRUD and search over schema-backed database tables.
  name: Backendless Data API
  slug: backendless-data-api
- baseURL: https://api.backendless.com/{app-id}/{rest-api-key}/data
  baseurl_source: declared
  description: File and directory storage operations.
  name: Backendless Files API
  slug: backendless-files-api
- baseURL: https://api.backendless.com/{app-id}/{rest-api-key}/data
  baseurl_source: declared
  description: Geolocation point management and proximity search.
  name: Backendless Geo API
  slug: backendless-geo-api
- baseURL: https://api.backendless.com/{app-id}/{rest-api-key}/data
  baseurl_source: declared
  description: Publish-subscribe messaging, push notifications, and email.
  name: Backendless Messaging API
  slug: backendless-messaging-api
- baseURL: https://api.backendless.com/{app-id}/{rest-api-key}/data
  baseurl_source: declared
  description: User registration, authentication, and session management.
  name: Backendless Users API
  slug: backendless-users-api
artifact_total: 24
collections:
- collection_type: open
  name: Backendless REST Cache API
  slug: open-backendless-cache-api
- collection_type: open
  name: Backendless REST Cache CloudCode API
  slug: open-backendless-cloudcode-api
- collection_type: open
  name: Backendless REST Cache Counters API
  slug: open-backendless-counters-api
- collection_type: open
  name: Backendless REST Cache Data API
  slug: open-backendless-data-api
- collection_type: open
  name: Backendless REST Cache Files API
  slug: open-backendless-files-api
- collection_type: open
  name: Backendless REST Cache Geo API
  slug: open-backendless-geo-api
- collection_type: open
  name: Backendless REST Cache Messaging API
  slug: open-backendless-messaging-api
- collection_type: open
  name: Backendless REST Cache Users API
  slug: open-backendless-users-api
- collection_type: open
  name: Backendless REST API
  slug: open-backendless
common:
- group: agent
  href: https://artifacts.apis.io/backendless/agentic-access/backendless-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/backendless-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/backendless/security/backendless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backendless-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/backendless/authentication/backendless-authentication.yml
  title: ''
  type: Authentication
  url: authentication/backendless-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Backendless
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/backendless
- group: company
  title: ''
  type: Website
  url: https://backendless.com
- group: docs
  title: ''
  type: Documentation
  url: https://backendless.com/docs/rest/
- group: commercial
  href: https://artifacts.apis.io/backendless/plans/backendless-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/backendless-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/backendless/rate-limits/backendless-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/backendless-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/backendless/finops/backendless-finops.yml
  title: ''
  type: FinOps
  url: finops/backendless-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://backendless.com/feed/
created: '2026-06-20'
description: Backendless is a visual app development and backend-as-a-service (BaaS) platform that exposes a full set of REST APIs for data persistence, user management, file storage, publish-subscribe messaging, push notifications, geolocation, caching, and atomic counters, plus serverless Cloud Code (custom API services and timers). Requests are authenticated with an application id and REST API key carried in the URL path and a user-token header for authenticated sessions.
finops:
- has_sources: true
  method: generated
  name: Backendless Finops
  primary_unit: ''
  service_category: Developer Tools and Platforms
  slug: backendless-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/backendless.png
layout: provider
modified: '2026-06-20'
name: Backendless
nav: Providers
network: true
overview: 'Backendless publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Cache API, CloudCode API, Counters API, and 5 more. Tagged areas include Backend-as-a-Service, Visual Development, Low-Code, Database, and Real-Time.


  The Backendless catalog on APIs.io includes 1 Spectral governance ruleset.


  Backendless'' developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Backendless Plans Pricing
  plan_count: 4
  slug: backendless-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 6
  name: Backendless Rate Limits
  slug: backendless-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Backendless API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 3
  slug: backendless-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 30.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.71
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.9
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 29.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/backendless/backendless-2026-06-20T172920.png
security:
- kind: authentication
  name: Backendless Authentication
  slug: backendless-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Backendless Domain Security
  slug: backendless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: backendless
tags:
- Backend-as-a-Service
- Visual Development
- Low-Code
- Database
- Real-Time
website: https://backendless.com
---

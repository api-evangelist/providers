---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: CRUD operations for collection records including list, view, create, update, delete, and batch operations. Supports filtering, sorting, pagination, relation expansion, field selection, and multipart f
  name: PocketBase Records API
  slug: records-api
- description: Authentication endpoints supporting password-based login, OAuth2 providers, one-time passwords, token refresh, email verification, password reset, email change confirmation, and superuser impersonatio
  name: PocketBase Authentication API
  slug: authentication-api
- description: Server-Sent Events (SSE) based real-time subscriptions for create, update, and delete record events across individual records or entire collections. Connections auto-disconnect after 5 minutes of inac
  name: PocketBase Realtime API
  slug: realtime-api
- description: File download, thumbnail generation, and protected file token generation. File uploads are handled through the Records API using multipart form data. Supports on-the-fly image resizing and forced down
  name: PocketBase Files API
  slug: files-api
- description: Superuser-only endpoints for listing and updating application settings, testing S3 storage connectivity, sending test emails, generating Apple OAuth2 client secrets, and configuring rate-limiting rule
  name: PocketBase Settings API
  slug: settings-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/pocketbase/security/pocketbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pocketbase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pocketbase.io
- group: docs
  title: ''
  type: Documentation
  url: https://pocketbase.io/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/pocketbase
- group: company
  title: ''
  type: Blog
  url: https://github.com/pocketbase/pocketbase/releases
- group: commercial
  title: ''
  type: Pricing
  url: https://pocketbase.io/faq/
- group: other
  title: ''
  type: X
  url: https://x.com/pocketbase
- group: commercial
  href: https://artifacts.apis.io/pocketbase/plans/pocketbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pocketbase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pocketbase/rate-limits/pocketbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pocketbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pocketbase/finops/pocketbase-finops.yml
  title: ''
  type: FinOps
  url: finops/pocketbase-finops.yml
- group: company
  href: https://artifacts.apis.io/pocketbase/blogs/blogs.json
  title: ''
  type: BlogFeed
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/pocketbase/json-ld/pocketbase-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/pocketbase-context.jsonld
created: '2026-06-12'
description: PocketBase is an open-source backend-as-a-service delivered as a single executable, providing a REST API for managing collections, records, authentication, file uploads, real-time subscriptions via Server-Sent Events, and admin management through a built-in dashboard. It embeds SQLite for persistent storage and supports OAuth2, OTP, and password-based authentication out of the box. Developers can extend PocketBase with custom business logic using Go or JavaScript hooks and event handlers. Official SDKs for JavaScript and Dart make client integration straightforward across web, mobile, and desktop platforms.
finops:
- has_sources: false
  method: generated
  name: PocketBase Finops
  primary_unit: ''
  service_category: ''
  slug: pocketbase-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pocketbase.png
jsonld:
- class_count: 10
  name: Pocketbase Context
  property_count: 11
  slug: pocketbase-context
layout: provider
modified: '2026-06-12'
name: PocketBase
nav: Providers
network: true
overview: 'PocketBase is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Backend-as-a-Service, Open Source, SQLite, Real-Time, and Authentication.


  The PocketBase catalog on APIs.io includes 1 JSON-LD context.


  PocketBase''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: PocketBase Plans Pricing
  plan_count: 1
  slug: pocketbase-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 4
  name: PocketBase Rate Limits
  slug: pocketbase-rate-limits
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 17.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.71
  coverage:
    artifact_dirs: 10
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pocketbase/pocketbase-2026-06-20T191826.png
security:
- kind: domain-security
  name: PocketBase Domain Security
  slug: pocketbase-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pocketbase
tags:
- Backend-as-a-Service
- Open Source
- SQLite
- Real-Time
- Authentication
- File Storage
- REST API
- Self-Hosted
- Go
website: https://pocketbase.io
---

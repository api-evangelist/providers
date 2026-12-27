---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    pagination_ratio: na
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Triplit Agentic Access
  operation_count: 18
  slug: triplit-agentic-access
  summary_line: 18 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: RESTful HTTP API for interacting with a Triplit sync server, supporting fetch, insert, bulk-insert, update, delete, delete-all, and healthcheck operations. Authenticated via JWT Bearer tokens (Service
  name: Triplit HTTP API
  slug: http-api
- description: 'TypeScript/JavaScript client library for interacting with Triplit databases locally and remotely. Provides query subscriptions, optimistic updates, offline support, and real-time sync via WebSockets. '
  name: Triplit Client SDK
  slug: client-sdk
- description: Command-line interface tool for scaffolding Triplit projects, running the local full-stack development environment, managing schemas and migrations, and deploying to Triplit Cloud. Installable via npm
  name: Triplit CLI
  slug: cli
- baseURL: https://<project-id>.triplit.io
  baseurl_source: declared
  description: Low-level replication and change management endpoints
  name: Triplit Advanced API
  slug: triplit-advanced-api
- baseURL: https://<project-id>.triplit.io
  baseurl_source: declared
  description: Authentication and token management
  name: Triplit Auth API
  slug: triplit-auth-api
- baseURL: https://<project-id>.triplit.io
  baseurl_source: declared
  description: CRUD operations on collection entities
  name: Triplit Data API
  slug: triplit-data-api
- baseURL: https://<project-id>.triplit.io
  baseurl_source: declared
  description: Database schema management
  name: Triplit Schema API
  slug: triplit-schema-api
- baseURL: https://<project-id>.triplit.io
  baseurl_source: declared
  description: Server health, version, and administrative endpoints
  name: Triplit System API
  slug: triplit-system-api
- baseURL: https://<project-id>.triplit.io
  baseurl_source: declared
  description: Webhook configuration management
  name: Triplit Webhooks API
  slug: triplit-webhooks-api
artifact_total: 32
collections:
- collection_type: open
  name: Triplit HTTP Advanced API
  slug: open-triplit-advanced-api
- collection_type: open
  name: Triplit HTTP Advanced Auth API
  slug: open-triplit-auth-api
- collection_type: open
  name: Triplit HTTP Advanced Data API
  slug: open-triplit-data-api
- collection_type: open
  name: Triplit HTTP Advanced Schema API
  slug: open-triplit-schema-api
- collection_type: open
  name: Triplit HTTP Advanced System API
  slug: open-triplit-system-api
- collection_type: open
  name: Triplit HTTP Advanced Webhooks API
  slug: open-triplit-webhooks-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/aspen-cloud/triplit/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/aspen-cloud/triplit/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/aspen-cloud/triplit/blob/main/CONTRIBUTING.md
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/aspen-cloud/triplit/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/triplit/agentic-access/triplit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/triplit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/triplit/security/triplit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triplit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/triplit/authentication/triplit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/triplit-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.triplit.dev
- group: docs
  title: ''
  type: Documentation
  url: https://www.triplit.dev/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aspen-cloud
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/aspen-cloud/triplit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/triplitdev
- group: company
  title: ''
  type: Blog
  url: https://www.triplit.dev/blog
- group: other
  title: ''
  type: X
  url: https://x.com/triplit_dev
- group: commercial
  href: https://artifacts.apis.io/triplit/plans/triplit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/triplit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/triplit/rate-limits/triplit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/triplit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/triplit/finops/triplit-finops.yml
  title: ''
  type: FinOps
  url: finops/triplit-finops.yml
created: '2026-06-12'
description: Triplit is an open-source full-stack database that syncs data between server and browser in real-time, combining a client-side store with a server sync engine and schema-defined collections. It offers a TypeScript-first SDK for building real-time, collaborative, and offline-capable web applications, supporting frameworks like React, Svelte, Vue, Solid, Angular, and Vue. Triplit provides an HTTP REST API and WebSocket-based sync protocol secured with JWT authentication, along with a CLI for scaffolding and managing projects. Developers can self-host Triplit on their own infrastructure or deploy via Triplit Cloud.
examples:
- key_count: 3
  name: Triplit Bulk Insert Example
  slug: triplit-bulk-insert-example
- key_count: 3
  name: Triplit Delete Example
  slug: triplit-delete-example
- key_count: 3
  name: Triplit Fetch Example
  slug: triplit-fetch-example
- key_count: 3
  name: Triplit Insert Example
  slug: triplit-insert-example
- key_count: 3
  name: Triplit Update Example
  slug: triplit-update-example
finops:
- has_sources: true
  method: generated
  name: Triplit Finops
  primary_unit: ''
  service_category: Database
  slug: triplit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/triplit.png
json_schemas:
- name: Triplit Collection Query
  property_count: 6
  slug: triplit-collection-query
- name: Triplit Entity
  property_count: 1
  slug: triplit-entity
- name: Triplit Error Response
  property_count: 3
  slug: triplit-error
- name: Triplit Schema Response
  property_count: 2
  slug: triplit-schema-response
jsonld:
- class_count: 9
  name: Triplit Context
  property_count: 23
  slug: triplit-context
layout: provider
modified: '2026-06-12'
name: Triplit
nav: Providers
network: true
overview: 'Triplit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Advanced API, Auth API, Data API, and 6 more. Tagged areas include Database, Real-Time, Sync, Local-First, and Developer Tools.


  The Triplit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Triplit''s developer surface includes authentication, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Triplit Plans Pricing
  plan_count: 1
  slug: triplit-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Triplit Rate Limits
  slug: triplit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Triplit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: triplit-jsonschema-spectral-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: base
      contribution: 1.97
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.13
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 63.8
    developer_ergonomics: 17.4
    discoverability: 57.1
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 50.0
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/triplit/triplit-2026-10-11T194121.png
security:
- kind: authentication
  name: Triplit Authentication
  slug: triplit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Triplit Domain Security
  slug: triplit-domain-security
  summary_line: TLSv1.3
slug: triplit
tags:
- Database
- Real-Time
- Sync
- Local-First
- Developer Tools
- TypeScript
- Open Source
website: https://www.triplit.dev
---

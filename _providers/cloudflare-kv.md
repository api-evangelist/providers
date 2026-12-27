---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Cloudflare KV Agentic Access
  operation_count: 14
  slug: cloudflare-kv-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.cloudflare.com/client/v4
  baseurl_source: declared
  description: The Workers KV Namespace API from Cloudflare KV — 8 operation(s) for workers kv namespace.
  name: Cloudflare KV Workers KV Namespace API
  slug: cloudflare-kv-workers-kv-namespace-api
artifact_total: 37
collections:
- collection_type: open
  name: Cloudflare Workers KV Workers KV Namespace API
  slug: open-cloudflare-kv-workers-kv-namespace-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cloudflare/api-schemas/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/cloudflare/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cloudflare/.github/blob/master/CONTRIBUTING.md
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/cloudflare/api-schemas/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/cloudflare-kv/agentic-access/cloudflare-kv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudflare-kv-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-kv/security/cloudflare-kv-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudflare-kv-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-kv/security/cloudflare-kv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudflare-kv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudflare.com/products/kv/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cloudflare.com/kv/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cloudflare.com/kv/get-started/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/cloudflare
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cloudflare/api-schemas
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/cloudflare/api-schemas/main/openapi.yaml
- group: build
  title: ''
  type: SDKTypeScript
  url: https://github.com/cloudflare/cloudflare-typescript
- group: build
  title: ''
  type: SDKPython
  url: https://github.com/cloudflare/cloudflare-python
- group: build
  title: ''
  type: SDKGo
  url: https://github.com/cloudflare/cloudflare-go
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudflare/
- group: company
  title: ''
  type: Blog
  url: https://blog.cloudflare.com/
- group: company
  title: ''
  type: DeveloperBlog
  url: https://blog.cloudflare.com/tag/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.cloudflare.com/kv/platform/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cloudflarestatus.com/
- group: other
  title: ''
  type: X
  url: https://x.com/Cloudflare
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developers.cloudflare.com/kv/platform/release-notes/
- group: other
  title: ''
  type: Limits
  url: https://developers.cloudflare.com/kv/platform/limits/
- group: commercial
  href: https://artifacts.apis.io/cloudflare-kv/plans/cloudflare-kv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudflare-kv-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudflare-kv/rate-limits/cloudflare-kv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudflare-kv-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudflare-kv/finops/cloudflare-kv-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudflare-kv-finops.yml
created: 2026-06-13
description: Cloudflare Workers KV is a globally distributed key-value store that allows developers to store and retrieve data at low latency from Cloudflare's edge network. It provides a REST API for reading, writing, deleting, and listing key-value pairs across namespaces, making it ideal for caching, configuration management, session storage, API authorization, and dynamic routing. KV supports eventual consistency across Cloudflare's global network with read latencies under 5ms, and is accessible both via Workers bindings and external REST API calls.
finops:
- has_sources: false
  method: generated
  name: Cloudflare KV Finops
  primary_unit: ''
  service_category: ''
  slug: cloudflare-kv-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudflare-kv.png
json_schemas:
- name: Any
  property_count: 0
  slug: workers-kv_any
- name: Api Response Collection
  property_count: 1
  slug: workers-kv_api-response-collection
- name: Api Response Common Failure
  property_count: 4
  slug: workers-kv_api-response-common-failure
- name: Api Response Common No Result
  property_count: 1
  slug: workers-kv_api-response-common-no-result
- name: Api Response Common
  property_count: 3
  slug: workers-kv_api-response-common
- name: Bulk Get Result With Metadata
  property_count: 1
  slug: workers-kv_bulk-get-result-with-metadata
- name: Bulk Get Result
  property_count: 1
  slug: workers-kv_bulk-get-result
- name: Bulk Result
  property_count: 2
  slug: workers-kv_bulk-result
- name: Bulk Delete
  property_count: 0
  slug: workers-kv_bulk_delete
- name: Bulk Write
  property_count: 0
  slug: workers-kv_bulk_write
- name: Create Rename Namespace Body
  property_count: 1
  slug: workers-kv_create_rename_namespace_body
- name: Cursor
  property_count: 0
  slug: workers-kv_cursor
- name: Cursor Result Info
  property_count: 2
  slug: workers-kv_cursor_result_info
- name: Expiration
  property_count: 0
  slug: workers-kv_expiration
- name: Expiration Ttl
  property_count: 0
  slug: workers-kv_expiration_ttl
- name: Identifier
  property_count: 0
  slug: workers-kv_identifier
- name: Key
  property_count: 3
  slug: workers-kv_key
- name: Key Name
  property_count: 0
  slug: workers-kv_key_name
- name: Key Name Bulk
  property_count: 0
  slug: workers-kv_key_name_bulk
- name: List Metadata
  property_count: 0
  slug: workers-kv_list_metadata
- name: Messages
  property_count: 0
  slug: workers-kv_messages
- name: Metadata
  property_count: 0
  slug: workers-kv_metadata
- name: Namespace
  property_count: 3
  slug: workers-kv_namespace
- name: Namespace Identifier
  property_count: 0
  slug: workers-kv_namespace_identifier
- name: Namespace Title
  property_count: 0
  slug: workers-kv_namespace_title
- name: Result Info
  property_count: 4
  slug: workers-kv_result_info
- name: Value
  property_count: 0
  slug: workers-kv_value
jsonld:
- class_count: 0
  name: Cloudflare Kv Context
  property_count: 23
  slug: cloudflare-kv-context
layout: provider
modified: '2026-06-13'
name: Cloudflare KV
nav: Providers
network: true
overview: 'Cloudflare KV publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Workers KV Namespace API. Tagged areas include Key-Value Store, Edge Computing, Cloudflare Workers, Distributed Storage, and Global Database.


  The Cloudflare KV catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cloudflare KV''s developer surface includes documentation, getting-started guide, engineering blog, pricing, release notes, and 22 more developer resources.'
plans:
- name: Cloudflare KV Plans Pricing
  plan_count: 2
  slug: cloudflare-kv-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 21
  name: Cloudflare KV Rate Limits
  slug: cloudflare-kv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cloudflare KV — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cloudflare-kv-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    - against: base
      contribution: 0.28
      facet: open_source
      score: 40.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.7
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 59.9
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 40.0
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudflare-kv/cloudflare-kv-2026-06-20T174555.png
security:
- kind: domain-security
  name: Cloudflare KV Domain Security
  slug: cloudflare-kv-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cloudflare KV Vulnerability Disclosure
  slug: cloudflare-kv-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: cloudflare-kv
tags:
- Key-Value Store
- Edge Computing
- Cloudflare Workers
- Distributed Storage
- Global Database
- Cache
- Configuration Management
website: https://www.cloudflare.com/products/kv/
---

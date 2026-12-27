---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: iconik Agentic Access
  operation_count: 26
  slug: iconik-agentic-access
  summary_line: 26 operations · 12 acting
api_count: 1
apis:
- baseURL: https://app.iconik.io/API/assets/v1
  baseurl_source: declared
  description: Core media asset containers.
  name: iconik Assets API
  slug: iconik-assets-api
- baseURL: https://app.iconik.io/API/assets/v1
  baseurl_source: declared
  description: Folder-like grouping of assets and sub-collections.
  name: iconik Collections API
  slug: iconik-collections-api
- baseURL: https://app.iconik.io/API/assets/v1
  baseurl_source: declared
  description: Files, proxies, formats, and storages attached to assets.
  name: iconik Files API
  slug: iconik-files-api
- baseURL: https://app.iconik.io/API/assets/v1
  baseurl_source: declared
  description: Asynchronous job tracking and orchestration.
  name: iconik Jobs API
  slug: iconik-jobs-api
- baseURL: https://app.iconik.io/API/assets/v1
  baseurl_source: declared
  description: Custom metadata fields, views, and values.
  name: iconik Metadata API
  slug: iconik-metadata-api
- baseURL: https://app.iconik.io/API/assets/v1
  baseurl_source: declared
  description: Full-text and metadata search across the catalog.
  name: iconik Search API
  slug: iconik-search-api
artifact_total: 21
collections:
- collection_type: open
  name: iconik Assets API
  slug: open-iconik-assets-api
- collection_type: open
  name: iconik Assets Collections API
  slug: open-iconik-collections-api
- collection_type: open
  name: iconik Assets Files API
  slug: open-iconik-files-api
- collection_type: open
  name: iconik Assets Jobs API
  slug: open-iconik-jobs-api
- collection_type: open
  name: iconik Assets Metadata API
  slug: open-iconik-metadata-api
- collection_type: open
  name: iconik Assets Search API
  slug: open-iconik-search-api
- collection_type: open
  name: iconik API
  slug: open-iconik
common:
- group: company
  title: ''
  type: Blog
  url: https://www.iconik.io/blog
- group: other
  href: https://artifacts.apis.io/iconik/capabilities/iconik-capability-edges.yml
  title: iconik Business Capability Map
  type: CapabilityMap
  url: capabilities/iconik-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/iconik/agentic-access/iconik-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/iconik-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/iconik/security/iconik-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/iconik-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/iconik/security/iconik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iconik-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/iconik/authentication/iconik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iconik-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/iconik-io
- group: company
  title: ''
  type: Website
  url: https://www.iconik.io
- group: docs
  title: ''
  type: Documentation
  url: https://app.iconik.io/docs/
- group: commercial
  href: https://artifacts.apis.io/iconik/plans/iconik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iconik-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/iconik/rate-limits/iconik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iconik-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/iconik/finops/iconik-finops.yml
  title: ''
  type: FinOps
  url: finops/iconik-finops.yml
- group: other
  href: https://artifacts.apis.io/iconik/compliance/iconik-compliance.yml
  title: ''
  type: Attestations
  url: compliance/iconik-compliance.yml
created: '2026-07-05'
description: 'iconik is a hybrid cloud media asset management (MAM) platform for video and media teams, letting organizations ingest, organize, search, collaborate on, and distribute media across cloud and on-premise storage without vendor lock-in. iconik is API-first: nearly everything in the product is exposed through a set of versioned REST microservice APIs - Assets, Collections, Metadata, Search, Files, and Jobs - so integrators can automate ingest, enrich metadata, drive search and discovery, manage files and formats across connected storages, and orchestrate asynchronous work. The API is authenticated with an application ID and an auth token generated by an administrator in the web UI, and event notifications are delivered as HTTP webhooks.'
finops:
- has_sources: true
  method: generated
  name: iconik Finops
  primary_unit: ''
  service_category: Media and Content Management
  slug: iconik-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iconik.png
layout: provider
modified: '2026-10-06'
name: iconik
nav: Providers
network: true
overview: 'iconik publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Assets API, Collections API, Files API, and 3 more. Tagged areas include Media Asset Management, MAM, Video, Media, and Cloud Storage.


  The iconik catalog on APIs.io includes 1 Spectral governance ruleset.


  iconik''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: iconik Plans Pricing
  plan_count: 3
  slug: iconik-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: iconik Rate Limits
  slug: iconik-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: iconik API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: iconik-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.96
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 56.1
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 33.0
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
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/iconik/iconik-2026-07-25T222037.png
security:
- kind: authentication
  name: iconik Authentication
  slug: iconik-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: iconik Domain Security
  slug: iconik-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: iconik Trust Center
  slug: iconik-trust-center
  summary_line: SOC 2
slug: iconik
tags:
- Media Asset Management
- MAM
- Video
- Media
- Cloud Storage
- Metadata
- Search
- Assets
website: https://www.iconik.io
---

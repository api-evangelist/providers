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
  - '{''url'': ''https://hathora.dev/'', ''status'': 301, ''note'': ''declared website redirects to https://gamefabric.com/ — a different registrable domain (hathora.dev -> gamefabric.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    consent_identity: signal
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 2
  name: Hathora Agentic Access
  operation_count: 36
  slug: hathora-agentic-access
  summary_line: 36 operations · 17 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.hathora.dev
  baseurl_source: declared
  description: Create and manage your organization's applications.
  name: Hathora AppsV2 API
  slug: hathora-appsv2-api
- baseURL: https://api.hathora.dev
  baseurl_source: declared
  description: Player authentication - issue short-lived player tokens.
  name: Hathora AuthV1 API
  slug: hathora-authv1-api
- baseURL: https://api.hathora.dev
  baseurl_source: declared
  description: Account balance, invoices, payment method, and Stripe portal.
  name: Hathora BillingV1 API
  slug: hathora-billingv1-api
- baseURL: https://api.hathora.dev
  baseurl_source: declared
  description: Upload and manage game server build artifacts.
  name: Hathora BuildsV3 API
  slug: hathora-buildsv3-api
- baseURL: https://api.hathora.dev
  baseurl_source: declared
  description: Versioned runtime configuration for a build.
  name: Hathora DeploymentsV3 API
  slug: hathora-deploymentsv3-api
- baseURL: https://api.hathora.dev
  baseurl_source: declared
  description: Region ping endpoints for latency-based routing.
  name: Hathora DiscoveryV2 API
  slug: hathora-discoveryv2-api
- baseURL: https://api.hathora.dev
  baseurl_source: declared
  description: Stream and download logs for processes.
  name: Hathora LogsV1 API
  slug: hathora-logsv1-api
- baseURL: https://api.hathora.dev
  baseurl_source: declared
  description: Launch, inspect, and stop running game server processes.
  name: Hathora ProcessesV3 API
  slug: hathora-processesv3-api
- baseURL: https://api.hathora.dev
  baseurl_source: declared
  description: Create, inspect, and destroy rooms and get connection info.
  name: Hathora RoomsV2 API
  slug: hathora-roomsv2-api
- baseURL: https://api.hathora.dev
  baseurl_source: declared
  description: Create, list, and revoke organization API tokens.
  name: Hathora TokensV1 API
  slug: hathora-tokensv1-api
- baseURL: https://api.hathora.dev
  baseurl_source: declared
  description: Read CPU, memory, egress, and connection metrics for a process.
  name: Hathora Metrics V1 API
  slug: hathora-metrics-v1-api
artifact_total: 30
collections:
- collection_type: open
  name: Hathora Cloud AppsV2 API
  slug: open-hathora-appsv2-api
- collection_type: open
  name: Hathora Cloud AppsV2 AuthV1 API
  slug: open-hathora-authv1-api
- collection_type: open
  name: Hathora Cloud AppsV2 BillingV1 API
  slug: open-hathora-billingv1-api
- collection_type: open
  name: Hathora Cloud AppsV2 BuildsV3 API
  slug: open-hathora-buildsv3-api
- collection_type: open
  name: Hathora Cloud AppsV2 DeploymentsV3 API
  slug: open-hathora-deploymentsv3-api
- collection_type: open
  name: Hathora Cloud AppsV2 DiscoveryV2 API
  slug: open-hathora-discoveryv2-api
- collection_type: open
  name: Hathora Cloud AppsV2 LogsV1 API
  slug: open-hathora-logsv1-api
- collection_type: open
  name: Hathora Cloud AppsV2 MetricsV1 API
  slug: open-hathora-metricsv1-api
- collection_type: open
  name: Hathora Cloud AppsV2 ProcessesV3 API
  slug: open-hathora-processesv3-api
- collection_type: open
  name: Hathora Cloud AppsV2 RoomsV2 API
  slug: open-hathora-roomsv2-api
- collection_type: open
  name: Hathora Cloud AppsV2 TokensV1 API
  slug: open-hathora-tokensv1-api
- collection_type: open
  name: Hathora Cloud API
  slug: open-hathora
common:
- group: other
  href: https://artifacts.apis.io/hathora/capabilities/hathora-capability-edges.yml
  title: Hathora Business Capability Map
  type: CapabilityMap
  url: capabilities/hathora-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hathora/agentic-access/hathora-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hathora-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hathora/security/hathora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hathora-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hathora/authentication/hathora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hathora-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hathora
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hathora
- group: company
  title: ''
  type: Website
  url: https://hathora.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://hathora.dev/docs
- group: commercial
  href: https://artifacts.apis.io/hathora/plans/hathora-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hathora-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hathora/rate-limits/hathora-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hathora-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hathora/finops/hathora-finops.yml
  title: ''
  type: FinOps
  url: finops/hathora-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://gamefabric.com/blog
created: '2026-07-01'
description: Hathora provides on-demand, globally distributed dedicated compute for multiplayer games. Hathora Cloud spins game server processes up and down across regions in response to player demand, exposing a REST API to manage applications, builds, deployments, processes, rooms, discovery/ping, logs, metrics, billing, and organization tokens, plus a player-authentication surface that issues short-lived player tokens.
finops:
- has_sources: true
  method: generated
  name: Hathora Finops
  primary_unit: ''
  service_category: Compute
  slug: hathora-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hathora.png
layout: provider
modified: '2026-07-01'
name: Hathora
nav: Providers
network: true
overview: 'Hathora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including AppsV2 API, AuthV1 API, BillingV1 API, and 8 more. Tagged areas include Game Servers, Multiplayer, Compute, Hosting, and Orchestration.


  The Hathora catalog on APIs.io includes 1 Spectral governance ruleset.


  Hathora''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Hathora Plans Pricing
  plan_count: 3
  slug: hathora-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Hathora Rate Limits
  slug: hathora-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Hathora API Rules
  rule_count: 62
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 4
  slug: hathora-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.04
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.0
    developer_ergonomics: 15.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 24.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hathora/hathora-2026-07-25T220753.png
security:
- kind: authentication
  name: Hathora Authentication
  slug: hathora-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hathora Domain Security
  slug: hathora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hathora
tags:
- Game Servers
- Multiplayer
- Compute
- Hosting
- Orchestration
website: https://hathora.dev/
---

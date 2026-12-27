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
- acting_count: 9
  human_in_the_loop: 1
  name: frp Agentic Access
  operation_count: 28
  slug: frp-agentic-access
  summary_line: 28 operations · 9 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: http://localhost:7500
  baseurl_source: declared
  description: Connected client inventory
  name: frp Clients API
  slug: frp-clients-api
- baseURL: http://localhost:7500
  baseurl_source: declared
  description: Read and replace the in-memory frpc configuration
  name: frp Configuration API
  slug: frp-configuration-api
- baseURL: http://localhost:7500
  baseurl_source: declared
  description: Liveness probe
  name: frp Health API
  slug: frp-health-api
- baseURL: http://localhost:7500
  baseurl_source: declared
  description: Reload and stop the running frpc process
  name: frp Lifecycle API
  slug: frp-lifecycle-api
- baseURL: http://localhost:7500
  baseurl_source: declared
  description: Prometheus metrics endpoint
  name: frp Metrics API
  slug: frp-metrics-api
- baseURL: http://localhost:7500
  baseurl_source: declared
  description: Active proxy inventory and traffic stats
  name: frp Proxies API
  slug: frp-proxies-api
- baseURL: http://localhost:7500
  baseurl_source: declared
  description: Server runtime information
  name: frp Server API
  slug: frp-server-api
- baseURL: http://localhost:7500
  baseurl_source: declared
  description: Runtime status of proxies and visitors
  name: frp Status API
  slug: frp-status-api
- baseURL: http://localhost:7500
  baseurl_source: declared
  description: Persistent configuration store for proxies and visitors
  name: frp Store API
  slug: frp-store-api
artifact_total: 27
collections:
- collection_type: open
  name: frp Client Admin API
  slug: open-frp-client-admin-api
- collection_type: open
  name: frp Client Admin Clients API
  slug: open-frp-clients-api
- collection_type: open
  name: frp Client Admin Clients Configuration API
  slug: open-frp-configuration-api
- collection_type: open
  name: frp Client Admin Clients Health API
  slug: open-frp-health-api
- collection_type: open
  name: frp Client Admin Clients Lifecycle API
  slug: open-frp-lifecycle-api
- collection_type: open
  name: frp Client Admin Clients Metrics API
  slug: open-frp-metrics-api
- collection_type: open
  name: frp Client Admin Clients Proxies API
  slug: open-frp-proxies-api
- collection_type: open
  name: frp Server Admin API
  slug: open-frp-server-admin-api
- collection_type: open
  name: frp Client Admin Clients Server API
  slug: open-frp-server-api
- collection_type: open
  name: frp Client Admin Clients Status API
  slug: open-frp-status-api
- collection_type: open
  name: frp Client Admin Clients Store API
  slug: open-frp-store-api
common:
- group: commercial
  href: https://artifacts.apis.io/frp/plans/frp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/frp/rate-limits/frp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/frp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/frp/finops/frp-finops.yml
  title: ''
  type: FinOps
  url: finops/frp-finops.yml
- group: agent
  href: https://artifacts.apis.io/frp/agentic-access/frp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/frp/security/frp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/frp/authentication/frp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frp-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://gofrp.org/
- group: docs
  title: ''
  type: Documentation
  url: https://gofrp.org/en/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://gofrp.org/en/docs/setup/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/fatedier/frp
- group: operate
  title: ''
  type: Issues
  url: https://github.com/fatedier/frp/issues
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/fatedier/frp/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/fatedier/frp/blob/master/LICENSE
- group: commercial
  href: https://artifacts.apis.io/frp/terms/frp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/frp-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/frp/data-license/frp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/frp-data-license.yml
created: '2026-03-27'
description: frp is an open-source fast reverse proxy that exposes services running behind a NAT or firewall to the public internet. Both the server (frps) and the client (frpc) include built-in HTTP admin APIs that operators can use to inspect runtime status, manage proxies and visitors, hot-reload configuration, and scrape Prometheus metrics.
finops:
- has_sources: false
  method: generated
  name: frp Finops
  primary_unit: request
  service_category: API
  slug: frp-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/frp.png
layout: provider
modified: '2026-05-19'
name: frp
nav: Providers
network: true
overview: 'frp publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Clients API, Configuration API, Health API, and 6 more. Tagged areas include NAT Traversal, Reverse Proxy, Tunneling, and Open Source.


  The frp catalog on APIs.io includes 1 Spectral governance ruleset.


  frp''s developer surface includes authentication, documentation, getting-started guide, release notes, and 11 more developer resources.'
plans:
- name: frp Plans Pricing
  plan_count: 3
  slug: frp-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: frp Rate Limits
  slug: frp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: frp API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 7
  slug: frp-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: base
      contribution: -0.81
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.5
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 56.7
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
screenshot: https://apis.io/screenshots/frp/frp-2026-06-20T181558.png
security:
- kind: authentication
  name: frp Authentication
  slug: frp-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: frp Domain Security
  slug: frp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: frp
tags:
- NAT Traversal
- Reverse Proxy
- Tunneling
- Open Source
website: https://gofrp.org/
---

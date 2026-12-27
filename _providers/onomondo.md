---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Onomondo Agentic Access
  operation_count: 28
  slug: onomondo-agentic-access
  summary_line: 28 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.onomondo.com
  baseurl_source: declared
  description: Manage cloud connectors that forward device traffic.
  name: Onomondo Connectors API
  slug: onomondo-connectors-api
- baseURL: https://api.onomondo.com
  baseurl_source: declared
  description: Manage network allow-lists (whitelists) of MCC/MNC entries.
  name: Onomondo Network Lists API
  slug: onomondo-network-lists-api
- baseURL: https://api.onomondo.com
  baseurl_source: declared
  description: Send SMS to devices and retrieve SMS usage.
  name: Onomondo SMS API
  slug: onomondo-sms-api
- baseURL: https://api.onomondo.com
  baseurl_source: declared
  description: Search organization tags used to group SIMs.
  name: Onomondo Tags API
  slug: onomondo-tags-api
- baseURL: https://api.onomondo.com
  baseurl_source: declared
  description: Retrieve data usage for SIMs and tags.
  name: Onomondo Usage API
  slug: onomondo-usage-api
- baseURL: https://api.onomondo.com
  baseurl_source: declared
  description: Subscribe to SIM events delivered as HTTP POST callbacks.
  name: Onomondo Webhooks API
  slug: onomondo-webhooks-api
- baseURL: https://api.onomondo.com
  baseurl_source: declared
  description: Manage and inspect SIMs in your fleet.
  name: Onomondo SI Ms API
  slug: onomondo-sims-api
artifact_total: 22
collections:
- collection_type: open
  name: Onomondo Connectors API
  slug: open-onomondo-connectors-api
- collection_type: open
  name: Onomondo Connectors Network Lists API
  slug: open-onomondo-network-lists-api
- collection_type: open
  name: Onomondo Connectors SIMs API
  slug: open-onomondo-sims-api
- collection_type: open
  name: Onomondo Connectors SMS API
  slug: open-onomondo-sms-api
- collection_type: open
  name: Onomondo Connectors Tags API
  slug: open-onomondo-tags-api
- collection_type: open
  name: Onomondo Connectors Usage API
  slug: open-onomondo-usage-api
- collection_type: open
  name: Onomondo Connectors Webhooks API
  slug: open-onomondo-webhooks-api
- collection_type: open
  name: Onomondo API
  slug: open-onomondo
common:
- group: other
  href: https://artifacts.apis.io/onomondo/capabilities/onomondo-capability-edges.yml
  title: Onomondo Business Capability Map
  type: CapabilityMap
  url: capabilities/onomondo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/onomondo/agentic-access/onomondo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onomondo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/onomondo/security/onomondo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onomondo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/onomondo/authentication/onomondo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onomondo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onomondo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/onomondo
- group: company
  title: ''
  type: Website
  url: https://onomondo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.onomondo.com/
- group: commercial
  href: https://artifacts.apis.io/onomondo/plans/onomondo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onomondo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/onomondo/rate-limits/onomondo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onomondo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/onomondo/finops/onomondo-finops.yml
  title: ''
  type: FinOps
  url: finops/onomondo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://onomondo.com/blog/feed/
created: '2026-06-21'
description: Onomondo is a global IoT cellular-connectivity platform that connects devices to 680+ networks across 180+ countries using a single core network. The Onomondo API (https://api.onomondo.com) provides programmatic management of SIMs, data usage, network lists, SMS, webhooks, connectors, and tags with Bearer API-key authentication.
finops:
- has_sources: true
  method: generated
  name: Onomondo Finops
  primary_unit: ''
  service_category: IoT and Connectivity
  slug: onomondo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onomondo.png
layout: provider
modified: '2026-06-21'
name: Onomondo
nav: Providers
network: true
overview: 'Onomondo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Connectors API, Network Lists API, SMS API, and 4 more. Tagged areas include IoT, Connectivity, Cellular, SIM, and Telecommunications.


  The Onomondo catalog on APIs.io includes 1 Spectral governance ruleset.


  Onomondo''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Onomondo Plans Pricing
  plan_count: 5
  slug: onomondo-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Onomondo Rate Limits
  slug: onomondo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Onomondo API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 4
  slug: onomondo-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 20.4
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.82
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.3
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 27.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/onomondo/onomondo-2026-08-07T190606.png
security:
- kind: authentication
  name: Onomondo Authentication
  slug: onomondo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Onomondo Domain Security
  slug: onomondo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onomondo
tags:
- IoT
- Connectivity
- Cellular
- SIM
- Telecommunications
website: https://onomondo.com/
---

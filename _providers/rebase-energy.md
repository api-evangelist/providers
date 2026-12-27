---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://grid.rebase.energy/api/v1
  baseurl_source: declared
  description: The owner of an API key, and the deployed build.
  name: Rebase Energy Account API
  slug: rebase-energy-account-api
- baseURL: https://grid.rebase.energy/api/v1
  baseurl_source: declared
  description: The Data API from Rebase Energy — 3 operation(s) for data.
  name: Rebase Energy Data API
  slug: rebase-energy-data-api
- baseURL: https://grid.rebase.energy/api/v1
  baseurl_source: declared
  description: What a timeseries measures, and the metadata of each provider that publishes it.
  name: Rebase Energy Describe API
  slug: rebase-energy-describe-api
- baseURL: https://grid.rebase.energy/api/v1
  baseurl_source: declared
  description: Find an entity, and the names of the timeseries on it.
  name: Rebase Energy Discover API
  slug: rebase-energy-discover-api
- baseURL: https://grid.rebase.energy/api/v1
  baseurl_source: declared
  description: The Expectations API from Rebase Energy — 6 operation(s) for expectations.
  name: Rebase Energy Expectations API
  slug: rebase-energy-expectations-api
- baseURL: https://grid.rebase.energy/api/v1
  baseurl_source: declared
  description: The Integration API from Rebase Energy — 7 operation(s) for integration.
  name: Rebase Energy Integration API
  slug: rebase-energy-integration-api
- baseURL: https://grid.rebase.energy/api/v1
  baseurl_source: declared
  description: The Misc API from Rebase Energy — 1 operation(s) for misc.
  name: Rebase Energy Misc API
  slug: rebase-energy-misc-api
- baseURL: https://grid.rebase.energy/api/v1
  baseurl_source: declared
  description: The Model API from Rebase Energy — 12 operation(s) for model.
  name: Rebase Energy Model API
  slug: rebase-energy-model-api
- baseURL: https://grid.rebase.energy/api/v1
  baseurl_source: declared
  description: The Point API from Rebase Energy — 3 operation(s) for point.
  name: Rebase Energy Point API
  slug: rebase-energy-point-api
- baseURL: https://grid.rebase.energy/api/v1
  baseurl_source: declared
  description: The values of one timeseries from one provider, in the version selected by `as_of`.
  name: Rebase Energy Read API
  slug: rebase-energy-read-api
- baseURL: https://grid.rebase.energy/api/v1
  baseurl_source: declared
  description: The Site API from Rebase Energy — 20 operation(s) for site.
  name: Rebase Energy Site API
  slug: rebase-energy-site-api
- baseURL: https://grid.rebase.energy/api/v1
  baseurl_source: declared
  description: The Usage API from Rebase Energy — 2 operation(s) for usage.
  name: Rebase Energy Usage API
  slug: rebase-energy-usage-api
- baseURL: https://grid.rebase.energy/api/v1
  baseurl_source: declared
  description: The User API from Rebase Energy — 4 operation(s) for user.
  name: Rebase Energy User API
  slug: rebase-energy-user-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/rebase-energy/capabilities/rebase-energy-capability-edges.yml
  title: Rebase Energy Business Capability Map
  type: CapabilityMap
  url: capabilities/rebase-energy-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/rebase-energy/rate-limits/rebase-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rebase-energy-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/rebase-energy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rebase-energy/data-model/rebase-energy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rebase-energy-data-model.yml
- group: auth
  href: https://artifacts.apis.io/rebase-energy/authentication/rebase-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rebase-energy-authentication.yml
- group: design
  href: https://artifacts.apis.io/rebase-energy/errors/rebase-energy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rebase-energy-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/rebase-energy/llms/rebase-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rebase-energy-llms.txt
- group: other
  href: https://artifacts.apis.io/rebase-energy/a2a/rebase-energy-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rebase-energy-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rebase-energy/well-known/rebase-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rebase-energy-well-known.yml
- group: other
  href: https://artifacts.apis.io/rebase-energy/hosts/rebase-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rebase-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/rebase-energy/vendors/rebase-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rebase-energy-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rebase-energy
- group: start
  title: ''
  type: GettingStarted
  url: https://grid.rebase.energy/docs/v1/guides/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rebase.energy/llms.txt
- group: auth
  href: https://artifacts.apis.io/rebase-energy/security/rebase-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rebase-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grid.rebase.energy/
- group: docs
  title: ''
  type: Documentation
  url: https://grid.rebase.energy/docs/v1
created: '2026-11-10'
description: Rebase Energy provides an open REST API delivering European power system data, including day-ahead electricity prices, load, generation by type, wind and solar forecasts, cross‑border flows, balancing and grid frequency. The service is free to use without an API key, offering 10 requests per minute and a free key for higher limits. It aggregates data from ENTSO‑E, TSOs and exchanges, enabling developers to build energy‑aware applications and analytics.
layout: provider
modified: '2026-11-10'
name: Rebase Energy
nav: Providers
network: true
overview: 'Rebase Energy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Data API, Describe API, and 10 more. Tagged areas include Energy, Electricity, Data, and Open Source.


  Rebase Energy''s developer surface includes authentication, getting-started guide, API reference, documentation, and 13 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 2
  name: Rebase Energy Rate Limits
  slug: rebase-energy-rate-limits
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.2
      score: 5.6
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 32.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.27
  coverage:
    artifact_dirs: 18
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 55.9
    developer_ergonomics: 41.3
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
  provenance:
    contracts:
      callable: 30.8
      derived: 0
      marker_coverage: 69.2
      total: 13
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Rebase Energy Authentication
  slug: rebase-energy-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rebase Energy Domain Security
  slug: rebase-energy-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: rebase-energy-create-site-and-fetch-forecast
  slug: rebase-energy-create-site-and-fetch-forecast
  url: https://artifacts.apis.io/rebase-energy/skills/rebase-energy-create-site-and-fetch-forecast.md
- name: rebase-energy-point-subscribe-and-fetch-cache
  slug: rebase-energy-point-subscribe-and-fetch-cache
  url: https://artifacts.apis.io/rebase-energy/skills/rebase-energy-point-subscribe-and-fetch-cache.md
- name: rebase-energy-run-model-predict
  slug: rebase-energy-run-model-predict
  url: https://artifacts.apis.io/rebase-energy/skills/rebase-energy-run-model-predict.md
- name: rebase-energy-update-user-profile
  slug: rebase-energy-update-user-profile
  url: https://artifacts.apis.io/rebase-energy/skills/rebase-energy-update-user-profile.md
slug: rebase-energy
tags:
- Energy
- Electricity
- Data
- Open Source
website: https://grid.rebase.energy/
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 0
common:
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/api-evangelist
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/api-evangelist/gtm-release/issues
- group: agent
  href: https://artifacts.apis.io/gtm-release/llms/gtm-release-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gtm-release-llms.txt
coverage:
  checked: '2026-08-13'
  detail: GTM Release is an API Evangelist first-party network index of 55 go-to-market channels — it ships no product, has no website, developer portal, or base URL of its own, and the only surface it publishes is the apis.yml index in this repository; every API in it belongs to a separately profiled member provider.
  evidence:
  - status: 200
    url: https://raw.githubusercontent.com/api-evangelist/gtm-release/refs/heads/main/apis.yml
  - status: 200
    url: https://apis.io/providers/gtm-release/
  reason: not-a-software-company
  state: none
created: '2026-03-24'
description: An API Evangelist network index of the 55 companies, platforms, and events that make up a software go-to-market release surface — press and tech media, developer communities and content platforms, open-source and developer-tool directories, social media, podcasts, business and startup directories, product-launch and SaaS platforms, review platforms, and conferences. GTM Release is not a company and operates no API of its own; each member is a separately profiled provider in the api-evangelist network with its own apis.yml, artifacts, and Kin Score.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gtm-release.png
layout: provider
modified: '2026-08-13'
name: GTM Release
nav: Providers
network: true
overview: GTM Release is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Conferences, Event, Developer Communities, Directories, and Go-To-Market.
random_paper: 30
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.9
  coverage:
    artifact_dirs: 1
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: gtm-release
tags:
- Conferences
- Event
- Developer Communities
- Directories
- Go-To-Market
- Marketing
- Press
- Releases
- Review Platforms
---

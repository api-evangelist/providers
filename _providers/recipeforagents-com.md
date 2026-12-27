---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Recipe for Agents API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: Recipe for Agents API
  slug: recipeforagents-com-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/recipeforagents-com/rules/recipeforagents-com-rules.yml
  title: ''
  type: Spectral
  url: rules/recipeforagents-com-rules.yml
- group: design
  href: https://artifacts.apis.io/recipeforagents-com/json-ld/recipeforagents-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recipeforagents-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/recipeforagents-com/vocabulary/recipeforagents-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recipeforagents-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/recipeforagents-com/data-model/recipeforagents-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recipeforagents-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/recipeforagents-com/authentication/recipeforagents-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recipeforagents-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/recipeforagents-com/conformance/recipeforagents-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recipeforagents-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recipeforagents-com/llms/recipeforagents-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recipeforagents-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/recipeforagents-com/mcp/recipeforagents-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recipeforagents-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/recipeforagents-com/hosts/recipeforagents-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recipeforagents-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recipeforagents.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://recipeforagents.com/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/apify/apify-mcp-server/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://recipeforagents.com/clients/chatgpt/
- group: auth
  href: https://artifacts.apis.io/recipeforagents-com/security/recipeforagents-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recipeforagents-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recipeforagents.com
- group: docs
  title: ''
  type: Documentation
  url: https://recipeforagents.com/connect/
- group: docs
  title: ''
  type: APIReference
  url: https://recipeforagents.com/apis/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://recipeforagents.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Recipe for Agents provides a public MCP server offering read‑only access to a curated collection of Apify Actors, n8n workflows, and agent skills. Users can query live web data, retrieve configuration files, and integrate these resources into their automation pipelines without authentication. The site also hosts documentation, a catalog of actors, and tools for developers to explore and reuse the data.
image: https://recipeforagents.com/og/home.png?v=3e0cda259b
json_schemas:
- name: PostRequest
  property_count: 13
  slug: recipeforagents-com-post-request
- name: PostV2ActorsNimbryxoStudioQuoraSpaceActivityAndContentChange
  property_count: 17
  slug: recipeforagents-com-post-v2-actors-nimbryxo-studio-quora-space-activity-and-content-change
- name: PostV2ActorsVexaloomLabsBookingComHotelPriceAndRatingSnapsho
  property_count: 13
  slug: recipeforagents-com-post-v2-actors-vexaloom-labs-booking-com-hotel-price-and-rating-snapsho
- name: PostV2ActorsVexaloomLabsGlassdoorJobListingsSalaryAndRatingS
  property_count: 16
  slug: recipeforagents-com-post-v2-actors-vexaloom-labs-glassdoor-job-listings-salary-and-rating-s
- name: PostV2ActorsVexaloomLabsPinterestMediaDownloader2RunSyncGetD
  property_count: 13
  slug: recipeforagents-com-post-v2-actors-vexaloom-labs-pinterest-media-downloader2-run-sync-get-d
- name: PostV2ActorsXyrelithDataCrossPlatformAdLibraryRunSyncGetData
  property_count: 11
  slug: recipeforagents-com-post-v2-actors-xyrelith-data-cross-platform-ad-library-run-sync-get-data
jsonld:
- class_count: 35
  name: Recipeforagents Com Context
  property_count: 187
  slug: recipeforagents-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at recipeforagents.com.
  name: Recipe for Agents MCP Server
  slug: recipeforagents-com-mcp-yml
modified: '2026-12-06'
name: Recipe for Agents
nav: Providers
network: true
overview: 'Recipe for Agents is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Apify, n8n, and Automation.


  The Recipe for Agents catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Recipe for Agents'' developer surface includes authentication, changelog, getting-started guide, documentation, API reference, and 12 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Recipe for Agents API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 3
  slug: recipeforagents-com-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 28.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.3
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Recipe for Agents Authentication
  slug: recipeforagents-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Recipe for Agents Domain Security
  slug: recipeforagents-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: recipeforagents-com
tags:
- Company
- MCP
- Apify
- n8n
- Automation
- Data
website: https://recipeforagents.com
---

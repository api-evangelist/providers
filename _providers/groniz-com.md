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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for posting and scheduling content across social platforms. Base URL https://api.groniz.com/public/v1.
  name: Groniz Public API
  slug: groniz-public-api
- baseURL: https://api.groniz.com/public/v1
  baseurl_source: declared
  description: 'Groniz API as documented publicly: 28 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Groniz API
  slug: groniz-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/groniz-com/capabilities/groniz-com-capability-edges.yml
  title: Groniz Business Capability Map
  type: CapabilityMap
  url: capabilities/groniz-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/groniz-com/plans/groniz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groniz-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/groniz-com/rules/groniz-com-rules.yml
  title: ''
  type: Spectral
  url: rules/groniz-com-rules.yml
- group: design
  href: https://artifacts.apis.io/groniz-com/json-ld/groniz-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/groniz-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/groniz-com/vocabulary/groniz-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/groniz-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/groniz-com/data-model/groniz-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/groniz-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/groniz-com/cli/groniz-com-cli.yml
  title: ''
  type: CLI
  url: cli/groniz-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/groniz-com/authentication/groniz-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groniz-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/groniz-com/conformance/groniz-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groniz-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/groniz-com/llms/groniz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groniz-com-llms.txt
- group: other
  href: https://artifacts.apis.io/groniz-com/a2a/groniz-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/groniz-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/groniz-com/well-known/groniz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groniz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/groniz-com/hosts/groniz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groniz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/groniz-com/vendors/groniz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groniz-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://groniz.com/terms
- group: start
  title: ''
  type: Sandbox
  url: https://groniz.com/console/connectors
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://groniz.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/groniz
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.groniz.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.groniz.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.groniz.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/groniz-com/security/groniz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groniz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://groniz.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://groniz.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://groniz.com/
- group: company
  title: ''
  type: Blog
  url: https://groniz.com/blog/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/groniz/groniz-cli
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.groniz.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.groniz.com/.well-known/skills/index.json
created: '2026-11-10'
description: Groniz provides an AI‑driven social‑media connector core that lets local agents or MCP/CLI clients post and schedule content across 32+ networks such as Facebook, Instagram, Threads, LinkedIn, X, TikTok, YouTube, Bluesky, Mastodon, Reddit, Telegram, Discord, Pinterest and more. It offers a REST API, MCP server, CLI, and Web Console with OAuth handling, pricing plans from $19/mo, and an optional AI content assistant.
image: https://groniz.com/og-home.png
json_schemas:
- name: GetIntegrationSettingsIdResponse
  property_count: 11
  slug: groniz-com-get-integration-settings-id-response
- name: GetReadsPlatformMetricsResponse
  property_count: 7
  slug: groniz-com-get-reads-platform-metrics-response
- name: GetReadsPlatformPostsResponse
  property_count: 5
  slug: groniz-com-get-reads-platform-posts-response
- name: GetReadsPlatformProfileResponse
  property_count: 5
  slug: groniz-com-get-reads-platform-profile-response
- name: PostPostsRequest
  property_count: 7
  slug: groniz-com-post-posts-request
- name: PostPublicV1PostsRequest
  property_count: 5
  slug: groniz-com-post-public-v1-posts-request
jsonld:
- class_count: 29
  name: Groniz Com Context
  property_count: 50
  slug: groniz-com-context
layout: provider
modified: '2026-11-10'
name: Groniz
nav: Providers
network: true
overview: 'Groniz is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Artificial Intelligence, Automation, and Marketing.


  The Groniz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Groniz''s developer surface includes CLI, authentication, sandbox, getting-started guide, documentation, API reference, pricing, and 22 more developer resources.'
plans:
- name: Groniz Plans Pricing
  plan_count: 3
  slug: groniz-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Groniz API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: groniz-com-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 42.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.34
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 69.1
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groniz-com/groniz-com-2026-12-08T213348.png
security:
- kind: authentication
  name: Groniz Authentication
  slug: groniz-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Groniz Domain Security
  slug: groniz-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: groniz-com
tags:
- Company
- Social Media
- Artificial Intelligence
- Automation
- Marketing
website: https://groniz.com/
---

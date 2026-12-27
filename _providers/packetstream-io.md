---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.packetstream.io
  baseurl_source: declared
  description: Runs live web searches (web, news, shopping, places, images and more request types) with country, language and location targeting, returning results as JSON or Markdown, with batch search and an accou
  name: PacketStream Search API
  slug: search-api
- baseURL: https://api.packetstream.io
  baseurl_source: declared
  description: Reads one public web page through the residential network and returns its content as Markdown, with options for links, length windows and user agent.
  name: PacketStream Fetch API
  slug: fetch-api
- baseURL: https://reseller.packetstream.io
  baseurl_source: declared
  description: 'White-label reseller API for building a proxy product under your own brand: read the reseller account, create and list sub-users, move balance to and from sub-users, view their transactions and reset '
  name: PacketStream Reseller API
  slug: reseller-api
- baseURL: https://api.packetstream.io/v1/mcp
  baseurl_source: declared
  description: Hosted remote Model Context Protocol server over Streamable HTTP with packetstream_search and packetstream_fetch tools; authenticate with an API key or sign in with OAuth on the /oauth endpoint.
  name: PacketStream MCP Server
  slug: mcp-server
artifact_total: 27
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.packetstream.io`
- group: operate
  href: https://artifacts.apis.io/packetstream-io/rate-limits/packetstream-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/packetstream-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/packetstream-io/plans/packetstream-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/packetstream-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/packetstream-io/rules/packetstream-io-rules.yml
  title: ''
  type: Spectral
  url: rules/packetstream-io-rules.yml
- group: design
  href: https://artifacts.apis.io/packetstream-io/json-ld/packetstream-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/packetstream-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/packetstream-io/vocabulary/packetstream-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/packetstream-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/packetstream-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/packetstream-io/data-model/packetstream-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/packetstream-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/packetstream-io/conventions/packetstream-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/packetstream-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/packetstream-io/authentication/packetstream-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/packetstream-io-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://packetstream.io/docs/mcp/reference/
- group: design
  href: https://artifacts.apis.io/packetstream-io/lifecycle/packetstream-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/packetstream-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/packetstream-io/errors/packetstream-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/packetstream-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/packetstream-io/conformance/packetstream-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/packetstream-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/packetstream-io/llms/packetstream-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/packetstream-io-llms.txt
- group: build
  href: https://artifacts.apis.io/packetstream-io/mcp/packetstream-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/packetstream-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/packetstream-io/mcp/packetstream-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/packetstream-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/packetstream-io/well-known/packetstream-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/packetstream-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/packetstream-io/hosts/packetstream-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/packetstream-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/packetstream-io/integrations/packetstream-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/packetstream-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/packetstream-io/packages/packetstream-io-packages.yml
  title: ''
  type: SDKs
  url: packages/packetstream-io-packages.yml
- group: build
  href: https://artifacts.apis.io/packetstream-io/packages/packetstream-io-packages.yml
  title: ''
  type: Packages
  url: packages/packetstream-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/packetstream-io/security/packetstream-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packetstream-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://packetstream.io/
- group: docs
  title: ''
  type: Documentation
  url: https://packetstream.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://packetstream.io/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://packetstream.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.packetstream.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.packetstream.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://packetstream.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://packetstream.io/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://packetstream.io/contact-us/
- group: operate
  title: ''
  type: FAQ
  url: https://packetstream.io/faq/
- group: company
  title: ''
  type: Blog
  url: https://packetstream.io/articles/
- group: company
  title: ''
  type: BlogRSS
  url: https://packetstream.io/articles/index.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/packetstream
- group: build
  title: ''
  type: Integrations
  url: https://packetstream.io/integrations/
- group: other
  title: ''
  type: X
  url: https://x.com/packetstreamio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://packetstream.io/privacy-policy/
created: '2026-12-25'
description: 'PacketStream Inc. runs a peer-to-peer residential proxy network and sells web data access to developers and AI agents: a Search API that returns live web search results as JSON or Markdown, a Fetch API that reads any public web page as Markdown, residential proxies billed per gigabyte with country targeting and sticky sessions, a white-label Reseller API for managing sub-users and balances, and a hosted remote MCP server exposing search and fetch tools to AI agents. Usage is prepaid with no subscription.'
image: https://packetstream.io/v2/img/og-card-v2.jpg?v=orange-hex
json_schemas:
- name: GetResellerMyInfoResponse
  property_count: 4
  slug: packetstream-io-get-reseller-my-info-response
- name: GetV1AccountResponse
  property_count: 1
  slug: packetstream-io-get-v1-account-response
- name: GetV1SearchResponse
  property_count: 2
  slug: packetstream-io-get-v1-search-response
- name: PostResellerSubUsersCreateRequest
  property_count: 1
  slug: packetstream-io-post-reseller-sub-users-create-request
- name: PostResellerSubUsersCreateResponse
  property_count: 4
  slug: packetstream-io-post-reseller-sub-users-create-response
- name: PostResellerSubUsersGiveBalanceRequest
  property_count: 2
  slug: packetstream-io-post-reseller-sub-users-give-balance-request
- name: PostResellerSubUsersTakeBalanceRequest
  property_count: 2
  slug: packetstream-io-post-reseller-sub-users-take-balance-request
- name: PostResellerSubUsersViewSingleResponse
  property_count: 4
  slug: packetstream-io-post-reseller-sub-users-view-single-response
- name: PostV1FetchRequest
  property_count: 7
  slug: packetstream-io-post-v1-fetch-request
- name: PostV1FetchResponse
  property_count: 18
  slug: packetstream-io-post-v1-fetch-response
- name: PostV1SearchBatchRequest
  property_count: 1
  slug: packetstream-io-post-v1-search-batch-request
- name: PostV1SearchBatchResponse
  property_count: 3
  slug: packetstream-io-post-v1-search-batch-response
- name: PostV1SearchRequest
  property_count: 2
  slug: packetstream-io-post-v1-search-request
- name: PostV1SearchResponse
  property_count: 8
  slug: packetstream-io-post-v1-search-response
jsonld:
- class_count: 14
  name: Packetstream Io Context
  property_count: 7
  slug: packetstream-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.packetstream.io requiring an API key; 2 tools listed.
  name: PacketStream MCP Server
  slug: packetstream
modified: '2026-12-25'
name: PacketStream
nav: Providers
network: true
overview: 'PacketStream is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Search API, Fetch API, Reseller API, and 1 more. Tagged areas include Company, Residential Proxies, Proxies, Web Search, and Web Scraping.


  The PacketStream catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PacketStream''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, support, FAQ, and 32 more developer resources.'
plans:
- name: PacketStream Plans Pricing
  plan_count: 5
  slug: packetstream-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 6
  name: PacketStream Rate Limits
  slug: packetstream-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: PacketStream API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: packetstream-io-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 48.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.78
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.4
    developer_ergonomics: 69.2
    discoverability: 80.0
    operational_transparency: 40.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PacketStream Authentication
  slug: packetstream-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: PacketStream Domain Security
  slug: packetstream-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: packetstream-io-reseller-provision-sub-user
  slug: packetstream-io-reseller-provision-sub-user
  url: https://artifacts.apis.io/packetstream-io/skills/packetstream-io-reseller-provision-sub-user.md
- name: packetstream-io-search-then-fetch
  slug: packetstream-io-search-then-fetch
  url: https://artifacts.apis.io/packetstream-io/skills/packetstream-io-search-then-fetch.md
slug: packetstream-io
tags:
- Company
- Residential Proxies
- Proxies
- Web Search
- Web Scraping
- SERP
- MCP
- AI Agents
- Web Data
website: https://packetstream.io/
---

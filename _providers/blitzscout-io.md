---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Blitzscout Agentic Access
  operation_count: 17
  slug: blitzscout-io-agentic-access
  summary_line: 17 operations · 1 acting
api_count: 2
apis:
- description: 'Blitzscout as a remote MCP server over Streamable HTTP: search the catalogue of commerce MCP servers, check one server and its availability, read the live ranking, list platforms and search seller off'
  name: Blitzscout MCP Server
  slug: blitzscout-mcp-server
- baseURL: https://www.blitzscout.io/api/v1
  baseurl_source: declared
  description: The Callability API from Blitzscout, for callability.
  name: Blitzscout Callability API
  slug: blitzscout-io-callability-api
- baseURL: https://www.blitzscout.io/api/v1
  baseurl_source: declared
  description: The Changes API from Blitzscout, for changes.
  name: Blitzscout Changes API
  slug: blitzscout-io-changes-api
- baseURL: https://www.blitzscout.io/api/v1
  baseurl_source: declared
  description: The Demand API from Blitzscout, for demand.
  name: Blitzscout Demand API
  slug: blitzscout-io-demand-api
- baseURL: https://www.blitzscout.io/api/v1
  baseurl_source: declared
  description: The Live API from Blitzscout, for live.
  name: Blitzscout Live API
  slug: blitzscout-io-live-api
- baseURL: https://www.blitzscout.io/api/v1
  baseurl_source: declared
  description: The Offers API from Blitzscout, for offers.
  name: Blitzscout Offers API
  slug: blitzscout-io-offers-api
- baseURL: https://www.blitzscout.io/api/v1
  baseurl_source: declared
  description: The Platforms API from Blitzscout, for platforms.
  name: Blitzscout Platforms API
  slug: blitzscout-io-platforms-api
- baseURL: https://www.blitzscout.io/api/v1
  baseurl_source: declared
  description: The Servers API from Blitzscout, for servers.
  name: Blitzscout Servers API
  slug: blitzscout-io-servers-api
- baseURL: https://www.blitzscout.io/api/v1
  baseurl_source: declared
  description: The Status API from Blitzscout, for status.
  name: Blitzscout Status API
  slug: blitzscout-io-status-api
artifact_total: 27
asyncapis:
- description: ''
  name: Blitzscout Io Webhooks
  slug: blitzscout-io-webhooks
common:
- group: build
  href: https://artifacts.apis.io/blitzscout-io/integrations/blitzscout-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/blitzscout-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/blitzscout-io/agentic-access/blitzscout-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blitzscout-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/blitzscout-io/rate-limits/blitzscout-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blitzscout-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blitzscout-io/plans/blitzscout-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blitzscout-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blitzscout-io/rules/blitzscout-io-rules.yml
  title: ''
  type: Spectral
  url: rules/blitzscout-io-rules.yml
- group: design
  href: https://artifacts.apis.io/blitzscout-io/json-ld/blitzscout-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blitzscout-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/blitzscout-io/vocabulary/blitzscout-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blitzscout-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/blitzscout-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blitzscout-io/asyncapi/blitzscout-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/blitzscout-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/blitzscout-io/data-model/blitzscout-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blitzscout-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/blitzscout-io/conventions/blitzscout-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blitzscout-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/blitzscout-io/lifecycle/blitzscout-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blitzscout-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blitzscout-io/errors/blitzscout-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blitzscout-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blitzscout-io/conformance/blitzscout-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blitzscout-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blitzscout-io/llms/blitzscout-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blitzscout-io-llms.txt
- group: build
  href: https://artifacts.apis.io/blitzscout-io/mcp/blitzscout-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/blitzscout-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/blitzscout-io/hosts/blitzscout-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/blitzscout-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/blitzscout-io/vendors/blitzscout-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/blitzscout-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/blitzscout-io/packages/blitzscout-io-packages.yml
  title: ''
  type: SDKs
  url: packages/blitzscout-io-packages.yml
- group: build
  href: https://artifacts.apis.io/blitzscout-io/packages/blitzscout-io-packages.yml
  title: ''
  type: Packages
  url: packages/blitzscout-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/blitzscout-io/authentication/blitzscout-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blitzscout-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blitzscout-io/security/blitzscout-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blitzscout-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blitzscout.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.blitzscout.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.blitzscout.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.blitzscout.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blitzscout.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blitzscout.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blitzscout.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.blitzscout.io/account/support
- group: company
  title: ''
  type: Blog
  url: https://www.blitzscout.io/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.blitzscout.io/news/feed.xml
- group: company
  title: ''
  type: About
  url: https://www.blitzscout.io/about
created: '2026-12-24'
description: Blitzscout is an independent directory and monitor of Model Context Protocol (MCP) servers for e-commerce and agentic commerce (Shopify, WooCommerce, PrestaShop, Magento, marketplaces and the tools around an online store). It calls every listed remote server on a schedule from Europe, the USA and Asia, publishes measured availability, a reliability score and an A-to-E Callability grade, and runs Blitzscout Market, a search of the offers sellers publish on their own MCP servers. It exposes the catalogue through a versioned REST API with free beta keys and through its own remote MCP server.
image: https://www.blitzscout.io/opengraph-image.png
json_schemas:
- name: ChangesResponse
  property_count: 1
  slug: blitzscout-io-changes-response
- name: ChecksResponse
  property_count: 1
  slug: blitzscout-io-checks-response
- name: HealthResponse
  property_count: 1
  slug: blitzscout-io-health-response
- name: StatusBatchResponse
  property_count: 1
  slug: blitzscout-io-status-batch-response
- name: StatusResponse
  property_count: 1
  slug: blitzscout-io-status-response
- name: ToolsResponse
  property_count: 1
  slug: blitzscout-io-tools-response
jsonld:
- class_count: 18
  name: Blitzscout Io Context
  property_count: 36
  slug: blitzscout-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.blitzscout.io; 9 tools listed.
  name: Blitzscout MCP server
  slug: blitzscout-mcp-server
modified: '2026-12-24'
name: Blitzscout
nav: Providers
network: true
overview: 'Blitzscout publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Callability API, Changes API, Demand API, and 6 more. Tagged areas include Company, MCP, E-Commerce, Agentic Commerce, and Directory.


  The Blitzscout catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Blitzscout''s developer surface includes authentication, documentation, API reference, pricing, support, engineering blog, and 27 more developer resources.'
plans:
- name: Blitzscout Plans Pricing
  plan_count: 3
  slug: blitzscout-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Blitzscout Rate Limits
  slug: blitzscout-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Blitzscout API Rules
  rule_count: 52
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 3
  slug: blitzscout-io-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.98
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Blitzscout Authentication
  slug: blitzscout-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Blitzscout Domain Security
  slug: blitzscout-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: blitzscout-io-search-offers
  slug: blitzscout-io-search-offers
  url: https://artifacts.apis.io/blitzscout-io/skills/blitzscout-io-search-offers.md
- name: blitzscout-io-vet-mcp-server
  slug: blitzscout-io-vet-mcp-server
  url: https://artifacts.apis.io/blitzscout-io/skills/blitzscout-io-vet-mcp-server.md
- name: blitzscout-io-watch-server-changes
  slug: blitzscout-io-watch-server-changes
  url: https://artifacts.apis.io/blitzscout-io/skills/blitzscout-io-watch-server-changes.md
slug: blitzscout-io
tags:
- Company
- MCP
- E-Commerce
- Agentic Commerce
- Directory
- Monitoring
- Availability
- AI Agents
website: https://www.blitzscout.io/
---

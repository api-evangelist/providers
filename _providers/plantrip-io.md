---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://plantrip.io/api/agent/
  baseurl_source: declared
  description: REST API that gives AI agents travel-planning tools. Clients list the available tools and their parameters with GET /api/agent/tools and run a tool, such as creating an itinerary, generating a packing
  name: Plantrip Agent API
  slug: plantrip-agent-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/plantrip-io/rate-limits/plantrip-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plantrip-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/plantrip-io/plans/plantrip-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plantrip-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plantrip-io/rules/plantrip-io-rules.yml
  title: ''
  type: Spectral
  url: rules/plantrip-io-rules.yml
- group: design
  href: https://artifacts.apis.io/plantrip-io/json-ld/plantrip-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plantrip-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/plantrip-io/vocabulary/plantrip-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plantrip-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plantrip-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plantrip-io/data-model/plantrip-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plantrip-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/plantrip-io/conventions/plantrip-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plantrip-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/plantrip-io/authentication/plantrip-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plantrip-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/plantrip-io/conformance/plantrip-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plantrip-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/plantrip-io/overlays/plantrip-io-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plantrip-io-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/plantrip-io/llms/plantrip-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plantrip-io-llms.txt
- group: build
  href: https://artifacts.apis.io/plantrip-io/mcp/plantrip-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/plantrip-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/plantrip-io/mcp/plantrip-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plantrip-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/plantrip-io/hosts/plantrip-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plantrip-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/plantrip-io/integrations/plantrip-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plantrip-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/plantrip-io/vendors/plantrip-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plantrip-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/plantrip-io/packages/plantrip-io-packages.yml
  title: ''
  type: SDKs
  url: packages/plantrip-io-packages.yml
- group: build
  href: https://artifacts.apis.io/plantrip-io/packages/plantrip-io-packages.yml
  title: ''
  type: Packages
  url: packages/plantrip-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/plantrip-io/security/plantrip-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plantrip-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plantrip.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plantrip.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://plantrip.io/developers
- group: agent
  title: ''
  type: LLMsTxt
  url: https://plantrip.io/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://plantrip.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://plantrip.io/help
- group: company
  title: ''
  type: Blog
  url: https://plantrip.io/dispatches
- group: company
  title: ''
  type: Newsroom
  url: https://plantrip.io/news
- group: company
  title: ''
  type: About
  url: https://plantrip.io/about
- group: company
  title: ''
  type: Partners
  url: https://plantrip.io/partners
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plantrip.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plantrip.io/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/plantripio
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/plantripio
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/plantripio
created: '2026-12-25'
description: Plantrip (plantrip.io) is a free AI travel planner, founded in Santa Monica, California, that generates personalized day-by-day itineraries, destination packing lists, local-expert travel guides, weather and climate insights, and trip cost estimates. Its Plantrip Agent API is a REST API, authenticated with a free API key in an X-API-Key or Bearer header, that lets AI agents and developers list and execute travel-planning tools programmatically. Plantrip also publishes an MCP server for Claude and other MCP clients as the npm package plantrip-mcp-server.
image: https://plantrip.io/r/i/plantrip-og-image.jpg
json_schemas:
- name: GetApiAgentToolsResponse
  property_count: 3
  slug: plantrip-io-get-api-agent-tools-response
- name: PostApiAgentExecuteRequest
  property_count: 2
  slug: plantrip-io-post-api-agent-execute-request
- name: PostApiAgentExecuteResponse
  property_count: 1
  slug: plantrip-io-post-api-agent-execute-response
jsonld:
- class_count: 3
  name: Plantrip Io Context
  property_count: 1
  slug: plantrip-io-context
layout: provider
mcp_servers:
- description: 'Official Plantrip MCP server for Claude Desktop and other MCP clients, published on npm as plantrip-mcp-server and listed in the official MCP registry as io.plantrip/plantrip. It exposes the Plantrip '
  name: Plantrip MCP Server
  slug: plantrip-mcp-server
modified: '2026-12-25'
name: Plantrip
nav: Providers
network: true
overview: 'Plantrip is listed with 1 API on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Company, Travel, Trip Planning, Itineraries, and Artificial Intelligence.


  The Plantrip catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plantrip''s developer surface includes authentication, documentation, pricing, support, engineering blog, and 30 more developer resources.'
plans:
- name: Plantrip Plans Pricing
  plan_count: 3
  slug: plantrip-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: Plantrip Rate Limits
  slug: plantrip-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Plantrip API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: plantrip-io-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 39.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.56
  coverage:
    artifact_dirs: 25
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 45.9
    discoverability: 73.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Plantrip Authentication
  slug: plantrip-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Plantrip Domain Security
  slug: plantrip-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: plantrip-io-book-tour-inquiry
  slug: plantrip-io-book-tour-inquiry
  url: https://artifacts.apis.io/plantrip-io/skills/plantrip-io-book-tour-inquiry.md
- name: plantrip-io-plan-itinerary
  slug: plantrip-io-plan-itinerary
  url: https://artifacts.apis.io/plantrip-io/skills/plantrip-io-plan-itinerary.md
- name: plantrip-io-trip-prep
  slug: plantrip-io-trip-prep
  url: https://artifacts.apis.io/plantrip-io/skills/plantrip-io-trip-prep.md
slug: plantrip-io
tags:
- Company
- Travel
- Trip Planning
- Itineraries
- Artificial Intelligence
- AI Agents
- MCP
website: https://plantrip.io/
---

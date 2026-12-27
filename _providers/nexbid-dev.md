---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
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
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: nexbid-dev Agentic Access
  operation_count: 9
  slug: nexbid-dev-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 2
apis:
- baseURL: https://nexbid.dev
  baseurl_source: declared
  description: LLM-facing HTTP surface.
  name: nexbid-dev Agent API
  phrasing_intents:
  - id: getAgentSnippet
    intent: Get a snippet for an agent to read
    question: How do I get the snippet a brand content item should be read as?
  - id: matchAgent
    intent: Match a query to brand content snippets
    question: Which brand content snippets match my search query?
  - id: trackBeacon
    intent: Report an impression for a cached snippet
    question: How do I record an impression for a CDN-cached snippet?
  phrasing_ops: 3
  slug: nexbid-dev-agent-api
- baseURL: https://api.nexbid.dev
  baseurl_source: declared
  description: Click tracking and conversion attribution
  name: nexbid-dev Attribution API
  phrasing_intents:
  - id: generateClickUrl
    intent: Generate an attributed click URL
    question: How do I get a product link that tracks which agent query led to a click?
  phrasing_ops: 1
  slug: nexbid-dev-attribution-api
- baseURL: https://nexbid.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Well-known capability manifests.
  name: nexbid-dev Discovery API
  phrasing_intents:
  - id: getMcpDiscovery
    intent: Get the MCP server discovery manifest
    question: Where is the MCP server discovery manifest for my agent?
  - id: getAgentCard
    intent: Get the agent card
    question: What does my agent card contain?
  - id: getAgentsManifest
    intent: Get the agents.json manifest
    question: Which agents are available in the agents.json manifest?
  - id: discoverProducts
    intent: Search the product index
    question: How do I search the Nexbid product index with a natural language query?
  - id: createFeed
    intent: Register a product feed
    question: How do I register a product feed for ingestion?
  phrasing_ops: 5
  slug: nexbid-dev-discovery-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/nexbid-dev/capabilities/nexbid-dev-capability-edges.yml
  title: nexbid-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/nexbid-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nexbid-dev/mcp/nexbid-dev-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/nexbid-dev-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nexbid-dev/agentic-access/nexbid-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nexbid-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nexbid-dev/plans/nexbid-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexbid-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nexbid-dev/rules/nexbid-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/nexbid-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/nexbid-dev/json-ld/nexbid-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nexbid-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/nexbid-dev/vocabulary/nexbid-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nexbid-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nexbid-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nexbid-dev/data-model/nexbid-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexbid-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexbid-dev/errors/nexbid-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexbid-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexbid-dev/conformance/nexbid-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexbid-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nexbid-dev/llms/nexbid-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexbid-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/nexbid-dev/a2a/nexbid-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nexbid-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/nexbid-dev/mcp/nexbid-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nexbid-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nexbid-dev/mcp/nexbid-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nexbid-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nexbid-dev/well-known/nexbid-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexbid-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexbid-dev/hosts/nexbid-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexbid-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexbid-dev/vendors/nexbid-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nexbid-dev-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://nexbid.dev/press
- group: auth
  href: https://artifacts.apis.io/nexbid-dev/security/nexbid-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexbid-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexbid.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://nexbid.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nexbid.dev/.well-known/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://nexbid.dev/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://nexbid.dev/support
- group: company
  title: ''
  type: Blog
  url: https://nexbid.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nexbid-dev
- group: commercial
  title: ''
  type: Pricing
  url: https://nexbid.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://nexbid.dev/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexbid.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexbid.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/nexbid-dev/terms/nexbid-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nexbid-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nexbid-dev/privacy/nexbid-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexbid-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nexbid-dev/eligibility/nexbid-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nexbid-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nexbid-dev/ai-preferences/nexbid-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nexbid-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nexbid-dev/data-license/nexbid-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nexbid-dev-data-license.yml
created: '2026-10-30'
description: Nexbid provides an open-source infrastructure for agent commerce, enabling AI agents to discover and purchase products, recipes, services, and editorial content across a federated marketplace. Operated by digital opua GmbH in Switzerland, the platform processes data within the EU, complies with GDPR and nDSG, and offers both a Model Context Protocol (MCP) JSON-RPC endpoint and a REST discovery API. It supports standards such as OpenAPI, OpenRTB, and contributes to industry protocols through IAB Tech Lab and the Linux Foundation.
finops:
- has_sources: true
  method: derived
  name: nexbid-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: nexbid-dev-finops
  template: false
image: https://nexbid.dev/nexbid-logo.svg
json_schemas:
- name: AgentSnippet
  property_count: 11
  slug: nexbid-dev-agent-snippet
- name: ClickRequest
  property_count: 1
  slug: nexbid-dev-click-request
- name: ClickResponse
  property_count: 1
  slug: nexbid-dev-click-response
- name: DiscoverRequest
  property_count: 5
  slug: nexbid-dev-discover-request
- name: DiscoverResponse
  property_count: 1
  slug: nexbid-dev-discover-response
- name: FeedCreateRequest
  property_count: 5
  slug: nexbid-dev-feed-create-request
- name: FeedCreateResponse
  property_count: 1
  slug: nexbid-dev-feed-create-response
- name: MatchResponse
  property_count: 5
  slug: nexbid-dev-match-response
jsonld:
- class_count: 12
  name: Nexbid Dev Context
  property_count: 36
  slug: nexbid-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nexbid.dev requiring an API key.
  name: nexbid-dev MCP Server
  slug: nexbid-dev-mcp-yml
modified: '2026-10-30'
name: nexbid-dev
nav: Providers
network: true
overview: 'nexbid-dev publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agent API, Attribution API, and Discovery API. Tagged areas include Company, Artificial Intelligence, Commerce, Advertising, and Switzerland.


  The nexbid-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  nexbid-dev''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: nexbid-dev Plans Pricing
  plan_count: 3
  slug: nexbid-dev-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: nexbid-dev Rate Limits
  slug: nexbid-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: nexbid-dev API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: nexbid-dev-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.71
  coverage:
    artifact_dirs: 43
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 41.2
    discoverability: 76.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nexbid-dev/nexbid-dev-2026-11-03T140153.png
security:
- kind: authentication
  name: nexbid-dev Authentication
  slug: nexbid-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: nexbid-dev Domain Security
  slug: nexbid-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: create-feed
  slug: nexbid-dev-create-feed
  url: https://artifacts.apis.io/nexbid-dev/skills/nexbid-dev-create-feed.md
- name: discover-products
  slug: nexbid-dev-discover-products
  url: https://artifacts.apis.io/nexbid-dev/skills/nexbid-dev-discover-products.md
- name: discovery
  slug: nexbid-dev-discovery
  url: https://artifacts.apis.io/nexbid-dev/skills/nexbid-dev-discovery.md
- name: generate-click-url
  slug: nexbid-dev-generate-click-url
  url: https://artifacts.apis.io/nexbid-dev/skills/nexbid-dev-generate-click-url.md
slug: nexbid-dev
tags:
- Company
- Artificial Intelligence
- Commerce
- Advertising
- Switzerland
- Open Source
website: https://nexbid.dev/
---

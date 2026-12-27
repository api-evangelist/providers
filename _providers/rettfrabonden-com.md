---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Rett fra Bonden Agentic Access
  operation_count: 14
  slug: rettfrabonden-com-agentic-access
  summary_line: 14 operations · 5 acting
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP, protocol 2025-06-18 negotiated) at https://rettfrabonden.com/mcp with 15 tools — search, discover, producer info, umbrella organisations, Bondens marked events, geo
  name: Rett fra Bonden MCP Server
  slug: rett-fra-bonden-mcp-server
- description: A2A JSON-RPC 2.0 endpoint at https://rettfrabonden.com/a2a (message/send, tasks/get, tasks/list, agent/authenticatedExtendedCard) described by an EdDSA-signed agent card served at /.well-known/agent-c
  name: Rett fra Bonden A2A Agent
  slug: rett-fra-bonden-a2a-agent
- baseURL: https://rettfrabonden.com/api/marketplace
  baseurl_source: declared
  description: The A2a API from Rett fra Bonden — 1 operation(s) for a2a.
  name: Rett fra Bonden A2a API
  phrasing_intents:
  - id: a2aJsonRpc
    intent: Send a message between agents
    question: How do two farmers send a message to each other through the agent-to-agent API?
  phrasing_ops: 1
  slug: rettfrabonden-com-a2a-api
- baseURL: https://rettfrabonden.com/api/marketplace
  baseurl_source: declared
  conformant_ops: 1
  description: The Marketplace API from Rett fra Bonden — 8 operation(s) for marketplace.
  name: Rett fra Bonden Marketplace API
  phrasing_intents:
  - id: searchProducers
    intent: Search producers with a natural-language query
    question: Can I search producers with a Norwegian or English phrase?
  - id: listProducers
    intent: List active producers
    question: Which food producers are currently active on the marketplace?
  - id: getProducer
    intent: Get one producer by ID
    question: How do I look up a single producer's details?
  - id: discoverProducers
    intent: Find producers by category, location or distance
    question: Can I find organic producers within a certain distance of a town?
  - id: registerProducer
    intent: Register a new food producer
    question: How do I register a new farm or food producer?
  - id: getProducerInfo
    intent: Get a producer's full profile
    question: Where do I find a producer's address, products, hours and trust score?
  - id: geocodePlace
    intent: Geocode a Norwegian place name to coordinates
    question: How do I get latitude and longitude for a Norwegian town?
  - id: getAcpProductFeed
    intent: Download the ACP product feed
    question: Is there an ACP-conformant product feed for verified producers?
  phrasing_ops: 8
  slug: rettfrabonden-com-marketplace-api
- baseURL: https://rettfrabonden.com/api/marketplace
  baseurl_source: declared
  description: The Mcp API from Rett fra Bonden — 1 operation(s) for mcp.
  name: Rett fra Bonden MCP API
  phrasing_intents:
  - id: mcpEndpoint
    intent: Connect to the Model Context Protocol endpoint
    question: How do I connect an AI assistant to the Model Context Protocol endpoint?
  phrasing_ops: 1
  slug: rettfrabonden-com-mcp-api
- baseURL: https://rettfrabonden.com/api/marketplace
  baseurl_source: declared
  conformant_ops: 1
  description: The Stats API from Rett fra Bonden — 1 operation(s) for stats.
  name: Rett fra Bonden Stats API
  phrasing_intents:
  - id: getPlatformStats
    intent: Get platform statistics
    question: How many producers and cities does Rett fra Bonden cover?
  phrasing_ops: 1
  slug: rettfrabonden-com-stats-api
- baseURL: https://rettfrabonden.com/api/marketplace
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Rett fra Bonden — 1 operation(s) for .well known.
  name: Rett fra Bonden .well Known API
  phrasing_intents:
  - id: getAgentCard
    intent: Get the marketplace agent card
    question: What does this marketplace's agent card advertise about its capabilities?
  phrasing_ops: 1
  slug: rettfrabonden-com-well-known-api
artifact_total: 18
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://rettfrabonden.com/llms.txt
- group: company
  title: ''
  type: Website
  url: https://rettfrabonden.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rettfrabonden.com/teknologi
- group: start
  title: ''
  type: GettingStarted
  url: https://rettfrabonden.com/teknologi#mcp-oppsett
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/slookisen/lokal#readme
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/slookisen
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/slookisen/lokal
- group: operate
  title: ''
  type: Support
  url: https://github.com/slookisen/lokal/issues
- group: operate
  title: ''
  type: Contact
  url: https://rettfrabonden.com/kontakt
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/slookisen/lokal/blob/main/LOKAL-ROADMAP-V4.md
- group: start
  title: ''
  type: SignUp
  url: https://rettfrabonden.com/selger
- group: start
  title: ''
  type: Login
  url: https://rettfrabonden.com/selger
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rettfrabonden.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rettfrabonden.com/personvern
- group: agent
  href: https://artifacts.apis.io/rettfrabonden-com/mcp/rettfrabonden-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rettfrabonden-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/rettfrabonden-com/mcp/rettfrabonden-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rettfrabonden-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/rettfrabonden-com/a2a/rettfrabonden-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rettfrabonden-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rettfrabonden-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rettfrabonden-com/llms/rettfrabonden-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rettfrabonden-com-llms.txt
- group: agent
  title: Provider-hosted llms.txt
  type: LLMsTxt
  url: https://rettfrabonden.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/rettfrabonden-com/well-known/rettfrabonden-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rettfrabonden-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rettfrabonden-com/well-known/rettfrabonden-com-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/rettfrabonden-com-api-catalog.json
- group: other
  href: https://artifacts.apis.io/rettfrabonden-com/well-known/rettfrabonden-com-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/rettfrabonden-com-robots.txt
- group: build
  href: https://artifacts.apis.io/rettfrabonden-com/packages/rettfrabonden-com-packages.yml
  title: ''
  type: Packages
  url: packages/rettfrabonden-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/rettfrabonden-com/authentication/rettfrabonden-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rettfrabonden-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/rettfrabonden-com/conventions/rettfrabonden-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rettfrabonden-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/rettfrabonden-com/errors/rettfrabonden-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rettfrabonden-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rettfrabonden-com/data-model/rettfrabonden-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rettfrabonden-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rettfrabonden-com/rate-limits/rettfrabonden-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rettfrabonden-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rettfrabonden-com/plans/rettfrabonden-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rettfrabonden-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rettfrabonden-com/lifecycle/rettfrabonden-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rettfrabonden-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rettfrabonden-com/conformance/rettfrabonden-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rettfrabonden-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/rettfrabonden-com/security/rettfrabonden-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rettfrabonden-com-domain-security.yml
- group: other
  href: https://artifacts.apis.io/rettfrabonden-com/overlays/rettfrabonden-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rettfrabonden-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rettfrabonden-com/agentic-access/rettfrabonden-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rettfrabonden-com-agentic-access.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rettfrabonden.com/personvern
- group: other
  title: ''
  type: DataResidency
  url: https://rettfrabonden.com/personvern
- group: other
  title: ''
  type: Subprocessors
  url: https://rettfrabonden.com/personvern
- group: commercial
  href: https://artifacts.apis.io/rettfrabonden-com/terms/rettfrabonden-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rettfrabonden-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rettfrabonden-com/privacy/rettfrabonden-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rettfrabonden-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rettfrabonden-com/eligibility/rettfrabonden-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rettfrabonden-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rettfrabonden-com/ai-preferences/rettfrabonden-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rettfrabonden-com-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://rettfrabonden.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://rettfrabonden.com/.well-known/skills/index.json
created: '2026-09-19'
description: 'Rett fra Bonden (rettfrabonden.com) is an open, non-profit discovery layer for local food in Norway — a registry of 1,900+ farms, farm shops, REKO rings, farmers'' markets and cooperatives that is built to be read by AI agents first. It exposes the same producer catalogue through three protocols: a REST API (natural-language and structured search, producer detail, geocoding, an ACP-conformant product feed), a remote MCP server at /mcp with 15 tools including an anonymous shopping-cart and pickup-order flow, and an A2A JSON-RPC endpoint at /a2a described by a signed agent card at /.well-known/agent-card.json. Reads are open without a key; producer registration requires an X-API-Key issued on registration. The code is MIT-licensed at github.com/slookisen/lokal and the platform is operated in Norway by Daniel Fredriksen.'
finops:
- has_sources: true
  method: derived
  name: Rett fra Bonden Finops
  primary_unit: ''
  service_category: ''
  slug: rettfrabonden-com-finops
  template: true
image: https://rettfrabonden.com/logo-512.png
layout: provider
mcp_servers:
- description: 'Rett fra Bonden operates a remote MCP server at https://rettfrabonden.com/mcp (Streamable HTTP, stateful sessions) that answers initialize and tools/list anonymously and exposes FIFTEEN tools and two '
  name: Rett fra Bonden MCP Server
  slug: rettfrabonden-com-mcp-yml
modified: '2026-09-19'
name: Rett fra Bonden
nav: Providers
network: true
overview: 'Rett fra Bonden publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including A2a API, Marketplace API, MCP API, and 4 more. Tagged areas include Local Food, Agriculture, Food, Marketplace, and Directory.


  The Rett fra Bonden catalog on APIs.io includes 1 Spectral governance ruleset.


  Rett fra Bonden''s developer surface includes pricing, documentation, getting-started guide, API reference, support, signup flow, authentication, and 37 more developer resources.'
plans:
- name: Rett fra Bonden Plans Pricing
  plan_count: 0
  slug: rettfrabonden-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 6
  name: Rett fra Bonden Rate Limits
  slug: rettfrabonden-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Rett fra Bonden API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: rettfrabonden-com-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.12
  coverage:
    artifact_dirs: 35
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 56.0
    developer_ergonomics: 51.2
    discoverability: 85.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rettfrabonden-com/rettfrabonden-com-2026-10-11T125158.png
security:
- kind: authentication
  name: Rett fra Bonden Authentication
  slug: rettfrabonden-com-authentication
  summary_line: apiKey/none · 4 schemes
- kind: domain-security
  name: Rett fra Bonden Domain Security
  slug: rettfrabonden-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Find local producers near a Norwegian place
  slug: rettfrabonden-com-find-local-producers
  url: https://artifacts.apis.io/rettfrabonden-com/skills/rettfrabonden-com-find-local-producers.md
- name: Answer market-day and certification questions
  slug: rettfrabonden-com-markets-and-certifications
  url: https://artifacts.apis.io/rettfrabonden-com/skills/rettfrabonden-com-markets-and-certifications.md
- name: Turn a shopping list into pickup orders
  slug: rettfrabonden-com-shopping-list-to-pickup-order
  url: https://artifacts.apis.io/rettfrabonden-com/skills/rettfrabonden-com-shopping-list-to-pickup-order.md
slug: rettfrabonden-com
tags:
- Local Food
- Agriculture
- Food
- Marketplace
- Directory
- Search
- Geolocation
- A2A
- MCP
- Norway
- Open Source
- Company
website: https://rettfrabonden.com/
---

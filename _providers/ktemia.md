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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ktemia Agentic Access
  operation_count: 15
  slug: ktemia-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- baseURL: https://api.ktemia.com
  baseurl_source: declared
  description: 'Ktemia''s own REST contract for travel search: look up airports, airlines and locations, start flight, hotel and car searches, page through results with a cursor, expand one result into every seller''s '
  name: Ktemia API
  slug: ktemia-api
- description: Hosted Model Context Protocol server exposing the Ktemia travel search API as read-only tools for flights, hotels (with reviews) and cars, over Streamable HTTP. Authenticate with the API key in X-API-
  name: Ktemia MCP Server
  slug: ktemia-mcp
artifact_total: 17
common:
- group: build
  href: https://artifacts.apis.io/ktemia/mcp/ktemia-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ktemia-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ktemia/agentic-access/ktemia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ktemia-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ktemia/rate-limits/ktemia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ktemia-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ktemia/errors/ktemia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ktemia-problem-types.yml
- group: build
  href: https://artifacts.apis.io/ktemia/integrations/ktemia-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ktemia-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/ktemia/changelog/ktemia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ktemia-changelog.yml
- group: agent
  href: https://artifacts.apis.io/ktemia/mcp/ktemia-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ktemia-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ktemia/well-known/ktemia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ktemia-security.txt
- group: agent
  href: https://artifacts.apis.io/ktemia/well-known/ktemia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ktemia-well-known.yml
- group: build
  href: https://artifacts.apis.io/ktemia/packages/ktemia-packages.yml
  title: ''
  type: SDKs
  url: packages/ktemia-packages.yml
- group: build
  href: https://artifacts.apis.io/ktemia/packages/ktemia-packages.yml
  title: ''
  type: Packages
  url: packages/ktemia-packages.yml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/ai/ai-ready-apis/company/ktemia
- group: auth
  href: https://artifacts.apis.io/ktemia/security/ktemia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ktemia-vulnerability-disclosure.yml
- group: other
  title: ''
  type: Playground
  url: https://www.ktemia.com/docs/api/flights/search/
- group: build
  title: ''
  type: Examples
  url: https://www.ktemia.com/docs/api/flights/search/
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/ktemia-411711/ktemia-api/overview
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/Ktemiaa/ktemia-skills
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.ktemia.com/llms.txt
- group: other
  title: ''
  type: AgentsMd
  url: https://www.ktemia.com/AGENTS.md
- group: other
  title: ''
  type: APICatalog
  url: https://www.ktemia.com/.well-known/api-catalog
- group: start
  title: ''
  type: SignUp
  url: https://app.ktemia.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ktemia.com/docs/changelog/
- group: auth
  title: ''
  type: Security
  url: https://www.ktemia.com/.well-known/security.txt
- group: operate
  title: ''
  type: Support
  url: mailto:contact@ktemia.com
- group: other
  title: ''
  type: Leadership
  url: https://theorg.com/org/ktemia
- group: commercial
  href: https://artifacts.apis.io/ktemia/plans/ktemia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ktemia-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ktemia/rules/ktemia-rules.yml
  title: ''
  type: Spectral
  url: rules/ktemia-rules.yml
- group: design
  href: https://artifacts.apis.io/ktemia/json-ld/ktemia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ktemia-context.jsonld
- group: design
  href: https://artifacts.apis.io/ktemia/vocabulary/ktemia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ktemia-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ktemia/data-model/ktemia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ktemia-data-model.yml
- group: design
  href: https://artifacts.apis.io/ktemia/conventions/ktemia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ktemia-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ktemia/authentication/ktemia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ktemia-authentication.yml
- group: design
  href: https://artifacts.apis.io/ktemia/conformance/ktemia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ktemia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ktemia/llms/ktemia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ktemia-llms.txt
- group: other
  href: https://artifacts.apis.io/ktemia/hosts/ktemia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ktemia-hosts.yml
- group: other
  href: https://artifacts.apis.io/ktemia/vendors/ktemia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ktemia-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ktemiaa
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ktemia.com/docs/getting-started/
- group: auth
  href: https://artifacts.apis.io/ktemia/security/ktemia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ktemia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ktemia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ktemia.com/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ktemia.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.ktemia.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ktemia.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ktemia.com/privacy/
- group: other
  title: ''
  type: APIsJson
  url: https://www.ktemia.com/apis.json
- group: other
  title: ''
  type: APIsYml
  url: https://www.ktemia.com/apis.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.ktemia.com/docs/api/
- group: auth
  title: ''
  type: Authentication
  url: https://www.ktemia.com/docs/api/#authentication
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ktemiaa/ktemia-skills
created: '2026-11-11'
description: Ktemia is a travel search API. One search returns every seller who can sell a trip - airlines, booking sites and car rental companies - each with a price and a booking link, and the traveller books on the seller's own site. The API covers flight, hotel (with guest reviews) and car rental search with cursor-paginated results, and is also served as a hosted read-only MCP server (Streamable HTTP, API key or OAuth 2.1 sign-in), npm and PyPI MCP packages, Vercel AI SDK and LangChain toolkits, and agent skills. Real estate is on the roadmap rather than in the API today. A free plan with a monthly request allowance sits beside paid Pro, Business and Enterprise plans.
image: https://www.ktemia.com/og-home.png
json_schemas:
- name: PostCarsSearchRequest
  property_count: 3
  slug: ktemia-post-cars-search-request
- name: PostFlightsSearchRequest
  property_count: 5
  slug: ktemia-post-flights-search-request
- name: PostHotelsSearchRequest
  property_count: 3
  slug: ktemia-post-hotels-search-request
jsonld:
- class_count: 3
  name: Ktemia Context
  property_count: 11
  slug: ktemia-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ktemia.com over streamable HTTP requiring an API key; 7 tools listed.
  name: Ktemia MCP Server
  slug: ktemia-mcp-server
modified: '2026-12-03'
name: Ktemia
nav: Providers
network: true
overview: 'Ktemia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Travel, Search, Flights, Hotels, and Cars.


  The Ktemia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ktemia''s developer surface includes changelog, code examples, signup flow, support, authentication, getting-started guide, documentation, and 43 more developer resources.'
plans:
- name: Ktemia Plans Pricing
  plan_count: 4
  slug: ktemia-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 11
  name: Ktemia Rate Limits
  slug: ktemia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Ktemia API Rules
  rule_count: 71
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 1
  slug: ktemia-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 15.1
      score: 30.1
      weight: 0.15
    base: 50.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.88
  coverage:
    artifact_dirs: 28
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 33.0
    developer_ergonomics: 66.9
    discoverability: 93.3
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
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
    score: 30.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ktemia/ktemia-2026-12-08T223718.png
security:
- kind: authentication
  name: Ktemia Authentication
  slug: ktemia-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ktemia Domain Security
  slug: ktemia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ktemia Vulnerability Disclosure
  slug: ktemia-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: ktemia-search-cars
  slug: ktemia-search-cars
  url: https://artifacts.apis.io/ktemia/skills/ktemia-search-cars.md
- name: ktemia-search-flights
  slug: ktemia-search-flights
  url: https://artifacts.apis.io/ktemia/skills/ktemia-search-flights.md
- name: ktemia-search-hotels
  slug: ktemia-search-hotels
  url: https://artifacts.apis.io/ktemia/skills/ktemia-search-hotels.md
slug: ktemia
tags:
- Travel
- Search
- Flights
- Hotels
- Cars
- Real Estate
- Car Rental
- Price Comparison
- MCP
website: https://www.ktemia.com/
---

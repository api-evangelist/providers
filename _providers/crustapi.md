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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://crustapi.com
  baseurl_source: spec
  description: The Demo API from CrustAPI — 1 operation(s) for demo.
  name: CrustAPI Demo API
  phrasing_intents:
  - id: demoSearch
    intent: Try the search demo without an API key
    question: Is there a public demo of the search endpoint without signing up?
  phrasing_ops: 1
  slug: crustapi-demo-api
- baseURL: https://crustapi.com
  baseurl_source: spec
  description: The Search API from CrustAPI — 1 operation(s) for search.
  name: CrustAPI Search API
  phrasing_intents:
  - id: search
    intent: Search any Google surface
    question: How do I search Google Maps for businesses near a location?
  phrasing_ops: 1
  slug: crustapi-search-api
- baseURL: https://crustapi.com
  baseurl_source: declared
  description: Read your available balance.
  name: CrustAPI Account API
  phrasing_intents:
  - id: getBalance
    intent: Check my wallet balance and saved prices
    question: How much money is left in my Crust wallet?
  phrasing_ops: 1
  slug: crustapi-account-api
- baseURL: https://crustapi.com
  baseurl_source: declared
  description: The Linked In API from CrustAPI — 2 operation(s) for linked in.
  name: CrustAPI Linked In API
  phrasing_intents:
  - id: linkedin
    intent: Get public LinkedIn profiles, companies and posts
    question: Can I look up a person's public LinkedIn profile by URL?
  - id: linkedinBatch
    intent: Refresh many LinkedIn profiles in one request
    question: Can I update a large list of LinkedIn profiles in a single request?
  phrasing_ops: 2
  slug: crustapi-linked-in-api
- baseURL: https://crustapi.com
  baseurl_source: declared
  description: Google Maps, Search and other supported types.
  name: CrustAPI Google API
  phrasing_intents:
  - id: search
    intent: Search any Google surface
    question: How do I search Google Maps for businesses near a location?
  phrasing_ops: 1
  slug: crustapi-google-api
artifact_total: 19
asyncapis:
- description: ''
  name: Crustapi Webhooks
  slug: crustapi-webhooks
common:
- group: other
  href: https://artifacts.apis.io/crustapi/capabilities/crustapi-capability-edges.yml
  title: CrustAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/crustapi-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/crustapi/plans/crustapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crustapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crustapi/rate-limits/crustapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crustapi-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://crustapi.com/pricing
- group: agent
  href: https://artifacts.apis.io/crustapi/mcp/crustapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crustapi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/crustapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/crustapi/overlays/crustapi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crustapi-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://crustapi.com
- group: auth
  href: https://artifacts.apis.io/crustapi/security/crustapi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/crustapi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/crustapi/security/crustapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crustapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crustapi/authentication/crustapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crustapi-authentication.yml
- group: build
  href: https://artifacts.apis.io/crustapi/packages/crustapi-packages.yml
  title: ''
  type: SDKs
  url: packages/crustapi-packages.yml
- group: build
  href: https://artifacts.apis.io/crustapi/packages/crustapi-packages.yml
  title: ''
  type: Packages
  url: packages/crustapi-packages.yml
- group: auth
  href: https://artifacts.apis.io/crustapi/security/crustapi-trust-center.yml
  title: ''
  type: Compliance
  url: security/crustapi-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/crustapi/terms/crustapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crustapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crustapi/privacy/crustapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crustapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crustapi/compliance/crustapi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/crustapi-compliance.yml
- group: other
  href: https://artifacts.apis.io/crustapi/eligibility/crustapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crustapi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/crustapi/data-license/crustapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crustapi-data-license.yml
created: '2026-09-10'
description: Hosted API delivering structured Google (Search/Maps/etc.) and public LinkedIn data as JSON for developers, data teams, and AI agents. Pay-per-successful-result billing with an OpenAPI spec, an llms.txt, an x402 agent-payment endpoint, and a local MCP server.
finops:
- has_sources: true
  method: derived
  name: CrustAPI Finops
  primary_unit: credit
  service_category: ''
  slug: crustapi-finops
  template: false
image: https://crustapi.com/uploads/crustapi-12-handdrawn-continents-amber-accent.svg
layout: provider
mcp_servers:
- description: First-party MCP server giving MCP clients (Claude Desktop, Cursor, Cline, etc.) live Google (Search/Maps/News/Images/Reviews/webpage) and public LinkedIn data. Distributed as an npm package run locall
  name: CrustAPI MCP Server
  slug: crustapi
modified: '2026-09-10'
name: CrustAPI
nav: Providers
network: true
overview: 'CrustAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Demo API, Search API, Account API, and 2 more. Tagged areas include Search, Google Maps, LinkedIn, SERP / Web Scraping, and Business & Lead Data.


  The CrustAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CrustAPI''s developer surface includes pricing, authentication, and 17 more developer resources.'
plans:
- name: CrustAPI Plans Pricing
  plan_count: 1
  slug: crustapi-plans-pricing
- name: CrustAPI Price Estimates
  plan_count: 0
  slug: crustapi-price-estimates
random_paper: 35
rate_limits:
- limit_count: 3
  name: CrustAPI Rate Limits
  slug: crustapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: CrustAPI API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 3
  slug: crustapi-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.61
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 20.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 60.3
    developer_ergonomics: 36.6
    discoverability: 58.3
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crustapi/crustapi-2026-10-11T103410.png
security:
- kind: authentication
  name: CrustAPI Authentication
  slug: crustapi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CrustAPI Domain Security
  slug: crustapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CrustAPI Trust Center
  slug: crustapi-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Build a local-business lead list
  slug: crustapi-google-lead-list
  url: https://artifacts.apis.io/crustapi/skills/crustapi-google-lead-list.md
- name: Refresh a contact database in bulk with webhook delivery
  slug: crustapi-linkedin-batch-refresh
  url: https://artifacts.apis.io/crustapi/skills/crustapi-linkedin-batch-refresh.md
- name: Look up a public LinkedIn profile or people search
  slug: crustapi-linkedin-profile-lookup
  url: https://artifacts.apis.io/crustapi/skills/crustapi-linkedin-profile-lookup.md
- name: Pull web search + page content for RAG
  slug: crustapi-web-search-rag
  url: https://artifacts.apis.io/crustapi/skills/crustapi-web-search-rag.md
slug: crustapi
tags:
- Search
- Google Maps
- LinkedIn
- SERP / Web Scraping
- Business & Lead Data
- People / Recruiting Data
- Data Enrichment
- AI Agents / MCP
- RAG
- Data
website: https://crustapi.com
---

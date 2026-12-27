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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: JestSprout Agentic Access
  operation_count: 12
  slug: polsia-io-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- baseURL: https://jestsprout.vercel.app
  baseurl_source: declared
  description: The Free agent tools API from JestSprout, for free agent tools.
  name: JestSprout Free agent tools API
  slug: polsia-io-free-agent-tools-api
- baseURL: https://jestsprout.vercel.app
  baseurl_source: declared
  description: The Generate API from JestSprout, for generate.
  name: JestSprout Generate API
  slug: polsia-io-generate-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/polsia-io/agentic-access/polsia-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polsia-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/polsia-io/rate-limits/polsia-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polsia-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/polsia-io/plans/polsia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polsia-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/polsia-io/rules/polsia-io-rules.yml
  title: ''
  type: Spectral
  url: rules/polsia-io-rules.yml
- group: design
  href: https://artifacts.apis.io/polsia-io/json-ld/polsia-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/polsia-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/polsia-io/vocabulary/polsia-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/polsia-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/polsia-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/polsia-io/data-model/polsia-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/polsia-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/polsia-io/conventions/polsia-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/polsia-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/polsia-io/errors/polsia-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/polsia-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/polsia-io/conformance/polsia-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polsia-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/polsia-io/overlays/polsia-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/polsia-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/polsia-io/mcp/polsia-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/polsia-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/polsia-io/mcp/polsia-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/polsia-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/polsia-io/hosts/polsia-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/polsia-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/polsia-io/integrations/polsia-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/polsia-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/polsia-io/vendors/polsia-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/polsia-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/polsia-io/authentication/polsia-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polsia-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/polsia-io/security/polsia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polsia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jestsprout.vercel.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jestsprout.vercel.app/developers
- group: docs
  title: ''
  type: Documentation
  url: https://jestsprout.vercel.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://jestsprout.vercel.app/agents
- group: commercial
  title: ''
  type: Pricing
  url: https://jestsprout.vercel.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://jestsprout.vercel.app/support
- group: company
  title: ''
  type: About
  url: https://jestsprout.vercel.app/about
- group: docs
  title: ''
  type: Guides
  url: https://jestsprout.vercel.app/guides
- group: auth
  title: ''
  type: Disclosure
  url: https://jestsprout.vercel.app/disclosure
created: '2026-12-25'
description: JestSprout is a free web app and agent toolkit for crypto meme-coin creators. It turns a theme into a meme coin concept (name, ticker, lore and an AI-generated hosted logo; concepts only, it does not launch tokens), runs public rug checks on any Solana token, and offers trending risk moves, a screener, dev-wallet lookup, sticker and mascot-video tools, pay links and a coin shop. AI agents can use the same tools through free JSON APIs and an MCP server, with per-IP daily free quotas and paid use via API-key packs or x402 USDC micropayments. It is listed in the MCP registry and was originally advertised at jestsprout.polsia.io.
image: https://jestsprout.vercel.app/opengraph-image
json_schemas:
- name: GenerateRequest
  property_count: 1
  slug: polsia-io-generate-request
- name: GenerateResponse
  property_count: 7
  slug: polsia-io-generate-response
jsonld:
- class_count: 3
  name: Polsia Io Context
  property_count: 12
  slug: polsia-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at jestsprout.vercel.app over streamable HTTP; 23 tools listed.
  name: JestSprout
  slug: jestsprout
modified: '2026-12-25'
name: JestSprout
nav: Providers
network: true
overview: 'JestSprout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Free agent tools API and Generate API. Tagged areas include Company, Cryptocurrency, Solana, Meme Coins, and Rug Check.


  The JestSprout catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JestSprout''s developer surface includes authentication, documentation, getting-started guide, pricing, support, and 23 more developer resources.'
plans:
- name: JestSprout Plans Pricing
  plan_count: 3
  slug: polsia-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: JestSprout Rate Limits
  slug: polsia-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: JestSprout API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 7
  slug: polsia-io-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.67
  coverage:
    artifact_dirs: 25
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 71.8
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: JestSprout Authentication
  slug: polsia-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: JestSprout Domain Security
  slug: polsia-io-domain-security
  summary_line: DMARC
skill_count: 3
skills:
- name: bot-refuel-check-in
  slug: polsia-io-bot-refuel-check-in
  url: https://artifacts.apis.io/polsia-io/skills/polsia-io-bot-refuel-check-in.md
- name: generate-a-meme-coin-concept
  slug: polsia-io-generate-a-meme-coin-concept
  url: https://artifacts.apis.io/polsia-io/skills/polsia-io-generate-a-meme-coin-concept.md
- name: rug-check-a-solana-token
  slug: polsia-io-rug-check-a-solana-token
  url: https://artifacts.apis.io/polsia-io/skills/polsia-io-rug-check-a-solana-token.md
slug: polsia-io
tags:
- Company
- Cryptocurrency
- Solana
- Meme Coins
- Rug Check
- MCP
- AI Agents
- x402
- Token Security
website: https://jestsprout.vercel.app/
---

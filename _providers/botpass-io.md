---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted branded MCP servers. Each brand gets a Streamable HTTP endpoint at https://mcp.botpass.io/{brand} with read-only tools (get_brand_profile, search_offers, get_offer, list_locations, answer_quest
  name: Botpass MCP
  slug: botpass-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/botpass-io/plans/botpass-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/botpass-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/botpass-io/llms/botpass-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/botpass-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/botpass-io/mcp/botpass-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/botpass-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/botpass-io/well-known/botpass-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/botpass-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/botpass-io/hosts/botpass-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/botpass-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/botpass-io/integrations/botpass-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/botpass-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/botpass-io/packages/botpass-io-packages.yml
  title: ''
  type: SDKs
  url: packages/botpass-io-packages.yml
- group: build
  href: https://artifacts.apis.io/botpass-io/packages/botpass-io-packages.yml
  title: ''
  type: Packages
  url: packages/botpass-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://botpass.io/
- group: start
  title: ''
  type: SignUp
  url: https://api.botpass.io/signup
- group: start
  title: ''
  type: Login
  url: https://api.botpass.io/app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.botpass.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.botpass.io/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://botpass.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/botpasslabs
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/botpass.io
- group: other
  title: ''
  type: Subprocessors
  url: https://metrics.botpasslabs.com/en/legal/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://metrics.botpasslabs.com/en/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://mcp.botpass.io/en
- group: other
  title: ''
  type: AITransparency
  url: https://ai.botpass.io/en/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://metrics.botpasslabs.com/en/legal/dpa
- group: auth
  href: https://artifacts.apis.io/botpass-io/security/botpass-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/botpass-io-domain-security.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.botpass.io/mcp/v1
  - status: 401
    url: https://api.botpass.io/mcp
  - status: 200
    url: https://botpass.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Botpass is the product brand of Botpass Labs (San Mateo Capital, S.L., Barcelona), an AI search positioning (GEO/AEO) agency. Botpass gets AI assistants such as ChatGPT, Gemini, Perplexity, Copilot and Google AI to recommend a small business by optimizing its website for AI crawlers and writing new answer pages every week. Its developer-facing surface is Botpass MCP, a free hosted service that turns any business website into a branded remote MCP server at mcp.botpass.io/<brand>, exposing brand profile, catalogue, locations, FAQ and lead-capture tools; customer servers (for example Alianza, Team Solutions Mexico, Team Foods Colombia) are listed in the official MCP registry under io.botpass.mcp. Sibling products are Botpass Metrics and Botpass AI, a meeting assistant.
image: https://botpass.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Botpass MCP is a hosted, multi-tenant service that turns a business website into a branded remote MCP server at mcp.botpass.io/<brand> (Streamable HTTP). Botpass Labs runs its own brand server at mcp.
  name: Botpass MCP
  slug: botpass-mcp
modified: '2026-12-24'
name: Botpass
nav: Providers
network: true
overview: 'Botpass is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Generative Engine Optimization, AI Search, and Marketing.


  Botpass'' developer surface includes signup flow, pricing, and 20 more developer resources.'
plans:
- name: Botpass Plans Pricing
  plan_count: 1
  slug: botpass-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Botpass Rate Limits
  slug: botpass-io-rate-limits
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 21.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Botpass Domain Security
  slug: botpass-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: botpass-io
tags:
- Company
- MCP
- Generative Engine Optimization
- AI Search
- Marketing
- SEO
- Small Business
website: https://botpass.io/
---

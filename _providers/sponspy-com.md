---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: SponSpy Agentic Access
  operation_count: 4
  slug: sponspy-com-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing the same four SponSpy tools to MCP clients such as Claude Code, Cursor and Codex, authenticated with the workspace Bearer key or x402.
  name: SponSpy MCP Server
  slug: sponspy-mcp-server
- baseURL: https://sponspy.com
  baseurl_source: declared
  description: The Tools API from SponSpy, for tools.
  name: SponSpy Tools API
  slug: sponspy-com-tools-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/sponspy-com/agentic-access/sponspy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sponspy-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sponspy-com/plans/sponspy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sponspy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sponspy-com/rules/sponspy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sponspy-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/sponspy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sponspy-com/conventions/sponspy-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sponspy-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sponspy-com/conventions/sponspy-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sponspy-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sponspy-com/errors/sponspy-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sponspy-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sponspy-com/errors/sponspy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sponspy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sponspy-com/conformance/sponspy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sponspy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sponspy-com/llms/sponspy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sponspy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sponspy-com/a2a/sponspy-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sponspy-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/sponspy-com/mcp/sponspy-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sponspy-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sponspy-com/well-known/sponspy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sponspy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sponspy-com/hosts/sponspy-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sponspy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sponspy-com/vendors/sponspy-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sponspy-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sponspy-com/authentication/sponspy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sponspy-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sponspy-com/security/sponspy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sponspy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sponspy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sponspy.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://sponspy.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://sponspy.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sponspy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sponspy.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sponspy.com/ai-info
- group: start
  title: ''
  type: SignUp
  url: https://sponspy.com/app
- group: company
  title: ''
  type: Partners
  url: https://sponspy.com/partners
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sponspy.com/privacy
created: '2026-12-23'
description: SponSpy (sponspy.com), operated by Aussie-AI Ltd (England & Wales), is a creator-intelligence tool that surfaces top-selling TikTok Shop videos and the opening lines their creators speak, finds YouTube channels sponsoring a brand with their promo codes and breakout views, and verifies creator or talent-manager contact emails with zero credits charged on a miss. It is offered as a web app, a REST API described by OpenAPI 3.1, a remote Streamable HTTP MCP server and an A2A agent card, paid with prepaid credit packs or accountless x402 USDC on Base.
image: https://sponspy.com/static/media/sponspy-hero-poster.jpg?v=25
layout: provider
mcp_servers:
- description: Remote MCP server at sponspy.com over streamable HTTP requiring an API key; 4 tools listed.
  name: SponSpy MCP Server
  slug: sponspy-mcp
modified: '2026-12-23'
name: SponSpy
nav: Providers
network: true
overview: 'SponSpy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Tools API, and 1 more. Tagged areas include Company, Creator Economy, Influencer Marketing, TikTok Shop, and YouTube.


  The SponSpy catalog on APIs.io includes 1 Spectral governance ruleset.


  SponSpy''s developer surface includes authentication, documentation, API reference, pricing, signup flow, and 22 more developer resources.'
plans:
- name: SponSpy Plans Pricing
  plan_count: 4
  slug: sponspy-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: SponSpy Rate Limits
  slug: sponspy-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: SponSpy API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: sponspy-com-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.63
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 61.5
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SponSpy Authentication
  slug: sponspy-com-authentication
  summary_line: http/x402 · 2 schemes
- kind: domain-security
  name: SponSpy Domain Security
  slug: sponspy-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: sponspy
  slug: sponspy-com-sponspy
  url: https://artifacts.apis.io/sponspy-com/skills/sponspy-com-sponspy.md
slug: sponspy-com
tags:
- Company
- Creator Economy
- Influencer Marketing
- TikTok Shop
- YouTube
- Email Verification
- MCP
- x402
- Pay-per-call
website: https://sponspy.com/
---

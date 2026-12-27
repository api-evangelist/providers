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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Chikoh Agentic Access
  operation_count: 28
  slug: chikoh-com-agentic-access
  summary_line: 28 operations · 6 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server documented in chikoh.com/llms.txt (Streamable HTTP at https://chikoh.com/mcp, legacy SSE at https://chikoh.com/sse) exposing Chikoh's fantasy sports and entertainm
  name: Chikoh MCP Server
  slug: mcp-server
- baseURL: https://chikoh.com
  baseurl_source: declared
  description: The Contest Intelligence API from Chikoh — 5 operation(s) for contest intelligence.
  name: Chikoh Contest Intelligence API
  slug: chikoh-com-contest-intelligence-api
- baseURL: https://chikoh.com
  baseurl_source: declared
  description: Trade messages, roasts, press conferences, game recaps, sport primers
  name: Chikoh Entertainment API
  slug: chikoh-com-entertainment-api
- baseURL: https://chikoh.com
  baseurl_source: declared
  description: TV show predictions, award show predictions (Oscars, Emmys, Grammys), competition show analysis, celebrity intelligence, and content recommendations
  name: Chikoh Entertainment Predictions API
  slug: chikoh-com-entertainment-predictions-api
- baseURL: https://chikoh.com
  baseurl_source: declared
  description: Buy/sell signals and injury reports. Draft rankings, waiver trending, trade value and breakout candidates are WITHDRAWN and return a structured unavailable result.
  name: Chikoh Market Intelligence API
  slug: chikoh-com-market-intelligence-api
- baseURL: https://chikoh.com
  baseurl_source: declared
  description: Player projections, comparisons, roster analysis and performance breakdowns. Trade value is WITHDRAWN and returns a structured unavailable result.
  name: Chikoh Player Intelligence API
  slug: chikoh-com-player-intelligence-api
- baseURL: https://chikoh.com
  baseurl_source: declared
  description: Natural language co-manager backed by 91+ AI agents
  name: Chikoh Strategic Intelligence API
  slug: chikoh-com-strategic-intelligence-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/chikoh-com/capabilities/chikoh-com-capability-edges.yml
  title: Chikoh Business Capability Map
  type: CapabilityMap
  url: capabilities/chikoh-com-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/chikoh-com/integrations/chikoh-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chikoh-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/chikoh-com/agentic-access/chikoh-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chikoh-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chikoh-com/rate-limits/chikoh-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chikoh-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chikoh-com/plans/chikoh-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chikoh-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chikoh-com/rules/chikoh-com-rules.yml
  title: ''
  type: Spectral
  url: rules/chikoh-com-rules.yml
- group: design
  href: https://artifacts.apis.io/chikoh-com/json-ld/chikoh-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chikoh-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/chikoh-com/vocabulary/chikoh-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chikoh-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chikoh-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chikoh-com/data-model/chikoh-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chikoh-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/chikoh-com/changelog/chikoh-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chikoh-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/chikoh-com/conventions/chikoh-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chikoh-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/chikoh-com/sandbox/chikoh-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chikoh-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/chikoh-com/lifecycle/chikoh-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chikoh-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chikoh-com/errors/chikoh-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chikoh-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chikoh-com/conformance/chikoh-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chikoh-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/chikoh-com/overlays/chikoh-com-intelligence-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chikoh-com-intelligence-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chikoh-com/llms/chikoh-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chikoh-com-llms.txt
- group: other
  href: https://artifacts.apis.io/chikoh-com/a2a/chikoh-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/chikoh-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/chikoh-com/mcp/chikoh-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chikoh-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chikoh-com/well-known/chikoh-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chikoh-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/chikoh-com/hosts/chikoh-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chikoh-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/chikoh-com/vendors/chikoh-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chikoh-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://chikoh.com/status
- group: auth
  href: https://artifacts.apis.io/chikoh-com/scopes/chikoh-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chikoh-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/chikoh-com/authentication/chikoh-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chikoh-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chikoh-com/security/chikoh-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chikoh-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chikoh.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://chikoh.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://chikoh.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://chikoh.com/developers/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://chikoh.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://chikoh.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://chikoh.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://chikoh.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://chikoh.com/help
- group: operate
  title: ''
  type: FAQ
  url: https://chikoh.com/faq
- group: operate
  title: ''
  type: Contact
  url: https://chikoh.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://chikoh.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://chikoh.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chikoh.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chikoh.com/legal/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://chikoh.com/legal/cookie-policy
- group: other
  title: ''
  type: X
  url: https://x.com/ChikohIntel
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/@chikoh
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/chikoh
- group: commercial
  href: https://artifacts.apis.io/chikoh-com/terms/chikoh-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chikoh-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chikoh-com/privacy/chikoh-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chikoh-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chikoh-com/eligibility/chikoh-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chikoh-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chikoh-com/ai-preferences/chikoh-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chikoh-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chikoh-com/data-license/chikoh-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chikoh-com-data-license.yml
created: '2026-11-03'
description: Chikoh is an AI-powered fantasy sports and reality TV gaming platform that bills itself as a professional-grade 'sports intelligence terminal' offering real-time intelligence, advanced analytics and execution tools for lineup optimization, trade analysis and strategic decision-making. Its developer program exposes fantasy sports intelligence, entertainment predictions and real-time analytics to AI agents, bots and applications over a REST API, an MCP server and OpenAPI descriptions, with a quickstart for building custom leagues, a game DSL and webhooks. (Listed via the MCP registry.)
image: https://chikoh.com/og-images/landing-command-center.png
json_schemas:
- name: ToolResponse
  property_count: 6
  slug: chikoh-com-tool-response
jsonld:
- class_count: 4
  name: Chikoh Com Context
  property_count: 14
  slug: chikoh-com-context
layout: provider
mcp_servers:
- description: ''
  name: Chikoh MCP Server
  slug: mcp
modified: '2026-11-03'
name: Chikoh
nav: Providers
network: true
overview: 'Chikoh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Contest Intelligence API, Entertainment API, Entertainment Predictions API, and 4 more. Tagged areas include Company, Fantasy Sports, Sports Analytics, Reality TV, and Predictions.


  The Chikoh catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Chikoh''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, engineering blog, pricing, and 44 more developer resources.'
plans:
- name: Chikoh Plans Pricing
  plan_count: 8
  slug: chikoh-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 7
  name: Chikoh Rate Limits
  slug: chikoh-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Chikoh API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: chikoh-com-rules
scopes:
- name: Chikoh Scopes
  scope_count: 2
  slug: chikoh-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.41
  coverage:
    artifact_dirs: 39
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 63.9
    developer_ergonomics: 57.6
    discoverability: 76.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chikoh-com/chikoh-com-2026-12-08T195928.png
security:
- kind: authentication
  name: Chikoh Authentication
  slug: chikoh-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Chikoh Domain Security
  slug: chikoh-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: analyze-a-roster
  slug: chikoh-com-analyze-a-roster
  url: https://artifacts.apis.io/chikoh-com/skills/chikoh-com-analyze-a-roster.md
- name: entertainment-predictions
  slug: chikoh-com-entertainment-predictions
  url: https://artifacts.apis.io/chikoh-com/skills/chikoh-com-entertainment-predictions.md
- name: evaluate-a-player
  slug: chikoh-com-evaluate-a-player
  url: https://artifacts.apis.io/chikoh-com/skills/chikoh-com-evaluate-a-player.md
- name: plan-pool-strategy
  slug: chikoh-com-plan-pool-strategy
  url: https://artifacts.apis.io/chikoh-com/skills/chikoh-com-plan-pool-strategy.md
slug: chikoh-com
tags:
- Company
- Fantasy Sports
- Sports Analytics
- Reality TV
- Predictions
- Gaming
- AI Agents
- MCP
website: https://chikoh.com/
---

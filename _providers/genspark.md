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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Genspark's hosted (remote) Model Context Protocol server, exposing Genspark's AI agent tools, resources, and prompts to MCP-capable clients over HTTP under OAuth 2.1.
  name: Genspark MCP Server
  slug: genspark-mcp-server
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/genspark/rules/genspark-rules.yml
  title: ''
  type: Spectral
  url: rules/genspark-rules.yml
- group: design
  href: https://artifacts.apis.io/genspark/vocabulary/genspark-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genspark-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/genspark/cli/genspark-cli.yml
  title: ''
  type: CLI
  url: cli/genspark-cli.yml
- group: commercial
  href: https://artifacts.apis.io/genspark/plans/genspark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genspark-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/genspark/hosts/genspark-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genspark-hosts.yml
- group: build
  href: https://artifacts.apis.io/genspark/integrations/genspark-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/genspark-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/genspark/vendors/genspark-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genspark-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.genspark.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.genspark.ai/sb-box/docs
- group: other
  href: https://artifacts.apis.io/genspark/a2a/genspark-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/genspark-a2a.yml
- group: company
  title: ''
  type: Website
  url: https://www.genspark.ai
- group: agent
  href: https://artifacts.apis.io/genspark/mcp/genspark-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/genspark-mcp.yml
- group: auth
  href: https://artifacts.apis.io/genspark/authentication/genspark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genspark-authentication.yml
- group: auth
  href: https://artifacts.apis.io/genspark/scopes/genspark-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/genspark-scopes.yml
- group: agent
  href: https://artifacts.apis.io/genspark/well-known/genspark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genspark-well-known.yml
- group: design
  href: https://artifacts.apis.io/genspark/conformance/genspark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genspark-conformance.yml
- group: auth
  href: https://artifacts.apis.io/genspark/security/genspark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genspark-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/genspark/llms/genspark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genspark-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.genspark.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.genspark.ai/helpcenter
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.genspark.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.genspark.ai/privacy
- group: operate
  title: ''
  type: Contact
  url: mailto:support@genspark.ai
- group: commercial
  href: https://artifacts.apis.io/genspark/terms/genspark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/genspark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/genspark/privacy/genspark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/genspark-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/genspark/eligibility/genspark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/genspark-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/genspark/ai-preferences/genspark-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/genspark-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/genspark/data-license/genspark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/genspark-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: The main site renders a JavaScript shell and the documentation pages provide no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.genspark.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Genspark is an all-in-one AI workspace and autonomous "Super Agent" platform that plans and executes multi-step tasks on a user's behalf. It bundles a suite of AI agent tools — deep research, AI slides, AI sheets, AI docs, AI chat, a "Call For Me" voice agent, and a built-in AI browser — into a single natural-language workspace, alongside companion products such as Genspark Claw, Speakly, GenClipboard, and GenTerminal and native iOS and Android apps. For developers and agents, Genspark operates a hosted, remote Model Context Protocol (MCP) server at /api/mcp that exposes its tools, resources, and prompts over HTTP, gated by OAuth 2.1 (authorization_code with PKCE, refresh tokens, and dynamic client registration). Genspark is backed by Emergence Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/genspark.png
layout: provider
mcp_servers:
- description: Genspark's hosted (remote) Model Context Protocol server, exposing Genspark's AI agent tools, resources, and prompts to MCP-capable clients over HTTP, gated by OAuth 2.1 with PKCE and dynamic client r
  name: Genspark MCP Server
  slug: genspark
modified: '2026-07-19'
name: Genspark
nav: Providers
network: true
overview: 'Genspark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and Productivity.


  The Genspark catalog on APIs.io includes 1 Spectral governance ruleset.


  Genspark''s developer surface includes CLI, documentation, authentication, engineering blog, support, and 23 more developer resources.'
plans:
- name: Genspark Plans Pricing
  plan_count: 5
  slug: genspark-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Genspark API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: genspark-rules
scopes:
- name: Genspark Scopes
  scope_count: 4
  slug: genspark-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 17.9
      score: 32.4
      weight: 0.15
    base: 32.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.47
  coverage:
    artifact_dirs: 27
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 2.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 34.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genspark/genspark-2026-07-25T215631.png
security:
- kind: authentication
  name: Genspark Authentication
  slug: genspark-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Genspark Domain Security
  slug: genspark-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: genspark
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- Productivity
- Automation
- Search
- Workspace
- A2A
- AI Workspace
- Design Tools
- Business Productivity
- AI Models
website: https://www.genspark.ai
---

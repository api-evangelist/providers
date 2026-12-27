---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
  score: 30.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Token-authenticated HTTP API for publishing an HTML/zip browser game to Playthora from a script, documented on the Playthora developers page (POST /api/publish with a Bearer API token).
  name: Playthora Publish API
  slug: playthora-publish-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/playthora-io/rate-limits/playthora-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/playthora-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/playthora-io/plans/playthora-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/playthora-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/playthora-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/playthora-io/cli/playthora-io-cli.yml
  title: ''
  type: CLI
  url: cli/playthora-io-cli.yml
- group: design
  href: https://artifacts.apis.io/playthora-io/conventions/playthora-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/playthora-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/playthora-io/sandbox/playthora-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/playthora-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/playthora-io/security/playthora-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/playthora-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/playthora-io/authentication/playthora-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/playthora-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/playthora-io/scopes/playthora-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/playthora-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/playthora-io/lifecycle/playthora-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/playthora-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/playthora-io/errors/playthora-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/playthora-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/playthora-io/conformance/playthora-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/playthora-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/playthora-io/llms/playthora-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/playthora-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/playthora-io/mcp/playthora-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/playthora-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/playthora-io/well-known/playthora-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/playthora-io-security.txt
- group: agent
  href: https://artifacts.apis.io/playthora-io/well-known/playthora-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/playthora-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/playthora-io/hosts/playthora-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/playthora-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/playthora-io/integrations/playthora-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/playthora-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/playthora-io/vendors/playthora-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/playthora-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/playthora-io/packages/playthora-io-packages.yml
  title: ''
  type: Packages
  url: packages/playthora-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/playthora-io/security/playthora-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/playthora-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/playthora-io/security/playthora-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playthora-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://playthora.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://playthora.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://playthora.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://playthora.io/sdk.md
- group: build
  title: ''
  type: SDKs
  url: https://playthora.io/sdk/arcade-sdk.js
- group: operate
  title: ''
  type: Support
  url: https://playthora.io/contact
- group: company
  title: ''
  type: About
  url: https://playthora.io/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playthora.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playthora.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://playthora.io/llms.txt
created: '2026-12-25'
description: Playthora is a free website for playing and publishing browser games made with AI. Anyone can upload an HTML game (a single index.html or a zip with assets) made with Claude, ChatGPT, Gemini, Cursor or another AI tool and get a hosted game page and shareable link in minutes. Creators can publish through the web uploader, a token-authenticated publish API, or a remote Playthora MCP server, and add saves, leaderboards, achievements and multiplayer rooms with the Playthora game SDK.
image: https://playthora.io/og.png
layout: provider
mcp_servers:
- description: Official Playthora MCP server, documented by the provider. Lets an AI tool (Claude, ChatGPT, Codex, Cursor, VS Code) make, publish, update and improve browser games on Playthora. The provider's docs d
  name: Playthora MCP Server
  slug: playthora-mcp-server
modified: '2026-12-25'
name: Playthora
nav: Providers
network: true
overview: 'Playthora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Browser Games, Generative AI, and Game Hosting.


  Playthora''s developer surface includes CLI, sandbox, authentication, documentation, API reference, support, and 26 more developer resources.'
plans:
- name: Playthora Plans Pricing
  plan_count: 1
  slug: playthora-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Playthora Rate Limits
  slug: playthora-io-rate-limits
scopes:
- name: Playthora Scopes
  scope_count: 1
  slug: playthora-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 17.9
      score: 37.4
      weight: 0.15
    base: 36.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.78
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Playthora Authentication
  slug: playthora-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Playthora Domain Security
  slug: playthora-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Playthora Vulnerability Disclosure
  slug: playthora-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: playthora
  slug: playthora-io-playthora
  url: https://artifacts.apis.io/playthora-io/skills/playthora-io-playthora.md
slug: playthora-io
tags:
- Company
- Games
- Browser Games
- Generative AI
- Game Hosting
- Game SDK
- MCP
website: https://playthora.io/
---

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
    idempotency: documented
    markdown_negotiation: true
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
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Cralo HTTP API behind the @cralo/cli CLI, which lets agents search the tool catalog, describe a tool's schema and price, call tools against a prepaid balance and track invocations. The docs give t
  name: Cralo API
  slug: cralo-api
- description: Remote Model Context Protocol server at https://mcp.cralo.ai/mcp (OAuth sign-in) exposing the documented meta-tools cralo_list_tools, cralo_search_tools, cralo_describe_tool, cralo_call_tool, cralo_ge
  name: Cralo MCP Server
  slug: cralo-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/cralo-ai/plans/cralo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cralo-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cralo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/cralo-ai/cli/cralo-ai-cli.yml
  title: ''
  type: CLI
  url: cli/cralo-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/cralo-ai/changelog/cralo-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cralo-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/cralo-ai/conventions/cralo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cralo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/cralo-ai/conventions/cralo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cralo-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cralo-ai/authentication/cralo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cralo-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/cralo-ai/lifecycle/cralo-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cralo-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cralo-ai/errors/cralo-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cralo-ai-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/cralo-ai/llms/cralo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cralo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cralo-ai/mcp/cralo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cralo-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cralo-ai/well-known/cralo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cralo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cralo-ai/hosts/cralo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cralo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cralo-ai/integrations/cralo-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cralo-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cralo-ai/vendors/cralo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cralo-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/cralo-ai/packages/cralo-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/cralo-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/cralo-ai/packages/cralo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/cralo-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/cralo-ai/security/cralo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cralo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cralo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://cralo.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://cralo.ai/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://cralo.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://cralo.ai/changelog
- group: operate
  title: ''
  type: Support
  url: https://cralo.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cralo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cralo.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://app.cralo.ai/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cralo.ai/llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://x.com/opentooler
- group: commercial
  href: https://artifacts.apis.io/cralo-ai/terms/cralo-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cralo-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cralo-ai/privacy/cralo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cralo-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cralo-ai/eligibility/cralo-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cralo-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cralo-ai/ai-preferences/cralo-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cralo-ai-ai-preferences.yml
created: '2026-11-04'
description: Cralo (cralo.ai) gives AI agents such as Claude, Cursor and ChatGPT access to pay-per-use tools through one CLI (@cralo/cli on npm), with one prepaid balance and no provider API keys or subscriptions. Its catalog lists more than 200 third-party tools (web search, scraping, page extraction, person enrichment, social media lookups, video transcription), each charged per call at the published catalog price. Agents set it up from a published SKILL.md, and an llms.txt capability manifest and a public catalog JSON are also published.
image: https://cralo.ai/og.png
layout: provider
mcp_servers:
- description: Cralo's official remote MCP server. You add one URL in the agent host and sign in with OAuth. It exposes seven fixed meta-tools to search, describe and call the pay-per-use tool catalog against a prep
  name: Cralo MCP Server
  slug: cralo-mcp-server
modified: '2026-11-04'
name: Cralo
nav: Providers
network: true
overview: 'Cralo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Tools, Pay-per-use, and CLI.


  Cralo''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, support, and 26 more developer resources.'
plans:
- name: Cralo Plans Pricing
  plan_count: 2
  slug: cralo-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Cralo Rate Limits
  slug: cralo-ai-rate-limits
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 36.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.89
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cralo Authentication
  slug: cralo-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Cralo Domain Security
  slug: cralo-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: cralo
  slug: cralo-ai-cralo
  url: https://artifacts.apis.io/cralo-ai/skills/cralo-ai-cralo.md
slug: cralo-ai
tags:
- Company
- AI Agents
- Agent Tools
- Pay-per-use
- CLI
- Web Scraping
- Search
- Data Enrichment
website: https://cralo.ai/
---

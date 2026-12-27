---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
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
- description: Remote streamable-HTTP MCP server (registry name io.promptexpert/prompt-expert) that brings Prompt Expert's AI experts, the user's saved prompts and business Context into Claude, ChatGPT, Claude Code,
  name: Prompt Expert MCP Server
  slug: prompt-expert-mcp
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/promptexpert-io/mcp/promptexpert-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/promptexpert-io-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/promptexpert-io/plans/promptexpert-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promptexpert-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/promptexpert-io/authentication/promptexpert-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/promptexpert-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/promptexpert-io/scopes/promptexpert-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/promptexpert-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/promptexpert-io/conformance/promptexpert-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/promptexpert-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/promptexpert-io/llms/promptexpert-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promptexpert-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/promptexpert-io/well-known/promptexpert-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/promptexpert-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/promptexpert-io/hosts/promptexpert-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/promptexpert-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/promptexpert-io/integrations/promptexpert-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/promptexpert-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/promptexpert-io/vendors/promptexpert-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/promptexpert-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/promptexpert-io/packages/promptexpert-io-packages.yml
  title: ''
  type: SDKs
  url: packages/promptexpert-io-packages.yml
- group: build
  href: https://artifacts.apis.io/promptexpert-io/packages/promptexpert-io-packages.yml
  title: ''
  type: Packages
  url: packages/promptexpert-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/promptexpert-io/security/promptexpert-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptexpert-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://promptexpert.io/
- group: company
  title: ''
  type: Blog
  url: https://promptexpert.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://promptexpert.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.promptexpert.io/en/sign-up/
- group: start
  title: ''
  type: Login
  url: https://app.promptexpert.io/en/sign-in/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://promptexpert.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://promptexpert.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://promptexpert.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://promptexpert.io/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://promptexpert.io/privacy/
- group: other
  title: ''
  type: ExitAssistance
  url: https://promptexpert.io/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.promptexpert.io/mcp
  - status: 200
    url: https://promptexpert.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Prompt Expert is an AI prompt generator run by Farz AI LLC (Wyoming, United States). A user describes a task in plain words, one of its AI experts asks one to three questions, uses facts about the user's business (Context from a website and files), and writes a ready prompt for ChatGPT, Claude, Gemini or any other AI. It ships as a web app, a Chrome extension for the ChatGPT, Claude and Gemini chat box, and a remote MCP server listed in the official MCP registry, protected by OAuth 2.0 with dynamic client registration.
image: https://promptexpert.io/icon-512.png
layout: provider
mcp_servers:
- description: Expert know-how for any task, with your own Context and saved prompts, in every AI app.
  name: Prompt Expert MCP Server
  slug: io-promptexpert-prompt-expert
modified: '2026-12-25'
name: Prompt Expert
nav: Providers
network: true
overview: 'Prompt Expert is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Prompt Engineering, MCP, and Generative AI.


  Prompt Expert''s developer surface includes authentication, engineering blog, pricing, signup flow, and 20 more developer resources.'
plans:
- name: Prompt Expert Plans Pricing
  plan_count: 3
  slug: promptexpert-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Prompt Expert Rate Limits
  slug: promptexpert-io-rate-limits
scopes:
- name: Prompt Expert Scopes
  scope_count: 2
  slug: promptexpert-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 17.9
      score: 41.9
      weight: 0.15
    base: 26.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.8
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 41.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Prompt Expert Authentication
  slug: promptexpert-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Prompt Expert Domain Security
  slug: promptexpert-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: promptexpert-io
tags:
- Company
- Artificial Intelligence
- Prompt Engineering
- MCP
- Generative AI
- Productivity
- Browser Extension
website: https://promptexpert.io/
---

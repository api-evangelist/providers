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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
  score: 36.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST interface under https://commandmail.app/api/ for scripts, schedules and clients without MCP, authenticated with a Bearer key carrying exactly the scopes the user grants (mail:read, mail:draft, ma
  name: Command Mail REST API
  slug: commandmail-rest-api
- description: Hosted remote MCP server (Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration) exposing the same mailbox operations as the REST API and CLI; a local stdio variant runs via `commandmai
  name: Command Mail MCP Server
  slug: commandmail-mcp-server
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/commandmail-app/rate-limits/commandmail-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commandmail-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/commandmail-app/plans/commandmail-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commandmail-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/commandmail-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/commandmail-app/cli/commandmail-app-cli.yml
  title: ''
  type: CLI
  url: cli/commandmail-app-cli.yml
- group: design
  href: https://artifacts.apis.io/commandmail-app/conventions/commandmail-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/commandmail-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/commandmail-app/conventions/commandmail-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commandmail-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/commandmail-app/authentication/commandmail-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commandmail-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/commandmail-app/scopes/commandmail-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/commandmail-app-scopes.yml
- group: design
  href: https://artifacts.apis.io/commandmail-app/errors/commandmail-app-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/commandmail-app-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/commandmail-app/llms/commandmail-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commandmail-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/commandmail-app/mcp/commandmail-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commandmail-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/commandmail-app/well-known/commandmail-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commandmail-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/commandmail-app/hosts/commandmail-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commandmail-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/commandmail-app/integrations/commandmail-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/commandmail-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/commandmail-app/vendors/commandmail-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commandmail-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/commandmail-app/packages/commandmail-app-packages.yml
  title: ''
  type: SDKs
  url: packages/commandmail-app-packages.yml
- group: build
  href: https://artifacts.apis.io/commandmail-app/packages/commandmail-app-packages.yml
  title: ''
  type: Packages
  url: packages/commandmail-app-packages.yml
- group: auth
  href: https://artifacts.apis.io/commandmail-app/security/commandmail-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commandmail-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commandmail.app/
- group: docs
  title: ''
  type: Documentation
  url: https://commandmail.app/en/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://commandmail.app/en/docs
- group: operate
  title: ''
  type: Support
  url: https://commandmail.app/en/anfragen
- group: start
  title: ''
  type: SignUp
  url: https://commandmail.app/login?signup=1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commandmail.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commandmail.app/privacy
- group: commercial
  title: ''
  type: LegalNotice
  url: https://commandmail.app/legal
- group: agent
  title: ''
  type: LLMsTxt
  url: https://commandmail.app/llms.txt
- group: commercial
  href: https://artifacts.apis.io/commandmail-app/terms/commandmail-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commandmail-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commandmail-app/privacy/commandmail-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commandmail-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commandmail-app/eligibility/commandmail-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commandmail-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/commandmail-app/ai-preferences/commandmail-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/commandmail-app-ai-preferences.yml
created: '2026-11-04'
description: Command Mail is a shared email inbox built so AI agents can work in it, operated by FYN Labs LLC (Albuquerque, New Mexico). Users forward multiple addresses and domains into one inbox and connect ChatGPT, Claude, Cursor or their own agent via the official ChatGPT plugin, the Claude directory listing, a remote MCP server at https://commandmail.app/mcp, a CLI or an API. Agents read, search, sort, summarize and draft replies, with per-mailbox permission scopes and autonomy levels controlling whether they may send. Free and Pro plans are offered.
image: https://commandmail.app/site/assets/og-commandmail-en.png
layout: provider
mcp_servers:
- description: Official hosted MCP server for Command Mail (FYN Labs LLC). Streamable HTTP with OAuth; the docs say every agent uses the same operations through hosted MCP with OAuth, local MCP (via the CLI, `comman
  name: Command Mail MCP Server
  slug: command-mail-mcp-server
modified: '2026-11-04'
name: Command Mail
nav: Providers
network: true
overview: 'Command Mail is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, AI Agents, MCP, and Inbox.


  Command Mail''s developer surface includes CLI, authentication, documentation, getting-started guide, support, signup flow, and 25 more developer resources.'
plans:
- name: Command Mail Plans Pricing
  plan_count: 4
  slug: commandmail-app-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: Command Mail Rate Limits
  slug: commandmail-app-rate-limits
scopes:
- name: Command Mail Scopes
  scope_count: 5
  slug: commandmail-app-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 33.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.53
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.5
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Command Mail Authentication
  slug: commandmail-app-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Command Mail Domain Security
  slug: commandmail-app-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: commandmail-organize
  slug: commandmail-app-organize
  url: https://artifacts.apis.io/commandmail-app/skills/commandmail-app-organize.md
slug: commandmail-app
tags:
- Company
- Email
- AI Agents
- MCP
- Inbox
- Productivity
- Automation
website: https://commandmail.app/
---

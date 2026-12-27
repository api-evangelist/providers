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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
  score: 26.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server that exposes a user's indexed AI coding session history to assistants, with 68 tools (33 registered by default, all with CHAT_RECALL_MCP_PROFILE=full) grouped as resume and cold start (reca
  name: chat-recall MCP Server
  slug: chat-recall-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/chatrecall-dev/plans/chatrecall-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chatrecall-dev-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/chatrecall-dev/cli/chatrecall-dev-cli.yml
  title: ''
  type: CLI
  url: cli/chatrecall-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/chatrecall-dev/changelog/chatrecall-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chatrecall-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/chatrecall-dev/conventions/chatrecall-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chatrecall-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chatrecall-dev/authentication/chatrecall-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chatrecall-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chatrecall-dev/scopes/chatrecall-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chatrecall-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/chatrecall-dev/lifecycle/chatrecall-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chatrecall-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chatrecall-dev/conformance/chatrecall-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chatrecall-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chatrecall-dev/llms/chatrecall-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chatrecall-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/chatrecall-dev/well-known/chatrecall-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chatrecall-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/chatrecall-dev/well-known/chatrecall-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chatrecall-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/chatrecall-dev/hosts/chatrecall-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chatrecall-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/chatrecall-dev/integrations/chatrecall-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chatrecall-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chatrecall-dev/vendors/chatrecall-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chatrecall-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/chatrecall-dev/packages/chatrecall-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/chatrecall-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/chatrecall-dev/packages/chatrecall-dev-packages.yml
  title: ''
  type: Packages
  url: packages/chatrecall-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/chatrecall-dev/security/chatrecall-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chatrecall-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chatrecall-dev/security/chatrecall-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatrecall-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chatrecall.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://chatrecall.dev/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://chatrecall.dev/how-it-works/
- group: agent
  title: ''
  type: MCPServer
  url: https://chatrecall.dev/mcp/
- group: other
  title: ''
  type: SelfHosting
  url: https://chatrecall.dev/self-hosting/
- group: commercial
  title: ''
  type: Pricing
  url: https://chatrecall.dev/pricing/
- group: start
  title: ''
  type: Login
  url: https://chatrecall.dev/app
- group: auth
  title: ''
  type: Security
  url: https://chatrecall.dev/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chatrecall.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chatrecall.dev/privacy/
- group: other
  title: ''
  type: RSSFeed
  url: https://chatrecall.dev/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/munhq
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/munhq/chat-recall
- group: commercial
  href: https://artifacts.apis.io/chatrecall-dev/terms/chatrecall-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chatrecall-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chatrecall-dev/privacy/chatrecall-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chatrecall-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chatrecall-dev/eligibility/chatrecall-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chatrecall-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chatrecall-dev/ai-preferences/chatrecall-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chatrecall-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chatrecall-dev/data-license/chatrecall-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chatrecall-dev-data-license.yml
created: '2026-11-03'
description: chat-recall (chatrecall.dev) is a memory, secrets and findings layer for AI coding assistants. Its CLI (npx chat-recall init) indexes the sessions, plans and notes written by tools such as Claude Code, Codex, OpenCode, Antigravity and Cursor into one searchable history, redacting passwords and API keys on the user's own machine before anything is uploaded. It surfaces leaked secrets, ranked code findings and tracked tasks, and exposes the history to agents through an MCP server (recall_search, recall_smart_resume, recall_kg_query and more). It can be self-hosted free from the open-source munhq/chat-recall repository, or hosted by chat-recall on Solo and Team plans.
image: https://chatrecall.dev/og-card.png
layout: provider
mcp_servers:
- description: ''
  name: chat-recall MCP Server
  slug: https-chatrecall-dev-mcp
modified: '2026-11-03'
name: chat-recall
nav: Providers
network: true
overview: 'chat-recall is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Coding Assistants, Developer Tools, MCP, and Memory.


  chat-recall''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, and 30 more developer resources.'
plans:
- name: chat-recall Plans Pricing
  plan_count: 5
  slug: chatrecall-dev-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: chat-recall Rate Limits
  slug: chatrecall-dev-rate-limits
scopes:
- name: chat-recall Scopes
  scope_count: 4
  slug: chatrecall-dev-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 39.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.41
  coverage:
    artifact_dirs: 25
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chatrecall-dev/chatrecall-dev-2026-12-08T195842.png
security:
- kind: authentication
  name: chat-recall Authentication
  slug: chatrecall-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: chat-recall Domain Security
  slug: chatrecall-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: chat-recall Vulnerability Disclosure
  slug: chatrecall-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: chatrecall-dev
tags:
- Company
- AI Coding Assistants
- Developer Tools
- MCP
- Memory
- Search
- Secret Scanning
- Self-Hosted
- Open Source
website: https://chatrecall.dev/
---

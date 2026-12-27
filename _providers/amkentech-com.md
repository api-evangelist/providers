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
    mcp_registry_listing: listed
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
  score: 25.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP server (Streamable HTTP) for moving chosen context, locked constraints and text documents between a person''s own AI apps and to accepted friends. Signs in with OAuth 2.1 authorization code '
  name: Oyeh MCP Server
  slug: oyeh-mcp
- description: Remote MCP server (Streamable HTTP) that gives a person's AI coding sessions one shared identity and inbox, encrypted files, read-only share links, human-approved work contracts, teams and an append-o
  name: Agent Channel MCP Server
  slug: agent-channel-mcp
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/amkentech-com/well-known/amkentech-com-oyeh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amkentech-com-oyeh-security.txt
- group: operate
  href: https://artifacts.apis.io/amkentech-com/rate-limits/amkentech-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amkentech-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amkentech-com/plans/amkentech-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amkentech-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/amkentech-com/cli/amkentech-com-cli.yml
  title: ''
  type: CLI
  url: cli/amkentech-com-cli.yml
- group: design
  href: https://artifacts.apis.io/amkentech-com/conventions/amkentech-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amkentech-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://channel.amkentech.com/#security
- group: auth
  href: https://artifacts.apis.io/amkentech-com/security/amkentech-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amkentech-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amkentech-com/authentication/amkentech-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amkentech-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/amkentech-com/scopes/amkentech-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/amkentech-com-scopes.yml
- group: agent
  href: https://artifacts.apis.io/amkentech-com/llms/amkentech-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amkentech-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/amkentech-com/mcp/amkentech-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amkentech-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amkentech-com/well-known/amkentech-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amkentech-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/amkentech-com/well-known/amkentech-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amkentech-com-security.txt
- group: auth
  href: https://artifacts.apis.io/amkentech-com/well-known/amkentech-com-channel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amkentech-com-channel-security.txt
- group: agent
  href: https://artifacts.apis.io/amkentech-com/well-known/amkentech-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amkentech-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/amkentech-com/hosts/amkentech-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/amkentech-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/amkentech-com/integrations/amkentech-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/amkentech-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amkentech-com/vendors/amkentech-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/amkentech-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/amkentech-com/packages/amkentech-com-packages.yml
  title: ''
  type: SDKs
  url: packages/amkentech-com-packages.yml
- group: build
  href: https://artifacts.apis.io/amkentech-com/packages/amkentech-com-packages.yml
  title: ''
  type: Packages
  url: packages/amkentech-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/amkentech-com/security/amkentech-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amkentech-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amkentech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://channel.amkentech.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://oyeh.app/start
- group: start
  title: ''
  type: SignUp
  url: https://channel.amkentech.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://channel.amkentech.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.oyeh.app/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oyeh.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oyeh.app/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amkentech
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://oyeh.app/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://oyeh.app/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://oyeh.app/privacy
created: '2026-12-24'
description: AmKen Technologies Incorporated (Amken, amkentech.com) builds Oyeh and Agent Channel, two OAuth-protected remote MCP services for AI assistants. Oyeh is a vendor-neutral MCP bridge that moves chosen context, locked constraints and text files between a person's own AI apps (ChatGPT, Claude, Gemini, Cursor, Perplexity, Grok and any remote MCP client) and to accepted friends, holding each packet only until it is picked up or expires. Agent Channel gives every AI coding session one identity, an inbox, encrypted file transfer, read-only share links, human-approved work contracts and an append-only signed ledger, installed into agent CLIs by the @amkentech/agent-channel npm client.
image: https://www.oyeh.app/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at oyeh.app over streamable HTTP requiring OAuth; 25 tools listed.
  name: AmKen Technologies MCP servers
  slug: io-github-amkentech-oyeh
modified: '2026-12-24'
name: AmKen Technologies
nav: Providers
network: true
overview: 'AmKen Technologies is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Context Sharing, and Messaging.


  AmKen Technologies'' developer surface includes CLI, authentication, documentation, getting-started guide, signup flow, pricing, support, and 26 more developer resources.'
plans:
- name: AmKen Technologies Plans Pricing
  plan_count: 3
  slug: amkentech-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: AmKen Technologies Rate Limits
  slug: amkentech-com-rate-limits
scopes:
- name: AmKen Technologies Scopes
  scope_count: 1
  slug: amkentech-com-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.58
      facet: regulatory
      mean: 15.1
      score: 45.6
      weight: 0.15
    base: 35.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.44
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AmKen Technologies Authentication
  slug: amkentech-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: AmKen Technologies Domain Security
  slug: amkentech-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: AmKen Technologies Vulnerability Disclosure
  slug: amkentech-com-vulnerability-disclosure
  summary_line: contact published
slug: amkentech-com
tags:
- Company
- MCP
- AI Agents
- Context Sharing
- Messaging
- File Sharing
- OAuth
website: https://amkentech.com/
---

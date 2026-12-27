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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Model Context Protocol server that lets agent apps design in the Onlook desktop app. The desktop app serves it on loopback (http://127.0.0.1:47820/mcp) while open; an experimental hosted cloud connect
  name: Onlook MCP
  slug: onlook-mcp
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/onlook/mcp/onlook-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onlook-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/onlook/plans/onlook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onlook-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/onlook/changelog/onlook-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onlook-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/onlook-dev/onlook/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/onlook/security/onlook-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onlook-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onlook/authentication/onlook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onlook-authentication.yml
- group: auth
  href: https://artifacts.apis.io/onlook/scopes/onlook-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/onlook-scopes.yml
- group: agent
  href: https://artifacts.apis.io/onlook/llms/onlook-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onlook-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/onlook/llms/onlook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onlook-llms.txt
- group: other
  href: https://artifacts.apis.io/onlook/a2a/onlook-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/onlook-a2a.yml
- group: agent
  href: https://artifacts.apis.io/onlook/well-known/onlook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onlook-well-known.yml
- group: other
  href: https://artifacts.apis.io/onlook/hosts/onlook-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onlook-hosts.yml
- group: build
  href: https://artifacts.apis.io/onlook/integrations/onlook-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onlook-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/onlook/vendors/onlook-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onlook-vendors.yml
- group: build
  href: https://artifacts.apis.io/onlook/packages/onlook-packages.yml
  title: ''
  type: SDKs
  url: packages/onlook-packages.yml
- group: build
  href: https://artifacts.apis.io/onlook/packages/onlook-packages.yml
  title: ''
  type: Packages
  url: packages/onlook-packages.yml
- group: company
  title: ''
  type: Website
  url: https://onlook.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.onlook.com/start/welcome
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.onlook.com/start/quickstart-codebase
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onlook-dev
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/onlook-dev/onlook
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onlook.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onlook.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onlook.com/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://www.onlook.com/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.onlook.com/help/contact
- group: operate
  title: ''
  type: FAQ
  url: https://docs.onlook.com/help/faq
- group: auth
  href: https://artifacts.apis.io/onlook/security/onlook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onlook-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.onlook.com/privacy-policy
created: '2026-12-23'
description: 'Onlook (On Off, Inc.) makes a free, open-source (Apache-2.0) desktop editor for designers and visual engineers: it runs a team''s real codebase on a canvas on Mac or Windows, an AI agent (Claude Code or ChatGPT, under the user''s own subscription) changes the code on request, and the result goes to engineers as a GitHub pull request. Agent apps can drive Onlook through Onlook MCP, served locally by the desktop app and, experimentally, through a hosted OAuth-protected endpoint at mcp.onlook.com.'
image: https://www.onlook.com/og/seal.jpg
layout: provider
mcp_servers:
- description: 'Onlook MCP lets an agent app (Claude Code, ChatGPT Codex, Hermes Agent, Antigravity, Claude on claude.ai) design in the Onlook desktop app. Two documented ways in: the desktop app itself runs an HTTP '
  name: Onlook MCP
  slug: onlook-mcp
modified: '2026-12-23'
name: Onlook
nav: Providers
network: true
overview: 'Onlook is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Tools, Design Tools, Web Prototyping, MCP, and Open Source.


  Onlook''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, engineering blog, support, and 22 more developer resources.'
plans:
- name: Onlook Plans Pricing
  plan_count: 2
  slug: onlook-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Onlook Rate Limits
  slug: onlook-rate-limits
scopes:
- name: Onlook Scopes
  scope_count: 4
  slug: onlook-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 15.1
      score: 39.3
      weight: 0.15
    base: 29.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.67
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Onlook Authentication
  slug: onlook-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Onlook Domain Security
  slug: onlook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Onlook Vulnerability Disclosure
  slug: onlook-vulnerability-disclosure
  summary_line: contact published
slug: onlook
tags:
- Developer Tools
- Design Tools
- Web Prototyping
- MCP
- Open Source
- AI Agents
- Visual Editor
website: https://onlook.com/
---

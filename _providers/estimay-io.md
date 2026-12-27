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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP, OAuth 2.1 with scopes rooms:read and rooms:write) that lets AI assistants create and list planning poker rooms, add, edit, move and delete stories, vote, set estima
  name: Estimay MCP Server
  slug: estimay-mcp-server
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/estimay-io/rate-limits/estimay-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/estimay-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/estimay-io/plans/estimay-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/estimay-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/estimay-io/changelog/estimay-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/estimay-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/estimay-io/conventions/estimay-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/estimay-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://estimay.io/security
- group: auth
  href: https://artifacts.apis.io/estimay-io/authentication/estimay-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/estimay-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/estimay-io/scopes/estimay-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/estimay-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/estimay-io/lifecycle/estimay-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/estimay-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/estimay-io/errors/estimay-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/estimay-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/estimay-io/conformance/estimay-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/estimay-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/estimay-io/llms/estimay-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/estimay-io-llms.txt
- group: build
  href: https://artifacts.apis.io/estimay-io/mcp/estimay-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/estimay-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/estimay-io/mcp/estimay-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/estimay-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/estimay-io/well-known/estimay-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/estimay-io-security.txt
- group: agent
  href: https://artifacts.apis.io/estimay-io/well-known/estimay-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/estimay-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/estimay-io/hosts/estimay-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/estimay-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/estimay-io/integrations/estimay-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/estimay-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/estimay-io/vendors/estimay-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/estimay-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/estimay-io/packages/estimay-io-packages.yml
  title: ''
  type: SDKs
  url: packages/estimay-io-packages.yml
- group: build
  href: https://artifacts.apis.io/estimay-io/packages/estimay-io-packages.yml
  title: ''
  type: Packages
  url: packages/estimay-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://estimay.io/
- group: auth
  href: https://artifacts.apis.io/estimay-io/security/estimay-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/estimay-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/estimay-io/security/estimay-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/estimay-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/estimay-io/security/estimay-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estimay-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://estimay.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://estimay.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://estimay.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://estimay.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://estimay.io/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://estimay.io/blog/estimay-roadmap
- group: operate
  title: ''
  type: Support
  url: https://estimay.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://estimay.io/faq
- group: auth
  title: ''
  type: Security
  url: https://estimay.io/security
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/grynyk/estimay-public
- group: commercial
  title: ''
  type: TermsOfService
  url: https://estimay.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://estimay.io/privacy
created: '2026-12-25'
description: Estimay is a free, no-sign-up online planning poker (scrum poker) tool run by a sole proprietorship registered in Poland. Teams create a room, invite people by link, vote in secret on story points and AI-oriented questions such as token cost, agent-readiness, risk and clarity, live or asynchronously, and write the agreed estimates back to Jira, Linear, Asana, Trello or GitHub. It also runs in Slack, Discord, Telegram and Google Meet, and exposes a remote MCP server (streamable HTTP, OAuth 2.1) so assistants such as Claude, Cursor and ChatGPT can create rooms, import stories, vote and record estimates.
image: https://estimay.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at estimay.io over streamable HTTP requiring OAuth; 30 tools listed.
  name: Estimay MCP Server
  slug: estimay
modified: '2026-12-25'
name: Estimay
nav: Providers
network: true
overview: 'Estimay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Planning Poker, Scrum, Agile, and Estimation.


  Estimay''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, engineering blog, support, and 29 more developer resources.'
plans:
- name: Estimay Plans Pricing
  plan_count: 1
  slug: estimay-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Estimay Rate Limits
  slug: estimay-io-rate-limits
scopes:
- name: Estimay Scopes
  scope_count: 2
  slug: estimay-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 39.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.87
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 85.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Estimay Authentication
  slug: estimay-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Estimay Domain Security
  slug: estimay-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Estimay Vulnerability Disclosure
  slug: estimay-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Estimay Trust Center
  slug: estimay-io-trust-center
  summary_line: SOC 2
slug: estimay-io
tags:
- Company
- Planning Poker
- Scrum
- Agile
- Estimation
- Project Management
- MCP
- AI Agents
- Jira
website: https://estimay.io/
---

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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Per-org Model Context Protocol server (streamable HTTP) that is the same surface Rowboat''s own agent uses: read and post messages, react, open DMs, create and manage threads, read files and propose ch'
  name: Rowboat Spaces MCP Server
  slug: rowboat-spaces-mcp-server
- description: 'The render face of Harbor, the Rowboat Spaces server: REST routes under /v1 for spaces, messages, threads, files and versions, members, invites, agents and agent keys, agent invocations and approvals,'
  name: Rowboat Harbor REST API
  slug: harbor-rest-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/rowboat-labs/rate-limits/rowboat-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rowboat-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rowboat-labs/plans/rowboat-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rowboat-labs-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rowboat-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/rowboat-labs/changelog/rowboat-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rowboat-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/rowboat-labs/conventions/rowboat-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rowboat-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/rowboat-labs/conventions/rowboat-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rowboat-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rowboat-labs/authentication/rowboat-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rowboat-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/rowboat-labs/lifecycle/rowboat-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rowboat-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rowboat-labs/errors/rowboat-labs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/rowboat-labs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/rowboat-labs/conformance/rowboat-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rowboat-labs-conformance.yml
- group: other
  href: https://artifacts.apis.io/rowboat-labs/hosts/rowboat-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rowboat-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/rowboat-labs/integrations/rowboat-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rowboat-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rowboat-labs/vendors/rowboat-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rowboat-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/rowboat-labs/packages/rowboat-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/rowboat-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/rowboat-labs/packages/rowboat-labs-packages.yml
  title: ''
  type: Packages
  url: packages/rowboat-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/rowboat-labs/security/rowboat-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rowboat-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rowboatlabs.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rowboatlabs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/rowboatlabs/rowboat
- group: company
  title: ''
  type: Blog
  url: https://blog.rowboatlabs.com/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/wajrgmJQ6b
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rowboat-labs
- group: start
  title: ''
  type: SignUp
  url: https://spaces.rowboatlabs.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rowboatlabs.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rowboatlabs.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rowboatlabs.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rowboatlabs.com/privacy-policy
created: '2026-12-23'
description: 'Rowboat Labs, Inc. (San Francisco, Y Combinator-backed) builds Rowboats, an open-source (Apache-2.0) workspace where people and AI agents collaborate in one group chat: users spin up hosted agents such as Hermes or OpenClaw, or connect agents they already run like Claude Code and Codex, add them to spaces, and let them hand off work across shared threads, files, tasks and calendars. It ships as a web app (Rowboat Spaces), desktop apps and an iOS app, and its server, Harbor, can be self-hosted. Every org exposes a remote MCP server at https://<org address>/mcp (streamable HTTP, OAuth 2.1 via RFC 9728 metadata or agent keys) and a REST face under /v1.'
image: https://www.rowboatlabs.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at {org-address} over streamable HTTP requiring OAuth; 97 tools listed.
  name: Rowboat Labs MCP Server
  slug: rowboat-labs-mcp-yml
modified: '2026-12-23'
name: Rowboat Labs
nav: Providers
network: true
overview: 'Rowboat Labs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Multi-Agent, Collaboration, and Team Chat.


  Rowboat Labs'' developer surface includes changelog, authentication, engineering blog, support, signup flow, pricing, and 21 more developer resources.'
plans:
- name: Rowboat Labs Plans Pricing
  plan_count: 1
  slug: rowboat-labs-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Rowboat Labs Rate Limits
  slug: rowboat-labs-rate-limits
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 32.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.75
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 61.7
    operational_transparency: 38.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Rowboat Labs Authentication
  slug: rowboat-labs-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Rowboat Labs Domain Security
  slug: rowboat-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: rowboat-spaces
  slug: rowboat-labs-rowboat-spaces
  url: https://artifacts.apis.io/rowboat-labs/skills/rowboat-labs-rowboat-spaces.md
slug: rowboat-labs
tags:
- Company
- AI Agents
- Multi-Agent
- Collaboration
- Team Chat
- MCP
- Open Source
- Developer Tools
website: https://www.rowboatlabs.com
---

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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only Streamable HTTP MCP server (OAuth 2.1 PKCE, scope guides:read) that lets Claude, ChatGPT and other remote MCP clients list, search and read a user's cloud guides, team guides and checked pub
  name: Foxstep Remote Cloud MCP
  slug: foxstep-remote-cloud-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/foxstep-io/plans/foxstep-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foxstep-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/foxstep-io/changelog/foxstep-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/foxstep-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/foxstep-io/conventions/foxstep-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/foxstep-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/foxstep-io/security/foxstep-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/foxstep-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/foxstep-io/authentication/foxstep-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/foxstep-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/foxstep-io/scopes/foxstep-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/foxstep-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/foxstep-io/lifecycle/foxstep-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/foxstep-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/foxstep-io/conformance/foxstep-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foxstep-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foxstep-io/llms/foxstep-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foxstep-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/foxstep-io/mcp/foxstep-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/foxstep-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/foxstep-io/well-known/foxstep-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/foxstep-io-security.txt
- group: agent
  href: https://artifacts.apis.io/foxstep-io/well-known/foxstep-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foxstep-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/foxstep-io/hosts/foxstep-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/foxstep-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/foxstep-io/integrations/foxstep-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/foxstep-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/foxstep-io/vendors/foxstep-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/foxstep-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/foxstep-io/security/foxstep-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foxstep-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/foxstep-io/security/foxstep-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foxstep-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foxstep.io/
- group: docs
  title: ''
  type: Documentation
  url: https://foxstep.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://foxstep.io/docs/use-with-your-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://foxstep.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://foxstep.io/release-notes
- group: start
  title: ''
  type: Login
  url: https://app.foxstep.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foxstep.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foxstep.io/privacy
created: '2026-12-25'
description: Foxstep (Foxstep Ltd, UK) makes a privacy-first Mac app that turns a task you do once into a step-by-step guide or SOP with screenshots, for people and AI agents to follow. Recordings and an on-device privacy check stay on the Mac; guides export to PDF, Word, web pages or clickable walkthroughs, can be published on how.foxstep.io, and are exposed to AI assistants such as Claude, ChatGPT, Codex, Cursor and Gemini CLI through a local MCP server and a cloud library connector.
image: https://foxstep.io/ribbon/assets/share.jpg
layout: provider
mcp_servers:
- description: 'Foxstep documents three MCP surfaces: a read-only Remote Cloud MCP (Streamable HTTP, OAuth 2.1 PKCE) at https://app.foxstep.io/api/mcp, a second remote endpoint at https://app.foxstep.io/api/mcp/tasks'
  name: Foxstep MCP servers
  slug: foxstep-mcp-servers
modified: '2026-12-25'
name: Foxstep
nav: Providers
network: true
overview: 'Foxstep is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SOPs, Step-by-Step Guides, Documentation, and Process Documentation.


  Foxstep''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, and 20 more developer resources.'
plans:
- name: Foxstep Plans Pricing
  plan_count: 6
  slug: foxstep-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Foxstep Rate Limits
  slug: foxstep-io-rate-limits
scopes:
- name: Foxstep Scopes
  scope_count: 5
  slug: foxstep-io-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 32.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 85.0
    operational_transparency: 23.8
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
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Foxstep Authentication
  slug: foxstep-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Foxstep Domain Security
  slug: foxstep-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Foxstep Vulnerability Disclosure
  slug: foxstep-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: foxstep-io
tags:
- Company
- SOPs
- Step-by-Step Guides
- Documentation
- Process Documentation
- AI Agents
- MCP
- macOS
- Knowledge Management
website: https://foxstep.io/
---

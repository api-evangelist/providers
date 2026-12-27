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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server (streamable HTTP) that lets an AI app read a user's Fantasma projects and, with the Build permission, edit templates, sections, blocks, patterns and styles, or, with the Publi
  name: Fantasma MCP Server
  slug: fantasma-mcp-server
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/fantasma-io/llms/fantasma-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fantasma-io-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fantasma-io/plans/fantasma-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fantasma-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fantasma-io/changelog/fantasma-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fantasma-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fantasma-io/conventions/fantasma-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fantasma-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fantasma-io/authentication/fantasma-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fantasma-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/fantasma-io/lifecycle/fantasma-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fantasma-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fantasma-io/conformance/fantasma-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fantasma-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fantasma-io/well-known/fantasma-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fantasma-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fantasma-io/hosts/fantasma-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fantasma-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fantasma-io/integrations/fantasma-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fantasma-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fantasma-io/vendors/fantasma-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fantasma-io-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.fantasma.io/docs/reference
- group: auth
  href: https://artifacts.apis.io/fantasma-io/security/fantasma-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fantasma-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fantasma.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fantasma.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fantasma.io/docs/collections/getting-started-71tw5
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fantasma.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.fantasma.io/app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fantasma.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fantasma.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.fantasma.io/docs/get-help-jicjg
- group: operate
  title: ''
  type: Contact
  url: https://www.fantasma.io/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.fantasma.io/docs/updates
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.fantasma.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.fantasma.io/api/mcp
  - status: 200
    url: https://fantasma.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'Fantasma is a visual builder for Ghost themes, made by Priority Vision: users design pages from blocks, patterns and shared styles on one canvas, preview them with their own Ghost content and members, then download the theme ZIP or publish it straight to their Ghost site. Fantasma runs a hosted remote MCP server so AI agents such as Claude, ChatGPT, Codex and Cursor can create, edit, preview and publish themes in a user''s projects, secured with OAuth and per-app Build and Publish permissions.'
image: https://www.fantasma.io/og?title=No-Code+Ghost+Theme+Builder%3A+Create+a+Theme+Now+%7C+Fantasma&description=Fantasma+is+a+free%2C+visual+Ghost+theme+builder.+Design+landing+pages+and+templates+with+no+code%2C+then+export+a+standard+theme+ZIP.+Start+now.
layout: provider
mcp_servers:
- description: Fantasma's hosted remote MCP server lets an AI app (Claude, ChatGPT, Codex, Cursor or any MCP client with OAuth) create, edit, preview, download and publish Ghost themes in the user's Fantasma project
  name: Fantasma MCP server
  slug: io-fantasma-mcp
modified: '2026-12-25'
name: Fantasma
nav: Providers
network: true
overview: 'Fantasma is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ghost, Themes, Website Builder, and MCP.


  Fantasma''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Fantasma Plans Pricing
  plan_count: 2
  slug: fantasma-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Fantasma Rate Limits
  slug: fantasma-io-rate-limits
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 31.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.45
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: first-party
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
  name: Fantasma Authentication
  slug: fantasma-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Fantasma Domain Security
  slug: fantasma-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fantasma-io
tags:
- Company
- Ghost
- Themes
- Website Builder
- MCP
- AI Agents
- No-Code
- Publishing
website: https://www.fantasma.io/
---

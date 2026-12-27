---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HTTP API behind Current's command-line tool and MCP server. Every request carries a Bearer token (Settings -> Agent tokens, or the one `current login` keeps). Reads are GET requests under https://join
  name: Current HTTP API
  slug: joincurrent-io-api
- description: Current's tools for agents over MCP, the same tools Current's own runs use. It's served as Streamable HTTP at https://joincurrent.io/api/mcp with a Bearer agent token in the Authorization header, or l
  name: Current MCP Server
  slug: joincurrent-io-mcp
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/joincurrent-io/well-known/joincurrent-io-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/joincurrent-io-www-security.txt
- group: commercial
  href: https://artifacts.apis.io/joincurrent-io/plans/joincurrent-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/joincurrent-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/joincurrent-io/cli/joincurrent-io-cli.yml
  title: ''
  type: CLI
  url: cli/joincurrent-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/joincurrent-io/changelog/joincurrent-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/joincurrent-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/joincurrent-io/conventions/joincurrent-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/joincurrent-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/joincurrent-io/conventions/joincurrent-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/joincurrent-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.joincurrent.io/privacy
- group: auth
  href: https://artifacts.apis.io/joincurrent-io/authentication/joincurrent-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/joincurrent-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/joincurrent-io/lifecycle/joincurrent-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/joincurrent-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/joincurrent-io/lifecycle/joincurrent-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/joincurrent-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/joincurrent-io/conformance/joincurrent-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/joincurrent-io-conformance.yml
- group: auth
  href: https://artifacts.apis.io/joincurrent-io/well-known/joincurrent-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/joincurrent-io-security.txt
- group: agent
  href: https://artifacts.apis.io/joincurrent-io/well-known/joincurrent-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/joincurrent-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/joincurrent-io/hosts/joincurrent-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joincurrent-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/joincurrent-io/integrations/joincurrent-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/joincurrent-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/joincurrent-io/vendors/joincurrent-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joincurrent-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/joincurrent-io/packages/joincurrent-io-packages.yml
  title: ''
  type: SDKs
  url: packages/joincurrent-io-packages.yml
- group: build
  href: https://artifacts.apis.io/joincurrent-io/packages/joincurrent-io-packages.yml
  title: ''
  type: Packages
  url: packages/joincurrent-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/joincurrent-io/security/joincurrent-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/joincurrent-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/joincurrent-io/security/joincurrent-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joincurrent-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joincurrent.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://joincurrent.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://joincurrent.io/developers
- group: company
  title: ''
  type: Blog
  url: https://joincurrent.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://joincurrent.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://joincurrent.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://joincurrent.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joincurrent.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joincurrent.io/privacy
- group: other
  title: ''
  type: Download
  url: https://joincurrent.io/download
created: '2026-12-17'
description: Current is a shared board where people and AI coding agents (Projects) work together on the same issues, messages and files. It runs coding agents from an iPhone, Android phone or desktop, offers free local models on your own machine, lets you bring your own model subscriptions, or pay as you go for rented machines and paid models on Current Cloud. Developers reach it through the current command-line tool, an MCP server and an HTTP API. Current is made by Undefined Software, Inc. and is backed by Y Combinator.
image: https://joincurrent.io/og-wide.jpg?v=9
layout: provider
modified: '2026-12-17'
name: Current
nav: Providers
network: true
overview: 'Current is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Coding Agents, Developer Tools, and MCP.


  Current''s developer surface includes CLI, changelog, authentication, documentation, engineering blog, pricing, support, and 23 more developer resources.'
plans:
- name: Current Plans Pricing
  plan_count: 4
  slug: joincurrent-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Current Rate Limits
  slug: joincurrent-io-rate-limits
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    base: 34.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.63
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.3
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 78.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Current Authentication
  slug: joincurrent-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Current Domain Security
  slug: joincurrent-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Current Vulnerability Disclosure
  slug: joincurrent-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: joincurrent-io
tags:
- Company
- AI Agents
- Coding Agents
- Developer Tools
- MCP
- Project Management
- CLI
- Y Combinator
website: https://joincurrent.io
---

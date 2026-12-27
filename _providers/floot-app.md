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
  - rate-limits
  - security
  - sandbox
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
- description: 'Remote MCP server (streamable HTTP, OAuth 2.0 with PKCE and dynamic client registration) through which an AI assistant creates Floot projects, reads and writes their files, runs tests and code on the '
  name: Floot MCP Server
  slug: floot-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/floot-app/rate-limits/floot-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/floot-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/floot-app/plans/floot-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/floot-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/floot-app/changelog/floot-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/floot-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/floot-app/conventions/floot-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/floot-app-conventions.yml
- group: start
  href: https://artifacts.apis.io/floot-app/sandbox/floot-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/floot-app-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://floot.com/docs/platform/security-testing
- group: auth
  href: https://artifacts.apis.io/floot-app/authentication/floot-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/floot-app-authentication.yml
- group: operate
  href: https://artifacts.apis.io/floot-app/lifecycle/floot-app-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/floot-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/floot-app/lifecycle/floot-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/floot-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/floot-app/errors/floot-app-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/floot-app-error-codes.yml
- group: design
  href: https://artifacts.apis.io/floot-app/conformance/floot-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/floot-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/floot-app/llms/floot-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/floot-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/floot-app/well-known/floot-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/floot-app-security.txt
- group: agent
  href: https://artifacts.apis.io/floot-app/well-known/floot-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/floot-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/floot-app/hosts/floot-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/floot-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/floot-app/integrations/floot-app-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/floot-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/floot-app/vendors/floot-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/floot-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/floot-app/security/floot-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/floot-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/floot-app/security/floot-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/floot-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://floot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://floot.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://floot.com/docs/getting-started/how-floot-works
- group: company
  title: ''
  type: Blog
  url: https://floot.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://floot.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://floot.com/pricing
- group: start
  title: ''
  type: Login
  url: https://floot.com/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://floot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://floot.com/privacy
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/sUFNJ3FW8G
- group: other
  title: ''
  type: Subprocessors
  url: https://floot.com/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://floot.com/docs/platform/security-and-data
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://floot.com/privacy
created: '2026-12-23'
description: 'Floot (Floot, Inc.) turns a plain-language description into a deployed full-stack app: a React and TypeScript frontend, serverless TypeScript endpoints, a Postgres database, authentication, file storage, email, Stripe payments and Shippo shipping, hosted on Floot''s AWS infrastructure with a live URL, and publishable as native iOS and Android apps. Building happens through Floot''s remote MCP server, which any MCP client (Claude, ChatGPT, Cursor, VS Code) connects to over OAuth to create, edit, test and publish projects. Published apps are served from subdomains of floot.app; apps there (such as the VIA Router agent that first surfaced this record via the A2A registry) are built and operated by Floot''s customers, not by Floot.'
image: https://floot.com/_og/en?v=bad41be45c69fbbe
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.floot.com over streamable HTTP requiring OAuth; 65 tools listed.
  name: Floot MCP Server
  slug: floot
modified: '2026-12-23'
name: Floot
nav: Providers
network: true
overview: 'Floot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, App Builder, MCP, Artificial Intelligence, and Low-Code.


  Floot''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: Floot Plans Pricing
  plan_count: 4
  slug: floot-app-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Floot Rate Limits
  slug: floot-app-rate-limits
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.45
      facet: regulatory
      mean: 15.1
      score: 38.1
      weight: 0.15
    base: 40.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.51
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 85.0
    operational_transparency: 59.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Floot Authentication
  slug: floot-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Floot Domain Security
  slug: floot-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Floot Vulnerability Disclosure
  slug: floot-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: floot-app
tags:
- Company
- App Builder
- MCP
- Artificial Intelligence
- Low-Code
- Hosting
- Full-Stack
- Developer Tools
website: https://floot.com/
---

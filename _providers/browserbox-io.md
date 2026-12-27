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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Hosted remote MCP server (Streamable HTTP) that gives an AI assistant a temporary cloud browser powered by BrowserBox: create, list, inspect, interact with and end browsers, open a human viewer link, '
  name: Bumblebeez MCP Server
  slug: bumblebeez-mcp
- description: Self-hosted remote browser isolation server, installed and operated with the bbx CLI or Docker on infrastructure the customer controls. Integrators embed sessions with the <hyper-frame> custom element
  name: BrowserBox
  slug: browserbox
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/browserbox-io/rate-limits/browserbox-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/browserbox-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/browserbox-io/plans/browserbox-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/browserbox-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/browserbox-io/components/browserbox-io-components.yml
  title: ''
  type: Components
  url: components/browserbox-io-components.yml
- group: build
  href: https://artifacts.apis.io/browserbox-io/cli/browserbox-io-cli.yml
  title: ''
  type: CLI
  url: cli/browserbox-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/browserbox-io/changelog/browserbox-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/browserbox-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/browserbox-io/conventions/browserbox-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/browserbox-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/browserbox-io/conventions/browserbox-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/browserbox-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/browserbox-io/sandbox/browserbox-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/browserbox-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/browserbox-io/authentication/browserbox-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/browserbox-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/browserbox-io/scopes/browserbox-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/browserbox-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://github.com/BrowserBox/BrowserBox/releases
- group: design
  href: https://artifacts.apis.io/browserbox-io/lifecycle/browserbox-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/browserbox-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/browserbox-io/errors/browserbox-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/browserbox-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/browserbox-io/conformance/browserbox-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/browserbox-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/browserbox-io/mcp/browserbox-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/browserbox-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/browserbox-io/well-known/browserbox-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/browserbox-io-security.txt
- group: agent
  href: https://artifacts.apis.io/browserbox-io/well-known/browserbox-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/browserbox-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/browserbox-io/hosts/browserbox-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/browserbox-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/browserbox-io/integrations/browserbox-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/browserbox-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/browserbox-io/vendors/browserbox-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/browserbox-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/browserbox-io/packages/browserbox-io-packages.yml
  title: ''
  type: SDKs
  url: packages/browserbox-io-packages.yml
- group: build
  href: https://artifacts.apis.io/browserbox-io/packages/browserbox-io-packages.yml
  title: ''
  type: Packages
  url: packages/browserbox-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://browserbox.io/security
- group: auth
  href: https://artifacts.apis.io/browserbox-io/security/browserbox-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/browserbox-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/browserbox-io/security/browserbox-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/browserbox-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://browserbox.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.browserbox.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.browserbox.io/fast-start/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BrowserBox
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/BrowserBox/BrowserBox/releases
- group: commercial
  title: ''
  type: Pricing
  url: https://browserbox.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://browserbox.io/evaluate
- group: operate
  title: ''
  type: Support
  url: https://browserbox.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dosaygo.com/terms.txt.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dosaygo.com/privacy.txt.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bumblebeez.ai/developers
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bumblebeez.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://agents.browserbox.io/mcp
  - status: 200
    url: https://browserbox.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'BrowserBox is self-hosted remote browser isolation software from DOSAYGO Corporation: a full Chromium browser runs on Linux, Windows or macOS machines the customer operates and streams an interactive session to any modern browser, with policy controls for clipboard, downloads, uploads, printing and developer tools, a bbx CLI, Docker images, and an embeddable <hyper-frame> web component with a JavaScript control API. DOSAYGO also runs Bumblebeez on BrowserBox, a hosted cloud browser for AI assistants exposed as a remote Model Context Protocol server at agents.browserbox.io (Streamable HTTP with OAuth sign-in by email code, prepaid per-minute billing).'
image: https://browserbox.io/og-print-home-20261211.png
layout: provider
mcp_servers:
- description: Hosted remote MCP server that gives an AI assistant a temporary cloud browser powered by BrowserBox, operated by DOSAYGO Corporation. Listed in the official MCP Registry as ai.bumblebeez/browser.
  name: Bumblebeez MCP Server
  slug: bumblebeez-mcp-server
modified: '2026-12-24'
name: BrowserBox
nav: Providers
network: true
overview: 'BrowserBox is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Remote Browser Isolation, Browser, Security, and MCP.


  BrowserBox''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, pricing, and 30 more developer resources.'
plans:
- name: BrowserBox Plans Pricing
  plan_count: 7
  slug: browserbox-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: BrowserBox Rate Limits
  slug: browserbox-io-rate-limits
scopes:
- name: BrowserBox Scopes
  scope_count: 3
  slug: browserbox-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    base: 43.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.16
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 70.0
    operational_transparency: 64.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BrowserBox Authentication
  slug: browserbox-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: BrowserBox Domain Security
  slug: browserbox-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: BrowserBox Vulnerability Disclosure
  slug: browserbox-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: browserbox-io
tags:
- Company
- Remote Browser Isolation
- Browser
- Security
- MCP
- AI Agents
- Self-Hosted
- Web Components
website: https://browserbox.io/
---

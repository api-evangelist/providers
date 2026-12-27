---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server that lets an external AI agent work on WeWeb projects: create and edit pages, elements and components, manage the design system, variables, formulas and workflows,'
  name: WeWeb MCP Server
  slug: weweb-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/wewebio/plans/wewebio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wewebio-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/wewebio/cli/wewebio-cli.yml
  title: ''
  type: CLI
  url: cli/wewebio-cli.yml
- group: operate
  href: https://artifacts.apis.io/wewebio/changelog/wewebio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wewebio-changelog.yml
- group: design
  href: https://artifacts.apis.io/wewebio/conventions/wewebio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wewebio-conventions.yml
- group: design
  href: https://artifacts.apis.io/wewebio/conventions/wewebio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wewebio-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wewebio/authentication/wewebio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wewebio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wewebio/scopes/wewebio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wewebio-scopes.yml
- group: design
  href: https://artifacts.apis.io/wewebio/lifecycle/wewebio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wewebio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wewebio/conformance/wewebio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wewebio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wewebio/llms/wewebio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wewebio-llms.txt
- group: agent
  href: https://artifacts.apis.io/wewebio/mcp/wewebio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wewebio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wewebio/well-known/wewebio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wewebio-well-known.yml
- group: other
  href: https://artifacts.apis.io/wewebio/hosts/wewebio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wewebio-hosts.yml
- group: build
  href: https://artifacts.apis.io/wewebio/integrations/wewebio-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wewebio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wewebio/vendors/wewebio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wewebio-vendors.yml
- group: build
  href: https://artifacts.apis.io/wewebio/packages/wewebio-packages.yml
  title: ''
  type: SDKs
  url: packages/wewebio-packages.yml
- group: build
  href: https://artifacts.apis.io/wewebio/packages/wewebio-packages.yml
  title: ''
  type: Packages
  url: packages/wewebio-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.weweb.io/
- group: auth
  title: ''
  type: Security
  url: https://www.weweb.io/security
- group: auth
  href: https://artifacts.apis.io/wewebio/security/wewebio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wewebio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wewebio/security/wewebio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wewebio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.weweb.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.weweb.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.weweb.io/
- group: company
  title: ''
  type: Blog
  url: https://www.weweb.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.weweb.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/weweb-assets
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/weweb-team
- group: commercial
  title: ''
  type: Pricing
  url: https://pricing.weweb.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.weweb.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terms.weweb.io/
- group: operate
  title: ''
  type: Support
  url: https://www.weweb.io/support
- group: operate
  title: ''
  type: Community
  url: https://community.weweb.io/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.weweb.io/sign-up
- group: learn
  title: ''
  type: Training
  url: https://academy.weweb.io/
- group: build
  title: ''
  type: Integrations
  url: https://www.weweb.io/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://dpa.weweb.io/
- group: other
  title: ''
  type: DataResidency
  url: https://www.weweb.io/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://dpa.weweb.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://privacy.weweb.io/
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.weweb.io/security
created: '2026-12-24'
description: WeWeb (WeWeb Inc., backed by Y Combinator) is a full-stack AI application builder that teams use to build internal tools, portals, client portals and dashboards visually, with a built-in backend (tables, API endpoint workflows, auth, storage, scheduled tasks), 70+ data integrations, code export and self-hosting. For agents it runs the WeWeb MCP Server, a remote OAuth-protected MCP endpoint that lets ChatGPT, Claude, Cursor, Codex and other clients build and edit WeWeb projects; developers extend the editor with custom coded Vue components through the @weweb/cli toolchain.
image: https://cdn.prod.website-files.com/62e9199d4976608473849e5a/67fd342bbad71b76dd1f9228_favicon-black-256.webp
layout: provider
mcp_servers:
- description: 'Official remote MCP server that lets an external AI agent (ChatGPT, Claude, Cursor, VS Code, Codex, Antigravity) build and edit WeWeb projects: pages and elements, design system, variables and formula'
  name: WeWeb MCP Server
  slug: weweb-mcp-server
modified: '2026-12-24'
name: WeWeb
nav: Providers
network: true
overview: 'WeWeb is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, No-Code, Low-Code, Application Builder, and Internal Tools.


  WeWeb''s developer surface includes CLI, changelog, authentication, documentation, engineering blog, pricing, support, and 34 more developer resources.'
plans:
- name: WeWeb Plans Pricing
  plan_count: 10
  slug: wewebio-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: WeWeb Rate Limits
  slug: wewebio-rate-limits
scopes:
- name: WeWeb Scopes
  scope_count: 1
  slug: wewebio-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.57
      facet: regulatory
      mean: 15.1
      score: 58.9
      weight: 0.15
    base: 41.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.47
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: WeWeb Authentication
  slug: wewebio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: WeWeb Domain Security
  slug: wewebio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: WeWeb Trust Center
  slug: wewebio-trust-center
  summary_line: trust center published
slug: wewebio
tags:
- Company
- No-Code
- Low-Code
- Application Builder
- Internal Tools
- MCP
- AI Agents
- Backend-as-a-Service
website: https://www.weweb.io/
---

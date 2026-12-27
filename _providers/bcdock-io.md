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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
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
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The public Platform API behind the BCDock portal, CLI, CI pipelines and agents: create, inspect, hibernate, resume and delete Business Central sandbox environments, publish AL extensions, read billing'
  name: BCDock Platform API
  slug: bcdock-platform-api
- description: Remote Model Context Protocol server (streamable HTTP) that lets Claude, GitHub Copilot in VS Code and Copilot Studio list, create, hibernate, resume and delete Business Central sandboxes and read bil
  name: BCDock MCP Server
  slug: bcdock-mcp-server
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/bcdock-io/rate-limits/bcdock-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bcdock-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bcdock-io/plans/bcdock-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bcdock-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/bcdock-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/bcdock-io/cli/bcdock-io-cli.yml
  title: ''
  type: CLI
  url: cli/bcdock-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/bcdock-io/changelog/bcdock-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bcdock-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/bcdock-io/conventions/bcdock-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bcdock-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/bcdock-io/conventions/bcdock-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bcdock-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bcdock-io/security/bcdock-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bcdock-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bcdock-io/authentication/bcdock-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bcdock-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bcdock-io/scopes/bcdock-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bcdock-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/bcdock-io/lifecycle/bcdock-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bcdock-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bcdock-io/lifecycle/bcdock-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bcdock-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bcdock-io/errors/bcdock-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bcdock-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/bcdock-io/conformance/bcdock-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bcdock-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bcdock-io/llms/bcdock-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bcdock-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/bcdock-io/well-known/bcdock-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bcdock-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bcdock-io/hosts/bcdock-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bcdock-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bcdock-io/integrations/bcdock-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bcdock-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bcdock-io/vendors/bcdock-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bcdock-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/bcdock-io/packages/bcdock-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bcdock-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bcdock-io/packages/bcdock-io-packages.yml
  title: ''
  type: Packages
  url: packages/bcdock-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/bcdock-io/security/bcdock-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bcdock-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bcdock-io/security/bcdock-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bcdock-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bcdock-io/security/bcdock-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bcdock-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bcdock.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bcdock.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bcdock.io/quickstart/portal/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bcdock.io/cli/reference/bcdock/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bcdock
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/bcdock/cli
- group: commercial
  title: ''
  type: Pricing
  url: https://bcdock.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://bcdock.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.bcdock.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bcdock.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bcdock.io/legal/privacy-policy
- group: operate
  title: ''
  type: FAQ
  url: https://bcdock.io/faq
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/bcdock/cli/blob/main/CHANGELOG.md
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.bcdock.io/security/account-deletion/
- group: other
  title: ''
  type: DataResidency
  url: https://bcdock.io/security
created: '2026-12-24'
description: BCDock, run by Shiro Systems Pty Ltd, is a managed Microsoft Dynamics 365 Business Central sandbox platform for BC consultants, trainers, sales engineers and developers. Users pick a BC version and country and get a sandbox at its own HTTPS URL in about 15 minutes, hibernate it between uses and resume it later. The portal, the open-source bcdock CLI, CI pipelines (a GitHub Action and AL-Go integration) and AI agents all drive the same public Platform API, and BCDock serves a remote MCP server at api.bcdock.io for Claude and GitHub Copilot. Sandbox use only, not for production data.
image: https://bcdock.io/apple-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.bcdock.io requiring OAuth; 9 tools listed.
  name: BCDock MCP server
  slug: bcdock-mcp-server
modified: '2026-12-24'
name: BCDock
nav: Providers
network: true
overview: 'BCDock is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Business Central, Microsoft Dynamics 365, Sandbox, Developer Tools, and CLI.


  BCDock''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, pricing, and 32 more developer resources.'
plans:
- name: BCDock Plans Pricing
  plan_count: 5
  slug: bcdock-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: BCDock Rate Limits
  slug: bcdock-io-rate-limits
scopes:
- name: BCDock Scopes
  scope_count: 4
  slug: bcdock-io-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.57
      facet: regulatory
      mean: 15.1
      score: 52.2
      weight: 0.15
    base: 42.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.55
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BCDock Authentication
  slug: bcdock-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: BCDock Domain Security
  slug: bcdock-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: BCDock Vulnerability Disclosure
  slug: bcdock-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: BCDock Trust Center
  slug: bcdock-io-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: bcdock-io-agents
  slug: bcdock-io-agents
  url: https://artifacts.apis.io/bcdock-io/skills/bcdock-io-agents.md
- name: bcdock
  slug: bcdock-io-bcdock
  url: https://artifacts.apis.io/bcdock-io/skills/bcdock-io-bcdock.md
slug: bcdock-io
tags:
- Business Central
- Microsoft Dynamics 365
- Sandbox
- Developer Tools
- CLI
- MCP
- ERP
- CI/CD
- Company
website: https://bcdock.io/
---

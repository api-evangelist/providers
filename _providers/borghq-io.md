---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Official remote MCP server (Streamable HTTP) for Odin: list, triage, assign, discuss and retest security findings, link fix pull requests, read PR reviews, pentests and assets, work the attack surface'
  name: Odin MCP
  slug: odin-mcp
- description: 'Public, no-sign-in MCP server over the Odin documentation: searches the docs and reads whole pages with read-only commands. It cannot see or change anything in an Odin account.'
  name: Odin Docs MCP
  slug: odin-docs-mcp
artifact_total: 12
common:
- group: auth
  title: ''
  type: Security
  url: https://odin.borghq.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/borghq-io/security/borghq-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/borghq-io-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/borghq-io/plans/borghq-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/borghq-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/borghq-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/borghq-io/cli/borghq-io-cli.yml
  title: ''
  type: CLI
  url: cli/borghq-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/borghq-io/changelog/borghq-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/borghq-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/borghq-io/conventions/borghq-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/borghq-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/borghq-io/authentication/borghq-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/borghq-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/borghq-io/scopes/borghq-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/borghq-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/borghq-io/lifecycle/borghq-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/borghq-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/borghq-io/conformance/borghq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/borghq-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/borghq-io/llms/borghq-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/borghq-io-llms.txt
- group: other
  href: https://artifacts.apis.io/borghq-io/a2a/borghq-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/borghq-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/borghq-io/well-known/borghq-io-odin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/borghq-io-odin-security.txt
- group: agent
  href: https://artifacts.apis.io/borghq-io/well-known/borghq-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/borghq-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/borghq-io/hosts/borghq-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/borghq-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/borghq-io/integrations/borghq-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/borghq-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/borghq-io/vendors/borghq-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/borghq-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/borghq-io/packages/borghq-io-packages.yml
  title: ''
  type: SDKs
  url: packages/borghq-io-packages.yml
- group: build
  href: https://artifacts.apis.io/borghq-io/packages/borghq-io-packages.yml
  title: ''
  type: Packages
  url: packages/borghq-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/borghq-io/security/borghq-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/borghq-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/borghq-io/security/borghq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/borghq-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://borghq.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.borghq.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.borghq.io/get-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.borghq.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.borghq.io/resources/changelog
- group: start
  title: ''
  type: Login
  url: https://odin.borghq.io/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://odin.borghq.io/auth/sign-up?offer=pr-review-trial
- group: commercial
  title: ''
  type: Pricing
  url: https://www.borghq.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.borghq.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.borghq.io/legal/terms-of-service
- group: company
  title: ''
  type: Newsroom
  url: https://www.borghq.io/press
- group: build
  title: ''
  type: Integrations
  url: https://www.borghq.io/integrations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BorgHQ
- group: operate
  title: ''
  type: StatusPage
  url: https://status.borghq.io/
- group: other
  title: ''
  type: Subprocessors
  url: https://odin.borghq.io/legal/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.borghq.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.borghq.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.borghq.io/mcp
  - status: 401
    url: https://odin.borghq.io/api/mcp
  - status: 200
    url: https://borghq.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Borg (Borg Security AS, Trondheim, Norway) builds Odin, a security platform that runs AI pentests that read source code and prove exploitable issues, reviews every pull request for security issues on GitHub, Azure DevOps, Bitbucket Cloud and GitLab, watches the internet-facing attack surface, checks vulnerable dependencies and triages HackerOne reports. Findings move through statuses until a fix is retested. Agents work with Odin through an official remote MCP server (OAuth or API key), a WebMCP surface in the browser, and a public docs MCP server; Odin publishes no REST API reference or OpenAPI.
image: https://www.borghq.io/social/home.png
layout: provider
mcp_servers:
- description: 'Official remote MCP server for Odin, Borg''s security platform: read and update findings, work the Needs-you list, PR reviews, pentests, attack surface and integrations, acting within the connecting us'
  name: Odin MCP
  slug: odin
- description: ''
  name: Borg MCP Server
  slug: borghq-io-docs-mcp-tools-list-json
modified: '2026-12-24'
name: Borg
nav: Providers
network: true
overview: 'Borg is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Penetration Testing, Code Review, and Attack Surface Management.


  Borg''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, signup flow, and 32 more developer resources.'
plans:
- name: Borg Plans Pricing
  plan_count: 2
  slug: borghq-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Borg Rate Limits
  slug: borghq-io-rate-limits
scopes:
- name: Borg Scopes
  scope_count: 4
  slug: borghq-io-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.12
      facet: regulatory
      mean: 15.1
      score: 55.9
      weight: 0.15
    base: 39.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.09
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 86.7
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Borg Authentication
  slug: borghq-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Borg Domain Security
  slug: borghq-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Borg Vulnerability Disclosure
  slug: borghq-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Borg Trust Center
  slug: borghq-io-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: borg
  slug: borghq-io-odin
  url: https://artifacts.apis.io/borghq-io/skills/borghq-io-odin.md
slug: borghq-io
tags:
- Company
- Security
- Penetration Testing
- Code Review
- Attack Surface Management
- Vulnerability Management
- MCP
- AI Agents
- DevSecOps
website: https://borghq.io/
---

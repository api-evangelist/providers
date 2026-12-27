---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP, OAuth 2.0 sign-in) that lets AI assistants plug pages and apps into a Cloudgrid grid, pick up, pull or collaborate on existing entities, change v
  name: Cloudgrid MCP Server
  slug: cloudgrid-mcp-server
artifact_total: 13
asyncapis:
- description: ''
  name: Cloudgrid Io Webhooks
  slug: cloudgrid-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/cloudgrid-io/rate-limits/cloudgrid-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudgrid-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudgrid-io/plans/cloudgrid-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudgrid-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cloudgrid-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cloudgrid-io/asyncapi/cloudgrid-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloudgrid-io-webhooks.yml
- group: build
  href: https://artifacts.apis.io/cloudgrid-io/cli/cloudgrid-io-cli.yml
  title: ''
  type: CLI
  url: cli/cloudgrid-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/cloudgrid-io/changelog/cloudgrid-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudgrid-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cloudgrid-io/conventions/cloudgrid-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudgrid-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cloudgrid-io/security/cloudgrid-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cloudgrid-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudgrid-io/authentication/cloudgrid-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudgrid-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudgrid-io/scopes/cloudgrid-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloudgrid-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/cloudgrid-io/lifecycle/cloudgrid-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudgrid-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudgrid-io/conformance/cloudgrid-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudgrid-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudgrid-io/llms/cloudgrid-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudgrid-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudgrid-io/llms/cloudgrid-io-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudgrid-io-site-llms.txt
- group: auth
  href: https://artifacts.apis.io/cloudgrid-io/well-known/cloudgrid-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cloudgrid-io-security.txt
- group: agent
  href: https://artifacts.apis.io/cloudgrid-io/well-known/cloudgrid-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudgrid-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudgrid-io/hosts/cloudgrid-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cloudgrid-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloudgrid-io/integrations/cloudgrid-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cloudgrid-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudgrid-io/vendors/cloudgrid-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cloudgrid-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cloudgrid-io/packages/cloudgrid-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudgrid-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudgrid-io/packages/cloudgrid-io-packages.yml
  title: ''
  type: Packages
  url: packages/cloudgrid-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/cloudgrid-io/security/cloudgrid-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudgrid-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudgrid-io/security/cloudgrid-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudgrid-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudgrid.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudgrid.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloudgrid.io/yaml/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudgrid.io/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://cloudgrid.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudgrid-io
- group: commercial
  title: ''
  type: Pricing
  url: https://cloudgrid.io/pricing
- group: start
  title: ''
  type: Login
  url: https://my.cloudgrid.io/?door=invite-member&action=login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudgrid.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudgrid.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloudgrid.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloudgrid.io/
- group: company
  title: ''
  type: About
  url: https://cloudgrid.io/company
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cloudgrid.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://cloudgrid.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://cloudgrid.io/privacy
created: '2026-12-24'
description: 'Cloudgrid (styled CloudGrid in its docs; Cloudgrid Inc.) is a managed live runtime for things built with AI: a page, game, app or agent is "plugged" into a grid and goes live at a shareable URL with a managed database, cache, disk, object storage, vector search, cron and a key-free AI gateway included. It is driven by the grid CLI (@cloudgrid-io/cli), an MCP server offered both as a hosted Streamable HTTP endpoint at mcp.cloudgrid.io with OAuth sign-in and as a local stdio package, and agent skills for Claude Code, Cursor and Codex. Apps and agents are described by a cloudgrid.yaml file.'
image: https://cloudgrid.io/og/default.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cloudgrid.io over streamable HTTP requiring OAuth; 38 tools listed.
  name: Cloudgrid MCP Server
  slug: io-github-cloudgrid-io-mcp
modified: '2026-12-24'
name: Cloudgrid
nav: Providers
network: true
overview: 'Cloudgrid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hosting, Deployment, Runtime, and MCP.


  The Cloudgrid catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Cloudgrid''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 32 more developer resources.'
plans:
- name: Cloudgrid Plans Pricing
  plan_count: 2
  slug: cloudgrid-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Cloudgrid Rate Limits
  slug: cloudgrid-io-rate-limits
scopes:
- name: Cloudgrid Scopes
  scope_count: 1
  slug: cloudgrid-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.76
      facet: regulatory
      mean: 15.1
      score: 53.5
      weight: 0.15
    base: 53.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.82
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 65.1
    discoverability: 85.0
    operational_transparency: 69.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cloudgrid Authentication
  slug: cloudgrid-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cloudgrid Domain Security
  slug: cloudgrid-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cloudgrid Vulnerability Disclosure
  slug: cloudgrid-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: brainstorm
  slug: cloudgrid-io-brainstorm
  url: https://artifacts.apis.io/cloudgrid-io/skills/cloudgrid-io-brainstorm.md
- name: build
  slug: cloudgrid-io-build
  url: https://artifacts.apis.io/cloudgrid-io/skills/cloudgrid-io-build.md
- name: sites
  slug: cloudgrid-io-sites
  url: https://artifacts.apis.io/cloudgrid-io/skills/cloudgrid-io-sites.md
- name: using-cloudgrid
  slug: cloudgrid-io-using-cloudgrid
  url: https://artifacts.apis.io/cloudgrid-io/skills/cloudgrid-io-using-cloudgrid.md
slug: cloudgrid-io
tags:
- Company
- Hosting
- Deployment
- Runtime
- MCP
- AI Agents
- CLI
- Developer Tools
- Platform-as-a-Service
website: https://cloudgrid.io/
---

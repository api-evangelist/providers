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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public, read-only registry protocol of static JSON documents at https://kubb.dev/registry, listing reviewed Kubb plugins, adapters and parsers (GET <base>/index.json for every extension, GET <base>/<o
  name: Kubb Extension Registry API
  slug: kubb-extension-registry-api
- description: Kubb Studio web IDE at kubb.studio, which the kubb CLI (kubb studio / kubb studio snapshot) and the Docker agent connect to with a --url defaulting to https://kubb.studio and, for snapshots, an organi
  name: Kubb Studio
  slug: kubb-studio
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/kubb-studio/plans/kubb-studio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kubb-studio-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/kubb-studio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/kubb-studio/cli/kubb-studio-cli.yml
  title: ''
  type: CLI
  url: cli/kubb-studio-cli.yml
- group: operate
  href: https://artifacts.apis.io/kubb-studio/changelog/kubb-studio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kubb-studio-changelog.yml
- group: design
  href: https://artifacts.apis.io/kubb-studio/conventions/kubb-studio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kubb-studio-conventions.yml
- group: start
  href: https://artifacts.apis.io/kubb-studio/sandbox/kubb-studio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kubb-studio-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/kubb-studio/security/kubb-studio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kubb-studio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kubb-studio/authentication/kubb-studio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kubb-studio-authentication.yml
- group: design
  href: https://artifacts.apis.io/kubb-studio/lifecycle/kubb-studio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kubb-studio-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/kubb-studio/mcp/kubb-studio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kubb-studio-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kubb-studio/well-known/kubb-studio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kubb-studio-security.txt
- group: auth
  href: https://artifacts.apis.io/kubb-studio/well-known/kubb-studio-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kubb-studio-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/kubb-studio/well-known/kubb-studio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kubb-studio-well-known.yml
- group: other
  href: https://artifacts.apis.io/kubb-studio/hosts/kubb-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kubb-studio-hosts.yml
- group: build
  href: https://artifacts.apis.io/kubb-studio/integrations/kubb-studio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kubb-studio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kubb-studio/vendors/kubb-studio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kubb-studio-vendors.yml
- group: build
  href: https://artifacts.apis.io/kubb-studio/packages/kubb-studio-packages.yml
  title: ''
  type: SDKs
  url: packages/kubb-studio-packages.yml
- group: build
  href: https://artifacts.apis.io/kubb-studio/packages/kubb-studio-packages.yml
  title: ''
  type: Packages
  url: packages/kubb-studio-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.kubb.studio/
- group: start
  title: ''
  type: GettingStarted
  url: https://kubb.dev/docs/5.x/tutorials/quickstart
- group: auth
  href: https://artifacts.apis.io/kubb-studio/security/kubb-studio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kubb-studio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kubb-studio/security/kubb-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kubb-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kubb.studio/
- group: docs
  title: ''
  type: Documentation
  url: https://kubb.dev/docs/5.x/integrations/studio
- group: commercial
  title: ''
  type: Pricing
  url: https://kubb.studio/pricing
- group: other
  title: ''
  type: Features
  url: https://kubb.studio/features
- group: start
  title: ''
  type: Login
  url: https://kubb.studio/login
- group: start
  title: ''
  type: SignUp
  url: https://kubb.studio/login?redirect=/agents
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kubb.studio/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kubb.studio/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kubb.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kubb-labs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/kubb-labs/kubb
- group: build
  title: ''
  type: GitHubAction
  url: https://github.com/kubb-labs/action
- group: other
  title: ''
  type: DockerImage
  url: https://hub.docker.com/r/kubblabs/kubb-agent
- group: company
  title: ''
  type: Blog
  url: https://kubb.dev/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/shfBFeczrm
- group: other
  title: ''
  type: Sponsor
  url: https://github.com/sponsors/stijnvanhulle
- group: commercial
  href: https://artifacts.apis.io/kubb-studio/terms/kubb-studio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kubb-studio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kubb-studio/privacy/kubb-studio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kubb-studio-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/kubb-studio/data-license/kubb-studio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kubb-studio-data-license.yml
created: '2026-11-06'
description: Kubb Studio is the web IDE for Kubb, the open-source code generator maintained by Kubb Labs (kubb-labs on GitHub). It turns an API specification (OpenAPI 2.0, 3.0 and 3.1) into TypeScript types, API clients, TanStack Query and SWR hooks, Zod schemas, MSW/Faker mocks, Cypress tests and MCP servers, and lets teams review every generated change as a diff before shipping from CI. Generation runs on the customer's own machines via a self-hosted agent (Docker image kubblabs/kubb-agent) and a GitHub Action, with skills for Claude Code, Cursor and Codex; the service is hosted in Europe and is free to start.
image: https://kubb.studio/apple-touch-icon.png
json_schemas:
- name: Kubb Registry Record
  property_count: 10
  slug: kubb-studio-registry-record
layout: provider
mcp_servers:
- description: Official local Model Context Protocol server shipped inside the `kubb` CLI (npm package `kubb`, 5.16.0 at time of writing) and started with `kubb mcp`. It uses the stdio transport, so an MCP client la
  name: Kubb MCP Server
  slug: kubb-mcp-server
modified: '2026-11-06'
name: Kubb Studio
nav: Providers
network: true
overview: 'Kubb Studio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Code Generation, OpenAPI, TypeScript, and SDK Generation.


  Kubb Studio''s developer surface includes CLI, changelog, sandbox, authentication, getting-started guide, documentation, pricing, and 34 more developer resources.'
plans:
- name: Kubb Studio Plans Pricing
  plan_count: 4
  slug: kubb-studio-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Kubb Studio Rate Limits
  slug: kubb-studio-rate-limits
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 45.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.01
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.0
    catalog_earned_first_party: 12.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 14.3
    developer_ergonomics: 79.1
    discoverability: 66.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kubb-studio/kubb-studio-2026-12-08T223539.png
security:
- kind: authentication
  name: Kubb Studio Authentication
  slug: kubb-studio-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Kubb Studio Domain Security
  slug: kubb-studio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kubb Studio Vulnerability Disclosure
  slug: kubb-studio-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: config
  slug: kubb-studio-config
  url: https://artifacts.apis.io/kubb-studio/skills/kubb-studio-config.md
- name: output
  slug: kubb-studio-output
  url: https://artifacts.apis.io/kubb-studio/skills/kubb-studio-output.md
slug: kubb-studio
tags:
- Company
- Code Generation
- OpenAPI
- TypeScript
- SDK Generation
- Developer Tools
- API Client
- Zod
- TanStack Query
- Mocking
website: https://kubb.studio/
---

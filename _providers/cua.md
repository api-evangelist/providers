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
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The gRPC contract of cua-spacesd, the in-Space daemon that agents and clients drive, covering system and capability reporting, guest processes and filesystem, computer input and screenshots, windows, '
  name: Cua Spaces Environment gRPC API (cua.env.v1)
  slug: cua-spacesd-env-api
- description: The gRPC contract of the cua daemon that manages Spaces and sandboxes on a user's own machines, covering spaces, sandboxes, shares, pools, builds, checkpoints, fork batches, egress, resources, runtime
  name: Cua Daemon gRPC API (cua.daemon.v1)
  slug: cua-daemon-api
- description: The local HTTP API that `lume serve` exposes for creating, running, inspecting, cloning, updating and deleting macOS and Linux virtual machines, managing images, configuration and logs, alongside Lume
  name: Lume HTTP API
  slug: lume-http-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/cua/plans/cua-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cua-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cua/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/cua/cli/cua-cli.yml
  title: ''
  type: CLI
  url: cli/cua-cli.yml
- group: operate
  href: https://artifacts.apis.io/cua/changelog/cua-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cua-changelog.yml
- group: design
  href: https://artifacts.apis.io/cua/conventions/cua-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cua-conventions.yml
- group: design
  href: https://artifacts.apis.io/cua/conventions/cua-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cua-conventions.yml
- group: start
  href: https://artifacts.apis.io/cua/sandbox/cua-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cua-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/trycua/cua/blob/main/.github/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/cua/authentication/cua-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cua-authentication.yml
- group: operate
  href: https://artifacts.apis.io/cua/lifecycle/cua-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cua-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cua/lifecycle/cua-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cua-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cua/errors/cua-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cua-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cua/conformance/cua-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cua-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cua/llms/cua-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cua-llms.txt
- group: agent
  href: https://artifacts.apis.io/cua/mcp/cua-driver-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cua-driver-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cua/well-known/cua-spaces-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cua-spaces-security.txt
- group: auth
  href: https://artifacts.apis.io/cua/well-known/cua-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cua-security.txt
- group: agent
  href: https://artifacts.apis.io/cua/well-known/cua-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cua-well-known.yml
- group: other
  href: https://artifacts.apis.io/cua/hosts/cua-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cua-hosts.yml
- group: build
  href: https://artifacts.apis.io/cua/integrations/cua-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cua-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cua/vendors/cua-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cua-vendors.yml
- group: build
  href: https://artifacts.apis.io/cua/packages/cua-packages.yml
  title: ''
  type: SDKs
  url: packages/cua-packages.yml
- group: build
  href: https://artifacts.apis.io/cua/packages/cua-packages.yml
  title: ''
  type: Packages
  url: packages/cua-packages.yml
- group: auth
  href: https://artifacts.apis.io/cua/security/cua-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cua-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cua/security/cua-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cua-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cua.ai
- group: docs
  title: ''
  type: Documentation
  url: https://cua.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cua.ai/docs/lume/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://cua.ai/docs/spaces/quickstart
- group: company
  title: ''
  type: Blog
  url: https://cua.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://cua.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://cua.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://cua.ai/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cua.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trycua
- group: start
  title: ''
  type: Login
  url: https://app.cua.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cua.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cua.ai/privacy-policy
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/mVnXXpdE85
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/cua-ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/trycua
created: '2026-12-14'
description: Cua (Cua AI, Inc., a Y Combinator-backed company) builds infrastructure that gives AI agents their own computers. Its Cua Spaces product combines a team's own machines into one shared pool that people and agents use together, running on hardware the customer owns rather than rented cloud capacity, so users can watch agents work and step in when needed. Cua also publishes open-source tooling on GitHub, including the Cua Driver and Lume, a virtualization tool with its own documented reference.
image: https://cua.ai/_spaces/img/og/spaces-card-2026-11b.jpg
layout: provider
mcp_servers:
- description: Cua Driver serves its tools over stdio with `cua-driver mcp` on macOS, Linux and Windows, so an agent can drive native apps in the background. Every tool also runs from the shell as `cua-driver <tool>
  name: Cua Driver MCP server (cua-driver mcp)
  slug: cua-driver-mcp-server-cua-driver-mcp
modified: '2026-12-14'
name: Cua
nav: Providers
network: true
overview: 'Cua is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Computer Use, Virtualization, and Open Source.


  Cua''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 34 more developer resources.'
plans:
- name: Cua Plans Pricing
  plan_count: 5
  slug: cua-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Cua Rate Limits
  slug: cua-rate-limits
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    base: 51.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.8
  coverage:
    artifact_dirs: 22
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 23.4
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 76.7
    discoverability: 78.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cua Authentication
  slug: cua-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Cua Domain Security
  slug: cua-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cua Vulnerability Disclosure
  slug: cua-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: cua-driver
  slug: cua-driver
  url: https://artifacts.apis.io/cua/skills/cua-driver.md
- name: gui-automation
  slug: cua-gui-automation
  url: https://artifacts.apis.io/cua/skills/cua-gui-automation.md
- name: cua-sandboxes
  slug: cua-sandboxes
  url: https://artifacts.apis.io/cua/skills/cua-sandboxes.md
- name: cua-spaces
  slug: cua-spaces
  url: https://artifacts.apis.io/cua/skills/cua-spaces.md
- name: supercomputer
  slug: cua-supercomputer
  url: https://artifacts.apis.io/cua/skills/cua-supercomputer.md
- name: cua-volume
  slug: cua-volume
  url: https://artifacts.apis.io/cua/skills/cua-volume.md
slug: cua
tags:
- Company
- AI Agents
- Computer Use
- Virtualization
- Open Source
- Developer Tools
- Infrastructure
website: https://cua.ai
---

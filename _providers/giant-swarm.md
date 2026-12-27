---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Giant Swarm''s platform API is a Kubernetes API that operates on each customer management cluster, offering custom resources (Cluster API clusters, App Platform apps, catalogs, policies) to create and '
  name: Giant Swarm Platform API
  slug: platform-api
- description: The Giant Swarm Observability Platform API imports and exports metrics, logs and traces through upstream-compatible endpoints (Prometheus remote write and query API, Loki push and query API, Tempo/OTL
  name: Giant Swarm Observability Platform API
  slug: observability-platform-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/giant-swarm/plans/giant-swarm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/giant-swarm-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/giant-swarm/cli/giant-swarm-cli.yml
  title: ''
  type: CLI
  url: cli/giant-swarm-cli.yml
- group: operate
  href: https://artifacts.apis.io/giant-swarm/changelog/giant-swarm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/giant-swarm-changelog.yml
- group: design
  href: https://artifacts.apis.io/giant-swarm/conventions/giant-swarm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/giant-swarm-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.giantswarm.io/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/giant-swarm/authentication/giant-swarm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/giant-swarm-authentication.yml
- group: design
  href: https://artifacts.apis.io/giant-swarm/lifecycle/giant-swarm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/giant-swarm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/giant-swarm/conformance/giant-swarm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/giant-swarm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/giant-swarm/llms/giant-swarm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/giant-swarm-llms.txt
- group: agent
  href: https://artifacts.apis.io/giant-swarm/mcp/giant-swarm-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/giant-swarm-mcp.yml
- group: auth
  href: https://artifacts.apis.io/giant-swarm/well-known/giant-swarm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/giant-swarm-security.txt
- group: auth
  href: https://artifacts.apis.io/giant-swarm/well-known/giant-swarm-giantswarm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/giant-swarm-giantswarm-security.txt
- group: agent
  href: https://artifacts.apis.io/giant-swarm/well-known/giant-swarm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/giant-swarm-well-known.yml
- group: other
  href: https://artifacts.apis.io/giant-swarm/hosts/giant-swarm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/giant-swarm-hosts.yml
- group: other
  href: https://artifacts.apis.io/giant-swarm/vendors/giant-swarm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/giant-swarm-vendors.yml
- group: build
  href: https://artifacts.apis.io/giant-swarm/packages/giant-swarm-packages.yml
  title: ''
  type: SDKs
  url: packages/giant-swarm-packages.yml
- group: build
  href: https://artifacts.apis.io/giant-swarm/packages/giant-swarm-packages.yml
  title: ''
  type: Packages
  url: packages/giant-swarm-packages.yml
- group: auth
  href: https://artifacts.apis.io/giant-swarm/security/giant-swarm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/giant-swarm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/giant-swarm/security/giant-swarm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giant-swarm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://giantswarm.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.giantswarm.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.giantswarm.io/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.giantswarm.io/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://docs.giantswarm.io/support/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.giantswarm.io/changes/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.giantswarm.io/overview/developer-portal/
- group: company
  title: ''
  type: Blog
  url: https://www.giantswarm.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/giantswarm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.giantswarm.io/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.giantswarm.io/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/giant-swarm/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/GiantSwarm
- group: other
  href: https://artifacts.apis.io/giant-swarm/privacy/giant-swarm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/giant-swarm-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/giantswarm/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/giantswarm/agent-platform-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/giantswarm/agent-skills-proposal
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/giantswarm/kubectl-gs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/giantswarm/agentlab
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/giantswarm/agent-platform
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/giantswarm/spec-driven-development
created: '2026-10-18'
description: Giant Swarm offers a curated, managed platform engineering stack built on Kubernetes, providing battle-tested components for fleet management, observability, security, networking, connectivity, a developer portal, AI/agent platforms and application management across hybrid and multi-cloud environments. Its documentation covers getting started guides, tutorials, an API and CLI reference, support and training, and changes and releases.
image: https://www.giantswarm.io/hubfs/raw_assets/public/loom-2026/images/og/giant-swarm-default-og.jpg
layout: provider
mcp_servers:
- description: Giant Swarm's Agent Platform exposes its customers' management clusters to AI agents through Muster, an MCP aggregator that sits in front of mcp-kubernetes (one per management cluster) and other downs
  name: Giant Swarm Muster MCP server
  slug: giant-swarm-muster-mcp-server
modified: '2026-10-18'
name: Giant Swarm
nav: Providers
network: true
overview: 'Giant Swarm is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Kubernetes, Platform Engineering, Cloud-Native, and Observability.


  Giant Swarm''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 33 more developer resources.'
plans:
- name: Giant Swarm Plans Pricing
  plan_count: 1
  slug: giant-swarm-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Giant Swarm Rate Limits
  slug: giant-swarm-rate-limits
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 35.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.35
  coverage:
    artifact_dirs: 25
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 78.4
    discoverability: 78.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/giant-swarm/giant-swarm-2026-11-03T132816.png
security:
- kind: authentication
  name: Giant Swarm Authentication
  slug: giant-swarm-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Giant Swarm Domain Security
  slug: giant-swarm-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Giant Swarm Vulnerability Disclosure
  slug: giant-swarm-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: giant-swarm
tags:
- Company
- Kubernetes
- Platform Engineering
- Cloud-Native
- Observability
- Developer Platform
- Multi-Cloud
website: https://giantswarm.io
---

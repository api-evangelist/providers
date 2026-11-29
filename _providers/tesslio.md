---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 132
  human_in_the_loop: 1
  name: tessl.io Agentic Access
  operation_count: 257
  slug: tesslio-agentic-access
  summary_line: 257 operations · 132 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Admin-scoped API keys for support tooling.
  name: tessl.io Admin Keys API
  slug: tesslio-admin-keys-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Agent and hosted-execution log uploads.
  name: tessl.io Agent Logs API
  slug: tesslio-agent-logs-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Workspace and organization API keys.
  name: tessl.io API Keys API
  slug: tesslio-api-keys-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Workspace badge generation.
  name: tessl.io Badges API
  slug: tesslio-badges-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Billing API from tessl.io — 4 operation(s) for billing.
  name: tessl.io Billing API
  slug: tesslio-billing-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Sandbox and capacity-lease scheduling.
  name: tessl.io Capacity API
  slug: tesslio-capacity-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints used by the Tessl CLI.
  name: tessl.io CLI API
  slug: tesslio-cli-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Context API from tessl.io — 3 operation(s) for context.
  name: tessl.io Context API
  slug: tesslio-context-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Curated tile lists and items.
  name: tessl.io Curated Lists API
  slug: tesslio-curated-lists-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Environments API from tessl.io — 2 operation(s) for environments.
  name: tessl.io Environments API
  slug: tesslio-environments-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Eval runs, scenarios, and solution scoring.
  name: tessl.io Evals API
  slug: tesslio-evals-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Fix Runs API from tessl.io — 4 operation(s) for fix runs.
  name: tessl.io Fix Runs API
  slug: tesslio-fix-runs-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Eval scenario generation runs.
  name: tessl.io Generation API
  slug: tesslio-generation-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The InstallPolicy API from tessl.io — 2 operation(s) for installpolicy.
  name: tessl.io InstallPolicy API
  slug: tesslio-installpolicy-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Third-party integrations (GitHub, GitLab, etc).
  name: tessl.io Integrations API
  slug: tesslio-integrations-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Launch Runs API from tessl.io — 4 operation(s) for launch runs.
  name: tessl.io Launch Runs API
  slug: tesslio-launch-runs-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The LLM API from tessl.io — 2 operation(s) for llm.
  name: tessl.io LLM API
  slug: tesslio-llm-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The ManagedProjectPolicy API from tessl.io — 1 operation(s) for managedprojectpolicy.
  name: tessl.io ManagedProjectPolicy API
  slug: tesslio-managedprojectpolicy-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The MCP API from tessl.io — 4 operation(s) for mcp.
  name: tessl.io MCP API
  slug: tesslio-mcp-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Organizations, members, and invitations.
  name: tessl.io Orgs API
  slug: tesslio-orgs-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Policy API from tessl.io — 3 operation(s) for policy.
  name: tessl.io Policy API
  slug: tesslio-policy-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Workspace projects.
  name: tessl.io Projects API
  slug: tesslio-projects-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The PublishPolicy API from tessl.io — 1 operation(s) for publishpolicy.
  name: tessl.io PublishPolicy API
  slug: tesslio-publishpolicy-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Source-control repository helpers.
  name: tessl.io Repos API
  slug: tesslio-repos-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Review Runs API from tessl.io — 3 operation(s) for review runs.
  name: tessl.io Review Runs API
  slug: tesslio-review-runs-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Reviews API from tessl.io — 3 operation(s) for reviews.
  name: tessl.io Reviews API
  slug: tesslio-reviews-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  conformant_ops: 0
  description: Search across tiles, skills, and repos.
  name: tessl.io Search API
  slug: tesslio-search-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Security Review Runs API from tessl.io — 2 operation(s) for security review runs.
  name: tessl.io Security Review Runs API
  slug: tesslio-security-review-runs-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The SkillInventory API from tessl.io — 24 operation(s) for skillinventory.
  name: tessl.io SkillInventory API
  slug: tesslio-skillinventory-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  conformant_ops: 0
  description: Skill discovery, reviews, and security checks.
  name: tessl.io Skills API
  slug: tesslio-skills-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: The Tasks API from tessl.io — 8 operation(s) for tasks.
  name: tessl.io Tasks API
  slug: tesslio-tasks-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  conformant_ops: 1
  description: Tile catalog, versions, and metadata.
  name: tessl.io Tiles API
  slug: tesslio-tiles-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: User accounts and identity.
  name: tessl.io Users API
  slug: tesslio-users-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  description: Background workflow executions and repository workflow configs.
  name: tessl.io Workflows API
  slug: tesslio-workflows-api
- baseURL: https://api.tessl.io
  baseurl_source: declared
  conformant_ops: 1
  description: Workspaces and workspace membership.
  name: tessl.io Workspaces API
  slug: tesslio-workspaces-api
artifact_total: 79
collections:
- collection_type: open
  name: Tessl Admin Keys API
  slug: open-tesslio-admin-keys-api
- collection_type: open
  name: Tessl Admin Keys Agent Logs API
  slug: open-tesslio-agent-logs-api
- collection_type: open
  name: Tessl Admin Keys API Keys API
  slug: open-tesslio-api-keys-api
- collection_type: open
  name: Tessl Admin Keys Badges API
  slug: open-tesslio-badges-api
- collection_type: open
  name: Tessl Admin Keys Billing API
  slug: open-tesslio-billing-api
- collection_type: open
  name: Tessl Admin Keys Capacity API
  slug: open-tesslio-capacity-api
- collection_type: open
  name: Tessl Admin Keys CLI API
  slug: open-tesslio-cli-api
- collection_type: open
  name: Tessl Admin Keys Context API
  slug: open-tesslio-context-api
- collection_type: open
  name: Tessl Admin Keys Curated Lists API
  slug: open-tesslio-curated-lists-api
- collection_type: open
  name: Tessl Admin Keys Environments API
  slug: open-tesslio-environments-api
- collection_type: open
  name: Tessl Admin Keys Evals API
  slug: open-tesslio-evals-api
- collection_type: open
  name: Tessl Admin Keys Fix Runs API
  slug: open-tesslio-fix-runs-api
- collection_type: open
  name: Tessl Admin Keys Generation API
  slug: open-tesslio-generation-api
- collection_type: open
  name: Tessl Admin Keys InstallPolicy API
  slug: open-tesslio-installpolicy-api
- collection_type: open
  name: Tessl Admin Keys Integrations API
  slug: open-tesslio-integrations-api
- collection_type: open
  name: Tessl Admin Keys Launch Runs API
  slug: open-tesslio-launch-runs-api
- collection_type: open
  name: Tessl Admin Keys LLM API
  slug: open-tesslio-llm-api
- collection_type: open
  name: Tessl Admin Keys ManagedProjectPolicy API
  slug: open-tesslio-managedprojectpolicy-api
- collection_type: open
  name: Tessl Admin Keys MCP API
  slug: open-tesslio-mcp-api
- collection_type: open
  name: Tessl Admin Keys Orgs API
  slug: open-tesslio-orgs-api
- collection_type: open
  name: Tessl Admin Keys Policy API
  slug: open-tesslio-policy-api
- collection_type: open
  name: Tessl Admin Keys Projects API
  slug: open-tesslio-projects-api
- collection_type: open
  name: Tessl Admin Keys PublishPolicy API
  slug: open-tesslio-publishpolicy-api
- collection_type: open
  name: Tessl Admin Keys Repos API
  slug: open-tesslio-repos-api
- collection_type: open
  name: Tessl Admin Keys Search API
  slug: open-tesslio-search-api
- collection_type: open
  name: Tessl Admin Keys SkillInventory API
  slug: open-tesslio-skillinventory-api
- collection_type: open
  name: Tessl Admin Keys Skills API
  slug: open-tesslio-skills-api
- collection_type: open
  name: Tessl Admin Keys Tasks API
  slug: open-tesslio-tasks-api
- collection_type: open
  name: Tessl Admin Keys Tiles API
  slug: open-tesslio-tiles-api
- collection_type: open
  name: Tessl Admin Keys Users API
  slug: open-tesslio-users-api
- collection_type: open
  name: Tessl Admin Keys Workflows API
  slug: open-tesslio-workflows-api
- collection_type: open
  name: Tessl Admin Keys Workspaces API
  slug: open-tesslio-workspaces-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://tessl.io/blog/feed
- group: commercial
  href: https://artifacts.apis.io/tesslio/plans/tesslio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tesslio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tesslio/capabilities/tesslio-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/tesslio-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/tesslio/openapi/_original/tesslio-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/tesslio-openapi-original.json
- group: other
  href: https://artifacts.apis.io/tesslio/overlays/tesslio-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tesslio-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/tesslio/authentication/tesslio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tesslio-authentication.yml
- group: design
  href: https://artifacts.apis.io/tesslio/conventions/tesslio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tesslio-conventions.yml
- group: design
  href: https://artifacts.apis.io/tesslio/errors/tesslio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tesslio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tesslio/data-model/tesslio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tesslio-data-model.yml
- group: design
  href: https://artifacts.apis.io/tesslio/conformance/tesslio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tesslio-conformance.yml
- group: design
  href: https://artifacts.apis.io/tesslio/lifecycle/tesslio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tesslio-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tessl.io
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.tessl.io/changelog
- group: operate
  href: https://artifacts.apis.io/tesslio/changelog/tesslio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tesslio-changelog.yml
- group: build
  href: https://artifacts.apis.io/tesslio/cli/tesslio-cli.yml
  title: ''
  type: CLI
  url: cli/tesslio-cli.yml
- group: build
  href: https://artifacts.apis.io/tesslio/packages/tesslio-packages.yml
  title: ''
  type: Packages
  url: packages/tesslio-packages.yml
- group: build
  href: https://artifacts.apis.io/tesslio/packages/tesslio-packages.yml
  title: ''
  type: SDKs
  url: packages/tesslio-packages.yml
- group: agent
  href: https://artifacts.apis.io/tesslio/mcp/tesslio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tesslio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tesslio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tesslio/agentic-access/tesslio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tesslio-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/tesslio/well-known/tesslio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tesslio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tesslio/well-known/tesslio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tesslio-security.txt
- group: auth
  href: https://artifacts.apis.io/tesslio/security/tesslio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tesslio-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://tessl.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/tesslio/security/tesslio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tesslio-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tessl.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tessl.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tessl.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.tessl.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tessl.io/introduction-to-tessl/set-up-tessl
- group: agent
  href: https://artifacts.apis.io/tesslio/llms/tesslio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tesslio-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://docs.tessl.io/support/faqs
- group: company
  title: ''
  type: Blog
  url: https://tessl.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tesslio
- group: commercial
  title: ''
  type: Pricing
  url: https://tessl.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.tessl.io
- group: start
  title: ''
  type: Registry
  url: https://tessl.io/registry
- group: company
  title: ''
  type: Website
  url: https://tessl.io
- group: other
  href: https://artifacts.apis.io/tesslio/compliance/tesslio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tesslio-compliance.yml
created: '2026-07-17'
description: Tessl is an agent-enablement platform for spec-driven and agentic software development. It provides a registry of versioned "tiles"/plugins (10,000+ library docs) and 3,000+ searchable Agent Skills, a CLI for authoring, linting, reviewing, and publishing skills and plugins, server-side quality reviews and Snyk-powered security scanning, eval/scenario tooling to prove a skill changes agent behavior, org/workspace governance with install policies, and a first-party Model Context Protocol (MCP) server plus a workspace MCP gateway so AI coding agents can discover and install the right context. Backed by Index Ventures. The public REST API (api.tessl.io) exposes 225 operations across tiles, skills, workspaces, orgs, projects, evals, and integrations.
finops:
- has_sources: true
  method: derived
  name: tessl.io Finops
  primary_unit: subscription
  service_category: ''
  slug: tesslio-finops
  template: false
image: https://cdn.sanity.io/images/ojuglg5y/production/fa12cfb35dd51f280b764adf7122a6c0f7911e12-2400x1260.png?w=1200&fit=max&auto=format
layout: provider
mcp_servers:
- description: ''
  name: tessl.io MCP Server
  slug: tesslio-mcp-yml
modified: '2026-10-06'
name: tessl.io
nav: Providers
network: true
overview: 'tessl.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Admin Keys API, Agent Logs API, API Keys API, and 32 more. Tagged areas include Company, Artificial Intelligence, Agent Enablement, Agentic Development, and Developer Tools.


  The tessl.io catalog on APIs.io includes 1 Spectral governance ruleset.


  tessl.io''s developer surface includes authentication, changelog, CLI, documentation, API reference, getting-started guide, support, and 32 more developer resources.'
plans:
- name: tessl.io Plans Pricing
  plan_count: 3
  slug: tesslio-plans-pricing
- name: tessl.io Price Estimates
  plan_count: 0
  slug: tesslio-price-estimates
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: tessl.io API Rules
  rule_count: 44
  severity_counts:
    error: 29
    hint: 0
    info: 2
    warn: 13
  slug: tesslio-rules
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 53.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.47
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 54.1
    developer_ergonomics: 73.2
    discoverability: 71.7
    operational_transparency: 45.2
  previous_composite: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 35
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/tesslio/tesslio-2026-08-17T082329.png
security:
- kind: authentication
  name: tessl.io Authentication
  slug: tesslio-authentication
  summary_line: http-bearer/apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: tessl.io Domain Security
  slug: tesslio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: tessl.io Vulnerability Disclosure
  slug: tesslio-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: tessl.io Trust Center
  slug: tesslio-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: Search and install plugins from the Tessl registry
  slug: tesslio-manage-registry-plugins
- name: Author and publish a Tessl skill
  slug: tesslio-publish-a-skill
slug: tesslio
tags:
- Company
- Artificial Intelligence
- Agent Enablement
- Agentic Development
- Developer Tools
- Skills Registry
- MCP
- Spec-Driven Development
- Code Review
- CLI
website: https://tessl.io
---

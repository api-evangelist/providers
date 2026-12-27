---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Signadot Agentic Access
  operation_count: 21
  slug: signadot-agentic-access
  summary_line: 21 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.signadot.com/api/v2
  baseurl_source: declared
  description: The Cluster API from Signadot — 5 operation(s) for cluster.
  name: Signadot Cluster API
  phrasing_intents:
  - id: list-clusters
    intent: List clusters in an organization
    question: Which clusters are registered in my Signadot organization?
  - id: remove-cluster
    intent: Remove a cluster from an organization
    question: How do I unregister a cluster from my organization?
  - id: get-cluster
    intent: Get a cluster's details
    question: What is the status of one of my clusters?
  - id: add-cluster
    intent: Add a cluster to an organization
    question: How do I register a new Kubernetes cluster with Signadot?
  - id: create-cluster-token
    intent: Create a token for a cluster
    question: How do I generate a new token to connect a cluster?
  - id: list-cluster-tokens
    intent: List a cluster's tokens
    question: Which tokens have been issued for a cluster?
  - id: delete-cluster-token
    intent: Delete a cluster token
    question: How do I revoke a cluster token?
  - id: get-cluster-token
    intent: Get a cluster token
    question: What are the details of one cluster token?
  phrasing_ops: 8
  slug: signadot-cluster-api
- baseURL: https://api.signadot.com/api/v2
  baseurl_source: declared
  description: The Orgs API from Signadot — 1 operation(s) for orgs.
  name: Signadot Orgs API
  phrasing_intents:
  - id: get-org-name
    intent: Get my organization's details
    question: What is the name of my organization?
  phrasing_ops: 1
  slug: signadot-orgs-api
- baseURL: https://api.signadot.com/api/v2
  baseurl_source: declared
  description: The ResourcePlugins API from Signadot — 2 operation(s) for resourceplugins.
  name: Signadot ResourcePlugins API
  phrasing_intents:
  - id: list-resource-plugins
    intent: List resource plugins in an org
    question: Which resource plugins are published in my Signadot org?
  - id: delete-resource-plugin
    intent: Delete a resource plugin version
    question: How do I delete an old version of a resource plugin?
  - id: get-resource-plugin
    intent: Get a resource plugin
    question: What does a specific resource plugin in my org contain?
  - id: apply-resource-plugin
    intent: Publish a new version of a resource plugin
    question: How do I publish a new version of a resource plugin in Signadot?
  phrasing_ops: 4
  slug: signadot-resourceplugins-api
- baseURL: https://api.signadot.com/api/v2
  baseurl_source: declared
  description: The RouteGroups API from Signadot — 2 operation(s) for routegroups.
  name: Signadot RouteGroups API
  phrasing_intents:
  - id: list-routegroups
    intent: List route groups in an org
    question: Which route groups exist in my Signadot org?
  - id: delete-routegroup
    intent: Delete a route group
    question: Can I delete a route group I no longer use?
  - id: get-routegroup
    intent: Get a route group
    question: What endpoints and routing key does a route group use?
  - id: apply-routegroup
    intent: Create or update a route group
    question: How do I create a new route group with endpoints?
  phrasing_ops: 4
  slug: signadot-routegroups-api
- baseURL: https://api.signadot.com/api/v2
  baseurl_source: declared
  description: The Sandboxes API from Signadot — 2 operation(s) for sandboxes.
  name: Signadot Sandboxes API
  slug: signadot-sandboxes-api
arazzos:
- description: Create a sandbox, poll it until ready to read its preview endpoints, then delete it.
  name: Create and inspect a Signadot sandbox
  slug: signadot-create-and-inspect-sandbox
artifact_total: 21
collections:
- collection_type: open
  name: Signadot Cluster API
  slug: open-signadot-cluster-api
- collection_type: open
  name: Signadot Cluster Orgs API
  slug: open-signadot-orgs-api
- collection_type: open
  name: Signadot Cluster ResourcePlugins API
  slug: open-signadot-resourceplugins-api
- collection_type: open
  name: Signadot Cluster RouteGroups API
  slug: open-signadot-routegroups-api
- collection_type: open
  name: Signadot Cluster Sandboxes API
  slug: open-signadot-sandboxes-api
common:
- group: commercial
  href: https://artifacts.apis.io/signadot/plans/signadot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signadot-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/signadot/capabilities/signadot-capability-edges.yml
  title: Signadot Business Capability Map
  type: CapabilityMap
  url: capabilities/signadot-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/signadot/overlays/signadot-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/signadot-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.signadot.com/docs/overview
- group: docs
  title: ''
  type: Documentation
  url: https://www.signadot.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://www.signadot.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.signadot.com/docs/getting-started/installation
- group: operate
  title: ''
  type: Support
  url: https://signadotcommunity.slack.com
- group: company
  title: ''
  type: Blog
  url: https://www.signadot.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signadot
- group: commercial
  title: ''
  type: Pricing
  url: https://www.signadot.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.signadot.com/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.signadot.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.signadot.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.signadot.com/
- group: operate
  href: https://artifacts.apis.io/signadot/changelog/signadot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/signadot-changelog.yml
- group: design
  href: https://artifacts.apis.io/signadot/lifecycle/signadot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/signadot-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/signadot/packages/signadot-packages.yml
  title: ''
  type: Packages
  url: packages/signadot-packages.yml
- group: build
  href: https://artifacts.apis.io/signadot/packages/signadot-packages.yml
  title: ''
  type: SDKs
  url: packages/signadot-packages.yml
- group: build
  href: https://artifacts.apis.io/signadot/cli/signadot-cli.yml
  title: ''
  type: CLI
  url: cli/signadot-cli.yml
- group: agent
  href: https://artifacts.apis.io/signadot/mcp/signadot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signadot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/signadot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/signadot/llms/signadot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signadot-llms.txt
- group: design
  href: https://artifacts.apis.io/signadot/conformance/signadot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signadot-conformance.yml
- group: auth
  href: https://artifacts.apis.io/signadot/conformance/signadot-conformance.yml
  title: ''
  type: Compliance
  url: conformance/signadot-conformance.yml
- group: design
  href: https://artifacts.apis.io/signadot/arazzo/signadot-create-and-inspect-sandbox.yml
  title: Create and inspect a Signadot sandbox
  type: Arazzo
  url: arazzo/signadot-create-and-inspect-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/signadot/agentic-access/signadot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signadot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/signadot/authentication/signadot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signadot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/signadot/security/signadot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signadot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signadot.com/
- group: commercial
  href: https://artifacts.apis.io/signadot/terms/signadot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/signadot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/signadot/privacy/signadot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/signadot-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/signadot/ai-preferences/signadot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/signadot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/signadot/data-license/signadot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/signadot-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/signadot/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/signadot/cli
created: '2026-07-17'
description: 'Signadot is a Kubernetes-native platform for validating microservices and AI-generated code changes against real dependencies before merge. Its core is environment virtualization: large numbers of lightweight ephemeral "sandboxes" spin up in seconds by routing request-level traffic to only the changed services on a shared cluster, without duplicating the whole stack. Testing capabilities — Jobs (Playwright/Cypress/k6 runners), Smart Tests (AI regression detection), and Plans (reusable validation workflows) — layer on top, and a bundled MCP server plus installable Agent Skills let coding agents (Cursor, Claude Code, Codex) provision environments and validate their own work. Signadot installs as a Kubernetes operator, integrates with service meshes and CI/CD, and exposes a REST control-plane API, a CLI, and a Go SDK.'
finops:
- has_sources: true
  method: derived
  name: Signadot Finops
  primary_unit: add-on
  service_category: ''
  slug: signadot-finops
  template: false
image: https://www.signadot.com/images/og-image.png
layout: provider
mcp_servers:
- description: 'Signadot''s Model Context Protocol server, bundled with the Signadot CLI. Exposes control-plane operations as MCP tools so MCP-compatible coding agents (Cursor, Claude Code, VS Code, Codex) can create '
  name: Signadot MCP Server
  slug: signadot
modified: '2026-07-21'
name: Signadot
nav: Providers
network: true
overview: 'Signadot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Cluster API, Orgs API, ResourcePlugins API, and 2 more. Tagged areas include Company, Developer Tools, Kubernetes, Testing, and Ephemeral Environments.


  The Signadot catalog on APIs.io includes 1 Spectral governance ruleset.


  Signadot''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Signadot Plans Pricing
  plan_count: 4
  slug: signadot-plans-pricing
- name: Signadot Price Estimates
  plan_count: 0
  slug: signadot-price-estimates
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Signadot API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 4
  slug: signadot-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.13
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 61.5
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/signadot/signadot-2026-08-17T081851.png
security:
- kind: authentication
  name: Signadot Authentication
  slug: signadot-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Signadot Domain Security
  slug: signadot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Create a sandbox and validate a change
  slug: signadot-create-sandbox-and-validate
  url: https://artifacts.apis.io/signadot/skills/signadot-create-sandbox-and-validate.md
- name: Group sandboxes with a route group
  slug: signadot-manage-routegroup
  url: https://artifacts.apis.io/signadot/skills/signadot-manage-routegroup.md
slug: signadot
tags:
- Company
- Developer Tools
- Kubernetes
- Testing
- Ephemeral Environments
- Microservices
- Preview Environments
- Agentic Development
- Continuous Integration
- Developer Experience
website: https://signadot.com/
---

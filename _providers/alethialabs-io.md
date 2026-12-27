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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 79
  human_in_the_loop: 4
  name: Alethia Agentic Access
  operation_count: 156
  slug: alethialabs-io-agentic-access
  summary_line: 156 operations · 79 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, OAuth 2.1 with dynamic client registration) that lets an AI agent read projects, jobs, plans, clusters, drift, cost and usage, change designs, sc
  name: Alethia MCP Server
  slug: alethia-mcp-server
- description: SCIM 2.0 endpoint an identity provider (Okta, Entra ID) uses to provision and deprovision an organization's members and groups, with bearer and OAuth client-credentials authentication. The base URL is
  name: Alethia SCIM API
  slug: alethia-scim-api
- baseURL: https://alethialabs.io/api
  baseurl_source: declared
  description: Members, invitations, teams, roles, access grants, SSO providers and service tokens. Administration of the organization.
  name: Alethia Access API
  slug: alethialabs-io-access-api
- baseURL: https://alethialabs.io/api
  baseurl_source: declared
  description: Who the caller is, the organizations they belong to, and the active organization's settings, billing, usage, activity, agents and receipt-signing keys.
  name: Alethia Account API
  slug: alethialabs-io-account-api
- baseURL: https://alethialabs.io/api
  baseurl_source: declared
  description: Alert rules and the notification channels they deliver to.
  name: Alethia Alerts API
  slug: alethialabs-io-alerts-api
- baseURL: https://alethialabs.io/api
  baseurl_source: declared
  description: The component kinds and the add-on catalog a design is checked against. No tenant data.
  name: Alethia Catalog API
  slug: alethialabs-io-catalog-api
- baseURL: https://alethialabs.io/api
  baseurl_source: declared
  description: The organization's classification taxonomy, and the values assigned to a resource.
  name: Alethia Classification API
  slug: alethialabs-io-classification-api
- baseURL: https://alethialabs.io/api
  baseurl_source: declared
  description: 'Connected cloud accounts: list them, read what was discovered in them, and connect, verify or disconnect one.'
  name: Alethia Cloud accounts API
  slug: alethialabs-io-cloud-accounts-api
- baseURL: https://alethialabs.io/api
  baseurl_source: declared
  description: Project clusters, and short-lived kubeconfigs for them.
  name: Alethia Clusters API
  slug: alethialabs-io-clusters-api
- baseURL: https://alethialabs.io/api
  baseurl_source: declared
  description: A project's flattened configuration, as the CLI reads and exports it.
  name: Alethia Configurations API
  slug: alethialabs-io-configurations-api
- baseURL: https://alethialabs.io/api
  baseurl_source: declared
  description: 'Plan, deploy and destroy jobs: queue one, follow it, read its logs, cancel it.'
  name: Alethia Jobs API
  slug: alethialabs-io-jobs-api
- baseURL: https://alethialabs.io/api
  baseurl_source: declared
  description: 'Projects and what is in them: environments, components, add-ons, BYO charts and IaC, the design document, and read models (cost, drift, probes, promotions, protection, staged changes).'
  name: Alethia Projects API
  slug: alethialabs-io-projects-api
- baseURL: https://alethialabs.io/api
  baseurl_source: declared
  description: Repositories at a Git provider, listed with the caller's own token for that provider.
  name: Alethia Repositories API
  slug: alethialabs-io-repositories-api
- baseURL: https://alethialabs.io/api
  baseurl_source: declared
  description: Runners that execute jobs, and the managed fleet's warm pools.
  name: Alethia Runners API
  slug: alethialabs-io-runners-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/alethialabs-io/agentic-access/alethialabs-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alethialabs-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/alethialabs-io/rate-limits/alethialabs-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alethialabs-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alethialabs-io/plans/alethialabs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alethialabs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alethialabs-io/rules/alethialabs-io-rules.yml
  title: ''
  type: Spectral
  url: rules/alethialabs-io-rules.yml
- group: design
  href: https://artifacts.apis.io/alethialabs-io/json-ld/alethialabs-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alethialabs-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/alethialabs-io/vocabulary/alethialabs-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alethialabs-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alethialabs-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alethialabs-io/data-model/alethialabs-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alethialabs-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/alethialabs-io/cli/alethialabs-io-cli.yml
  title: ''
  type: CLI
  url: cli/alethialabs-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/alethialabs-io/changelog/alethialabs-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alethialabs-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/alethialabs-io/conventions/alethialabs-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/alethialabs-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/alethialabs-io/conventions/alethialabs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alethialabs-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alethialabs-io/scopes/alethialabs-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alethialabs-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/alethialabs-io/lifecycle/alethialabs-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alethialabs-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alethialabs-io/errors/alethialabs-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/alethialabs-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/alethialabs-io/errors/alethialabs-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alethialabs-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alethialabs-io/conformance/alethialabs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alethialabs-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/alethialabs-io/overlays/alethialabs-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alethialabs-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/alethialabs-io/llms/alethialabs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alethialabs-io-llms.txt
- group: build
  href: https://artifacts.apis.io/alethialabs-io/mcp/alethialabs-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/alethialabs-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alethialabs-io/mcp/alethialabs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alethialabs-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/alethialabs-io/well-known/alethialabs-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alethialabs-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/alethialabs-io/hosts/alethialabs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alethialabs-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/alethialabs-io/integrations/alethialabs-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/alethialabs-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alethialabs-io/vendors/alethialabs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alethialabs-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/alethialabs-io/packages/alethialabs-io-packages.yml
  title: ''
  type: SDKs
  url: packages/alethialabs-io-packages.yml
- group: build
  href: https://artifacts.apis.io/alethialabs-io/packages/alethialabs-io-packages.yml
  title: ''
  type: Packages
  url: packages/alethialabs-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://alethialabs.io/security
- group: auth
  href: https://artifacts.apis.io/alethialabs-io/authentication/alethialabs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alethialabs-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alethialabs-io/security/alethialabs-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alethialabs-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/alethialabs-io/security/alethialabs-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alethialabs-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alethialabs-io/security/alethialabs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alethialabs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alethialabs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://alethialabs.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://alethialabs.io/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://alethialabs.io/docs/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://alethialabs.io/news/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://alethialabs.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alethialabs.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alethialabs.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://alethialabs.io/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://status.alethialabs.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alethialabs-io
- group: company
  title: ''
  type: Blog
  url: https://alethialabs.io/news
- group: operate
  title: ''
  type: Support
  url: https://alethialabs.io/contact
- group: other
  title: ''
  type: Subprocessors
  url: https://alethialabs.io/legal/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://alethialabs.io/privacy/requests
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://alethialabs.io/privacy
created: '2026-12-24'
description: 'Alethia (Alethia Labs, Sofia, Bulgaria) is a multi-cloud Kubernetes control plane: teams design clusters and the services around them on a canvas or in alethia.yaml, review a verified plan, and apply it to AWS, Google Cloud, Azure, Alibaba Cloud and Hetzner Cloud through a runner, with a person approving every apply and destroy. It exposes a public HTTP API used by the alethia CLI and outside agents, a remote MCP server with OAuth 2.1, a SCIM 2.0 provisioning endpoint, and an open-source AGPL-3.0 core that can be self-hosted.'
image: https://alethialabs.io/opengraph-image
json_schemas:
- name: ApplyDesignRequest
  property_count: 16
  slug: alethialabs-io-apply-design-request
- name: ClusterDetailResponse
  property_count: 4
  slug: alethialabs-io-cluster-detail-response
- name: ClustersPageResponse
  property_count: 2
  slug: alethialabs-io-clusters-page-response
- name: Job
  property_count: 23
  slug: alethialabs-io-job
- name: JobsPageResponse
  property_count: 5
  slug: alethialabs-io-jobs-page-response
- name: SourceSwitchPreviewResponse
  property_count: 1
  slug: alethialabs-io-source-switch-preview-response
jsonld:
- class_count: 120
  name: Alethialabs Io Context
  property_count: 220
  slug: alethialabs-io-context
layout: provider
mcp_servers:
- description: Official remote MCP server for the Alethia control plane (Streamable HTTP, OAuth 2.1, dynamic client registration). Tools read, design and plan; apply, destroy, release and project delete are only req
  name: Alethia MCP Server
  slug: alethia-mcp-server
modified: '2026-12-24'
name: Alethia
nav: Providers
network: true
overview: 'Alethia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Access API, Account API, Alerts API, and 11 more. Tagged areas include Company, Kubernetes, Infrastructure as Code, Multi-Cloud, and Cloud Infrastructure.


  The Alethia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alethia''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 41 more developer resources.'
plans:
- name: Alethia Plans Pricing
  plan_count: 5
  slug: alethialabs-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 9
  name: Alethia Rate Limits
  slug: alethialabs-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Alethia API Rules
  rule_count: 60
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 11
  slug: alethialabs-io-rules
scopes:
- name: Alethia Scopes
  scope_count: 9
  slug: alethialabs-io-scopes
  summary_line: 9 scopes
score:
  band: exemplar
  composite: 77.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.12
      facet: regulatory
      mean: 15.1
      score: 55.9
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 66.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.82
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 74.9
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Alethia Authentication
  slug: alethialabs-io-authentication
  summary_line: http · 4 schemes
- kind: domain-security
  name: Alethia Domain Security
  slug: alethialabs-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Alethia Vulnerability Disclosure
  slug: alethialabs-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Alethia Trust Center
  slug: alethialabs-io-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: alethia-design-a-project
  slug: alethia-design-a-project
  url: https://artifacts.apis.io/alethialabs-io/skills/alethia-design-a-project.md
- name: alethia-govern-access
  slug: alethia-govern-access
  url: https://artifacts.apis.io/alethialabs-io/skills/alethia-govern-access.md
- name: alethia-plan-and-request-apply
  slug: alethia-plan-and-request-apply
  url: https://artifacts.apis.io/alethialabs-io/skills/alethia-plan-and-request-apply.md
slug: alethialabs-io
tags:
- Company
- Kubernetes
- Infrastructure as Code
- Multi-Cloud
- Cloud Infrastructure
- DevOps
- MCP
- Platform Engineering
- Open Source
- GitOps
website: https://alethialabs.io/
---

---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 91
  human_in_the_loop: 2
  name: Pipekit Agentic Access
  operation_count: 165
  slug: pipekit-agentic-access
  summary_line: 165 operations · 91 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: The Pipekit CLI runs as a Model Context Protocol server (`pipekit mcp`, stdio by default, optional loopback Streamable HTTP) so LLM clients can list clusters, pipes and runs, read logs, submit workflo
  name: Pipekit MCP Server
  slug: pipekit-mcp-server
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Accounts API from Pipekit, for accounts.
  name: Pipekit Accounts API
  slug: pipekit-accounts-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Clusters API from Pipekit, for clusters.
  name: Pipekit Clusters API
  slug: pipekit-clusters-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Cron Workflows API from Pipekit, for cron workflows.
  name: Pipekit Cron Workflows API
  slug: pipekit-cron-workflows-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Internal API from Pipekit, for internal.
  name: Pipekit Internal API
  slug: pipekit-internal-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Invitations API from Pipekit, for invitations.
  name: Pipekit Invitations API
  slug: pipekit-invitations-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Organizations API from Pipekit, for organizations.
  name: Pipekit Organizations API
  slug: pipekit-organizations-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Permissions API from Pipekit, for permissions.
  name: Pipekit Permissions API
  slug: pipekit-permissions-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Pipes API from Pipekit, for pipes.
  name: Pipekit Pipes API
  slug: pipekit-pipes-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Private API from Pipekit, for private.
  name: Pipekit Private API
  slug: pipekit-private-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Prometheus API from Pipekit, for prometheus.
  name: Pipekit Prometheus API
  slug: pipekit-prometheus-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Registry Credentials API from Pipekit, for registry credentials.
  name: Pipekit Registry Credentials API
  slug: pipekit-registry-credentials-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Runs API from Pipekit, for runs.
  name: Pipekit Runs API
  slug: pipekit-runs-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Templates API from Pipekit, for templates.
  name: Pipekit Templates API
  slug: pipekit-templates-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Users API from Pipekit, for users.
  name: Pipekit Users API
  slug: pipekit-users-api
- baseURL: https://pipekit.io
  baseurl_source: declared
  description: The Workflows API from Pipekit, for workflows.
  name: Pipekit Workflows API
  slug: pipekit-workflows-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/pipekit/agentic-access/pipekit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pipekit-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pipekit/plans/pipekit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pipekit-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pipekit/rules/pipekit-rules.yml
  title: ''
  type: Spectral
  url: rules/pipekit-rules.yml
- group: design
  href: https://artifacts.apis.io/pipekit/json-ld/pipekit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pipekit-context.jsonld
- group: design
  href: https://artifacts.apis.io/pipekit/vocabulary/pipekit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pipekit-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pipekit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pipekit/data-model/pipekit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pipekit-data-model.yml
- group: build
  href: https://artifacts.apis.io/pipekit/cli/pipekit-cli.yml
  title: ''
  type: CLI
  url: cli/pipekit-cli.yml
- group: operate
  href: https://artifacts.apis.io/pipekit/changelog/pipekit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pipekit-changelog.yml
- group: design
  href: https://artifacts.apis.io/pipekit/conventions/pipekit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pipekit-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pipekit.io/product-security
- group: auth
  href: https://artifacts.apis.io/pipekit/security/pipekit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pipekit-trust-center.yml
- group: design
  href: https://artifacts.apis.io/pipekit/lifecycle/pipekit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pipekit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pipekit/errors/pipekit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pipekit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pipekit/conformance/pipekit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipekit-conformance.yml
- group: other
  href: https://artifacts.apis.io/pipekit/overlays/pipekit-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pipekit-rest-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pipekit/llms/pipekit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipekit-llms.txt
- group: build
  href: https://artifacts.apis.io/pipekit/mcp/pipekit-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pipekit-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pipekit/mcp/pipekit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pipekit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pipekit/well-known/pipekit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pipekit-well-known.yml
- group: other
  href: https://artifacts.apis.io/pipekit/hosts/pipekit-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pipekit-hosts.yml
- group: build
  href: https://artifacts.apis.io/pipekit/integrations/pipekit-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pipekit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pipekit/vendors/pipekit-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pipekit-vendors.yml
- group: build
  href: https://artifacts.apis.io/pipekit/packages/pipekit-packages.yml
  title: ''
  type: SDKs
  url: packages/pipekit-packages.yml
- group: build
  href: https://artifacts.apis.io/pipekit/packages/pipekit-packages.yml
  title: ''
  type: Packages
  url: packages/pipekit-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pipekit.io/
- group: auth
  href: https://artifacts.apis.io/pipekit/authentication/pipekit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipekit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pipekit/security/pipekit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipekit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pipekit.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pipekit.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pipekit.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pipekit.io/get-started
- group: company
  title: ''
  type: Blog
  url: https://pipekit.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://releases.pipekit.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pipekit
- group: start
  title: ''
  type: Login
  url: https://pipekit.io/login
- group: start
  title: ''
  type: SignUp
  url: https://pipekit.io/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://pipekit.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pipekit.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pipekit.io/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pipekit.io/
- group: auth
  title: ''
  type: Security
  url: https://pipekit.io/product-security
- group: other
  title: ''
  type: SBOM
  url: https://docs.pipekit.io/why-pipekit/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pipekit.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pipekit-io/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/pipekitio
created: '2026-12-23'
description: Pipekit is the control plane for Argo Workflows. Platform teams use it to run data and CI pipelines across multiple Kubernetes clusters from one UI or API, with unified logs, workflow metrics, SSO, multi-tenant RBAC and alerting, while the Pipekit Agent executes workflows inside the customer's own clusters. Pipekit publishes a REST API, a CLI that also runs as an MCP server, and a Python SDK, and offers a self-hosted, air-gappable control plane. Backed by Y Combinator.
image: https://cdn.prod.website-files.com/6238902a2906885e50ad26e5/631f8143889515c05ef83532_horizontal%20logo%201209.svg
json_schemas:
- name: v1alpha1.CronWorkflow
  property_count: 5
  slug: pipekit-v1alpha1-cron-workflow
- name: v1alpha1.Workflow
  property_count: 5
  slug: pipekit-v1alpha1-workflow
jsonld:
- class_count: 120
  name: Pipekit Context
  property_count: 356
  slug: pipekit-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 20 tools listed.
  name: Pipekit MCP Server
  slug: pipekit
modified: '2026-12-23'
name: Pipekit
nav: Providers
network: true
overview: 'Pipekit publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Accounts API, Clusters API, Cron Workflows API, and 13 more. Tagged areas include Company, Argo Workflows, Kubernetes, Data Pipeline, and Workflow Orchestration.


  The Pipekit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pipekit''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 39 more developer resources.'
plans:
- name: Pipekit Plans Pricing
  plan_count: 3
  slug: pipekit-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Pipekit Rate Limits
  slug: pipekit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Pipekit API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 4
  slug: pipekit-rules
score:
  band: strong
  composite: 65.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 15.1
      score: 40.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.16
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 69.2
    discoverability: 71.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 93.3
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pipekit Authentication
  slug: pipekit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pipekit Domain Security
  slug: pipekit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Pipekit Trust Center
  slug: pipekit-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: pipekit-debug-failed-run
  slug: pipekit-debug-failed-run
  url: https://artifacts.apis.io/pipekit/skills/pipekit-debug-failed-run.md
- name: pipekit-manage-cron-workflow
  slug: pipekit-manage-cron-workflow
  url: https://artifacts.apis.io/pipekit/skills/pipekit-manage-cron-workflow.md
- name: pipekit-submit-workflow
  slug: pipekit-submit-workflow
  url: https://artifacts.apis.io/pipekit/skills/pipekit-submit-workflow.md
slug: pipekit
tags:
- Company
- Argo Workflows
- Kubernetes
- Data Pipeline
- Workflow Orchestration
- CI/CD
- DevOps
- MCP
website: https://pipekit.io
---

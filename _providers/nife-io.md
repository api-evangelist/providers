---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 41.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The GraphQL API behind the Nife cloud, edge and Kubernetes deployment platform (apps, organizations, regions, clusters, deployments and related platform objects; 231 queries, 252 mutations and a subsc
  name: Nife GraphQL API
  slug: nife-io-graphql-api
- baseURL: https://api.nife.io
  baseurl_source: declared
  description: REST API for Kubernetes log management on Nife (collection configuration, log retrieval and search including LogQL, one-time and continuous collection, archive policies and jobs, S3 storage, metrics a
  name: Nife K8s Logs API
  slug: nife-io-k8s-logs-api
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/nife-io/rate-limits/nife-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nife-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nife-io/plans/nife-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nife-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nife-io/rules/nife-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nife-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nife-io/json-ld/nife-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nife-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nife-io/vocabulary/nife-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nife-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nife-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nife-io/data-model/nife-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nife-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/nife-io/cli/nife-io-cli.yml
  title: ''
  type: CLI
  url: cli/nife-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/nife-io/changelog/nife-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nife-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/nife-io/conventions/nife-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nife-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nife-io/authentication/nife-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nife-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/nife-io/lifecycle/nife-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nife-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nife-io/errors/nife-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nife-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nife-io/conformance/nife-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nife-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/nife-io/overlays/nife-io-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nife-io-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nife-io/llms/nife-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nife-io-llms.txt
- group: build
  href: https://artifacts.apis.io/nife-io/mcp/nife-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nife-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nife-io/mcp/nife-io-mcp-excel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nife-io-mcp-excel-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nife-io/well-known/nife-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nife-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nife-io/hosts/nife-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nife-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nife-io/integrations/nife-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nife-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nife-io/vendors/nife-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nife-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nife-io/packages/nife-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nife-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nife-io/packages/nife-io-packages.yml
  title: ''
  type: Packages
  url: packages/nife-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/nife-io/security/nife-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nife-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nife.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nife.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nife.io/Quick-Start/Deploy-First-App/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nife.io/K8s-Logs/API-Reference
- group: company
  title: ''
  type: Blog
  url: https://blog.nife.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nifetency
- group: start
  title: ''
  type: Login
  url: https://launch.nife.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nifeio/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCBlr6Wk9hcq2WlOnWpYu9LA
created: '2026-12-25'
description: 'Nife (Nife Labs Pte Ltd, headquartered in Singapore) builds a unified operating layer for cloud, edge and AI infrastructure: a multi-cloud deployment and edge orchestration platform for Kubernetes that deploys, manages and scales applications across AWS, Azure, GCP, DigitalOcean and edge locations from one control plane, with cloud cost visibility and a built-in AI SRE. Developers work through the Nife dashboard, the nifectl CLI and a Nife MCP server. The company also publishes MCP-Excel (com.nifetency/mcp-excel in the MCP Registry), an open-source MCP server that turns a Google Sheet into a CRM of leads, organizations, contacts and activities for MCP clients.'
image: https://nife.io/og/og-home.png
json_schemas:
- name: PostV1K8SLogsArchivePoliciesRequest
  property_count: 4
  slug: nife-io-post-v1-k8-slogs-archive-policies-request
- name: PostV1K8SLogsSearchRequest
  property_count: 4
  slug: nife-io-post-v1-k8-slogs-search-request
jsonld:
- class_count: 2
  name: Nife Io Context
  property_count: 8
  slug: nife-io-context
layout: provider
mcp_servers:
- description: 'Open-source MCP server by Nife (MCP Registry com.nifetency/mcp-excel v1.0.0, websiteUrl https://nife.io) that turns a Google Sheet into a CRM of leads, organizations, contacts and activities. FastMCP '
  name: MCP-Excel
  slug: mcp-excel
modified: '2026-12-25'
name: Nife
nav: Providers
network: true
overview: 'Nife is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including K8s Logs API, and 1 more. Tagged areas include Company, Cloud Deployment, Edge Computing, Kubernetes, and Multi-Cloud.


  The Nife catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nife''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, engineering blog, and 27 more developer resources.'
plans:
- name: Nife Plans Pricing
  plan_count: 3
  slug: nife-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Nife Rate Limits
  slug: nife-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Nife API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: nife-io-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 43.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.82
  coverage:
    artifact_dirs: 29
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 30.7
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nife Authentication
  slug: nife-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Nife Domain Security
  slug: nife-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: search-k8s-logs
  slug: nife-io-search-k8s-logs
  url: https://artifacts.apis.io/nife-io/skills/nife-io-search-k8s-logs.md
slug: nife-io
tags:
- Company
- Cloud Deployment
- Edge Computing
- Kubernetes
- Multi-Cloud
- MCP
- DevOps
- Cloud Cost Management
website: https://nife.io/
---

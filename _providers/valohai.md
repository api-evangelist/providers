---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.valohai.com/api/v0/
  baseurl_source: declared
  description: REST API giving programmatic access to Valohai platform functionality, including projects, executions, pipelines, data and deployments, for automating workflows and building integrations such as CI/CD
  name: Valohai REST API
  slug: valohai-rest-api
artifact_total: 13
common:
- group: build
  href: https://artifacts.apis.io/valohai/integrations/valohai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/valohai-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/valohai/rules/valohai-rules.yml
  title: ''
  type: Spectral
  url: rules/valohai-rules.yml
- group: design
  href: https://artifacts.apis.io/valohai/json-ld/valohai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/valohai-context.jsonld
- group: design
  href: https://artifacts.apis.io/valohai/vocabulary/valohai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/valohai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/valohai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/valohai/data-model/valohai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/valohai-data-model.yml
- group: build
  href: https://artifacts.apis.io/valohai/cli/valohai-cli.yml
  title: ''
  type: CLI
  url: cli/valohai-cli.yml
- group: operate
  href: https://artifacts.apis.io/valohai/changelog/valohai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/valohai-changelog.yml
- group: design
  href: https://artifacts.apis.io/valohai/conventions/valohai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/valohai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://valohai.com/security/
- group: auth
  href: https://artifacts.apis.io/valohai/authentication/valohai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/valohai-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.valohai.com/
- group: design
  href: https://artifacts.apis.io/valohai/lifecycle/valohai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/valohai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/valohai/errors/valohai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/valohai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/valohai/conformance/valohai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/valohai-conformance.yml
- group: other
  href: https://artifacts.apis.io/valohai/overlays/valohai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/valohai-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/valohai/llms/valohai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valohai-llms.txt
- group: build
  href: https://artifacts.apis.io/valohai/mcp/valohai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/valohai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/valohai/mcp/valohai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/valohai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/valohai/well-known/valohai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valohai-well-known.yml
- group: other
  href: https://artifacts.apis.io/valohai/hosts/valohai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/valohai-hosts.yml
- group: other
  href: https://artifacts.apis.io/valohai/vendors/valohai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/valohai-vendors.yml
- group: build
  href: https://artifacts.apis.io/valohai/packages/valohai-packages.yml
  title: ''
  type: SDKs
  url: packages/valohai-packages.yml
- group: build
  href: https://artifacts.apis.io/valohai/packages/valohai-packages.yml
  title: ''
  type: Packages
  url: packages/valohai-packages.yml
- group: auth
  href: https://artifacts.apis.io/valohai/security/valohai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/valohai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/valohai/security/valohai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valohai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valohai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.valohai.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.valohai.com/getting-started/quickstart
- group: operate
  title: ''
  type: Changelog
  url: https://docs.valohai.com/changelog
- group: build
  title: ''
  type: CLI
  url: https://docs.valohai.com/cli-commands
- group: commercial
  title: ''
  type: Pricing
  url: https://valohai.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://valohai.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/valohai
- group: start
  title: ''
  type: SignUp
  url: https://app.valohai.com/accounts/signup/trial/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://valohai.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valohai.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://valohai.com/security/
- group: company
  title: ''
  type: About
  url: https://valohai.com/company/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.valohai.com/llms.txt
created: '2026-12-24'
description: Valohai is an MLOps platform for building AI products that combine large language models and specialized models. It lets teams compare, evaluate and ship model configurations against their own data on their own cloud or on-premise infrastructure, with versioned data, pipelines, experiment tracking, distributed training, model serving and full lineage from data to deployment. The platform is API-first, exposing a REST API, a command-line client and webhook triggers for automating jobs from CI/CD and other systems.
image: https://valohai.com/assets/img/logo-og.jpg
json_schemas:
- name: GetApiV0ProjectsResponse
  property_count: 4
  slug: valohai-get-api-v0-projects-response
jsonld:
- class_count: 2
  name: Valohai Context
  property_count: 6
  slug: valohai-context
layout: provider
mcp_servers:
- description: Valohai publishes a remote MCP server for its DOCUMENTATION (hosted by GitBook, advertised in the header of https://docs.valohai.com/llms.txt and on every docs page). It searches and reads the docs; i
  name: Valohai Docs MCP Server
  slug: valohai-docs-mcp-server
modified: '2026-12-24'
name: Valohai
nav: Providers
network: true
overview: 'Valohai is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include Company, MLOps, Machine Learning, Artificial Intelligence, and LLM.


  The Valohai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Valohai''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, engineering blog, and 33 more developer resources.'
plans:
- name: Valohai Plans Pricing
  plan_count: 0
  slug: valohai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Valohai Rate Limits
  slug: valohai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Valohai API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: valohai-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    base: 42.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.55
  coverage:
    artifact_dirs: 27
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Valohai Authentication
  slug: valohai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Valohai Domain Security
  slug: valohai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Valohai Trust Center
  slug: valohai-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: valohai-deploy-endpoint
  slug: valohai-deploy-endpoint
  url: https://artifacts.apis.io/valohai/skills/valohai-deploy-endpoint.md
- name: valohai-launch-execution
  slug: valohai-launch-execution
  url: https://artifacts.apis.io/valohai/skills/valohai-launch-execution.md
- name: valohai-trigger-webhook
  slug: valohai-trigger-webhook
  url: https://artifacts.apis.io/valohai/skills/valohai-trigger-webhook.md
slug: valohai
tags:
- Company
- MLOps
- Machine Learning
- Artificial Intelligence
- LLM
- Model Training
- Pipelines
- Data Versioning
website: https://valohai.com/
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 2
  name: gpu.nz Agentic Access
  operation_count: 28
  slug: gpu-nz-agentic-access
  summary_line: 28 operations · 14 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server for AI agents to browse GPU models and offers, estimate VRAM, and rent, start, stop and destroy GPU servers on gpu.nz; catalog tools are keyless and account tools tak
  name: gpu.nz MCP Server
  slug: gpu-nz-mcp
- baseURL: https://gpu.nz/api/v1
  baseurl_source: declared
  description: Profile, balance and transactions
  name: gpu.nz Account API
  slug: gpu-nz-account-api
- baseURL: https://gpu.nz/api/v1
  baseurl_source: declared
  description: Device flow for gpunz login
  name: gpu.nz Auth API
  slug: gpu-nz-auth-api
- baseURL: https://gpu.nz/api/v1
  baseurl_source: declared
  description: GPUs, offers and templates
  name: gpu.nz Catalog API
  slug: gpu-nz-catalog-api
- baseURL: https://gpu.nz/api/v1
  baseurl_source: declared
  description: Rental, control and logs
  name: gpu.nz Instances API
  slug: gpu-nz-instances-api
- baseURL: https://gpu.nz/api/v1
  baseurl_source: declared
  description: Issue and revoke keys
  name: gpu.nz Keys API
  slug: gpu-nz-keys-api
- baseURL: https://gpu.nz/api/v1
  baseurl_source: declared
  description: Keys for server access
  name: gpu.nz Ssh API
  slug: gpu-nz-ssh-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/gpu-nz/capabilities/gpu-nz-capability-edges.yml
  title: gpu.nz Business Capability Map
  type: CapabilityMap
  url: capabilities/gpu-nz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gpu-nz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gpu-nz/agentic-access/gpu-nz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gpu-nz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gpu-nz/rate-limits/gpu-nz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gpu-nz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gpu-nz/plans/gpu-nz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gpu-nz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gpu-nz/rules/gpu-nz-rules.yml
  title: ''
  type: Spectral
  url: rules/gpu-nz-rules.yml
- group: design
  href: https://artifacts.apis.io/gpu-nz/json-ld/gpu-nz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gpu-nz-context.jsonld
- group: design
  href: https://artifacts.apis.io/gpu-nz/data-model/gpu-nz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gpu-nz-data-model.yml
- group: design
  href: https://artifacts.apis.io/gpu-nz/errors/gpu-nz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gpu-nz-problem-types.yml
- group: build
  href: https://artifacts.apis.io/gpu-nz/integrations/gpu-nz-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gpu-nz-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://gpu.nz/en/podbor
- group: design
  href: https://artifacts.apis.io/gpu-nz/vocabulary/gpu-nz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gpu-nz-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/gpu-nz/cli/gpu-nz-cli.yml
  title: ''
  type: CLI
  url: cli/gpu-nz-cli.yml
- group: design
  href: https://artifacts.apis.io/gpu-nz/conventions/gpu-nz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gpu-nz-conventions.yml
- group: design
  href: https://artifacts.apis.io/gpu-nz/conventions/gpu-nz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gpu-nz-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gpu-nz/authentication/gpu-nz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gpu-nz-authentication.yml
- group: design
  href: https://artifacts.apis.io/gpu-nz/conformance/gpu-nz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gpu-nz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gpu-nz/llms/gpu-nz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gpu-nz-llms.txt
- group: agent
  href: https://artifacts.apis.io/gpu-nz/mcp/gpu-nz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gpu-nz-mcp.yml
- group: other
  href: https://artifacts.apis.io/gpu-nz/hosts/gpu-nz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gpu-nz-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://gpu.nz/en/console/keys
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gpu.nz/en/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gpu.nz/en/pricing
- group: start
  title: ''
  type: Login
  url: https://gpu.nz/en/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gpunz
- group: docs
  title: ''
  type: APIReference
  url: https://gpu.nz/en/docs
- group: auth
  href: https://artifacts.apis.io/gpu-nz/security/gpu-nz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gpu-nz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gpu.nz/en
- group: docs
  title: ''
  type: Documentation
  url: https://gpu.nz/en/docs/api
- group: other
  href: https://artifacts.apis.io/gpu-nz/privacy/gpu-nz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gpu-nz-privacy-policy.yml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://gpu.nz/llms.txt
- group: build
  title: ''
  type: CLI
  url: https://github.com/gpunz/gpunz-cli
created: '2026-10-22'
description: gpu.nz provides on-demand GPU server rentals and graphics card access via a RESTful API. Users can browse available GPU models, pricing, and regions, then rent servers by the minute for workloads such as AI model training, rendering, and inference. The platform offers a command‑line interface and a streamable MCP endpoint for AI agents, supporting both ruble and dollar billing. Documentation includes quickstart guides, API reference, CLI usage, and integration examples for developers and AI agents.
image: https://gpu.nz/en/og?kind=home
json_schemas:
- name: ApiKeyCreated
  property_count: 9
  slug: gpu-nz-api-key-created
- name: InstanceCreate
  property_count: 13
  slug: gpu-nz-instance-create
- name: Instance
  property_count: 24
  slug: gpu-nz-instance
- name: Offer
  property_count: 17
  slug: gpu-nz-offer
- name: TemplateCreate
  property_count: 9
  slug: gpu-nz-template-create
- name: Template
  property_count: 12
  slug: gpu-nz-template
jsonld:
- class_count: 23
  name: Gpu Nz Context
  property_count: 95
  slug: gpu-nz-context
layout: provider
mcp_servers:
- description: Remote MCP server at gpu.nz.
  name: gpu.nz MCP Server
  slug: gpu-nz-mcp-yml
modified: '2026-12-06'
name: gpu.nz
nav: Providers
network: true
overview: 'gpu.nz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Auth API, Catalog API, and 4 more. Tagged areas include Cloud, GPU, Rentals, Artificial Intelligence, and Compute.


  The gpu.nz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  gpu.nz''s developer surface includes getting-started guide, CLI, authentication, sandbox, pricing, API reference, documentation, and 25 more developer resources.'
plans:
- name: gpu.nz Plans Pricing
  plan_count: 2
  slug: gpu-nz-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: gpu.nz Rate Limits
  slug: gpu-nz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: gpu.nz API Rules
  rule_count: 65
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 8
  slug: gpu-nz-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.19
  coverage:
    artifact_dirs: 28
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gpu-nz/gpu-nz-2026-11-03T133001.png
security:
- kind: authentication
  name: gpu.nz Authentication
  slug: gpu-nz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: gpu.nz Domain Security
  slug: gpu-nz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-balance
  slug: gpu-nz-get_balance
  url: https://artifacts.apis.io/gpu-nz/skills/gpu-nz-get_balance.md
slug: gpu-nz
tags:
- Cloud
- GPU
- Rentals
- Artificial Intelligence
- Compute
website: https://gpu.nz/en
---

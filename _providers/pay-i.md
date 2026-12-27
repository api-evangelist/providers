---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: Anthropic Requests
  name: Pay-i Anthropic Requests API
  slug: pay-i-anthropic-requests-api
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: AWS Bedrock Requests
  name: Pay-i AWS Bedrock Requests API
  slug: pay-i-aws-bedrock-requests-api
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: Azure Anthropic Requests
  name: Pay-i Azure Anthropic Requests API
  slug: pay-i-azure-anthropic-requests-api
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: Azure OpenAI Requests
  name: Pay-i Azure OpenAI Requests API
  slug: pay-i-azure-openai-requests-api
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: System and Custom Categories
  name: Pay-i Categories API
  slug: pay-i-categories-api
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: Google Vertex Requests
  name: Pay-i Google Vertex Requests API
  slug: pay-i-google-vertex-requests-api
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: Ingest Requests
  name: Pay-i Ingest Events API
  slug: pay-i-ingest-events-api
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: KPIs
  name: Pay-i KP Is API
  slug: pay-i-kpis-api
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: Limits
  name: Pay-i Limits API
  slug: pay-i-limits-api
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: OpenAI Requests
  name: Pay-i OpenAI Requests API
  slug: pay-i-openai-requests-api
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: Public API for retrieving reports.
  name: Pay-i Reports API
  slug: pay-i-reports-api
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: Requests
  name: Pay-i Requests API
  slug: pay-i-requests-api
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: Resources
  name: Pay-i Resources API
  slug: pay-i-resources-api
- baseURL: https://api.pay-i.com
  baseurl_source: declared
  description: Use Cases
  name: Pay-i Use Cases API
  slug: pay-i-use-cases-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/pay-i/overlays/pay-i-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pay-i-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.pay-i.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.pay-i.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pay-i.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pay-i.com/reference/getlimits
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pay-i.com/docs/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://developer.pay-i.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pay-i.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pay-i.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pay-i
- group: company
  title: ''
  type: Blog
  url: https://www.pay-i.com/resources
- group: build
  href: https://artifacts.apis.io/pay-i/packages/pay-i-packages.yml
  title: ''
  type: Packages
  url: packages/pay-i-packages.yml
- group: build
  href: https://artifacts.apis.io/pay-i/packages/pay-i-packages.yml
  title: ''
  type: SDKs
  url: packages/pay-i-packages.yml
- group: agent
  href: https://artifacts.apis.io/pay-i/mcp/pay-i-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pay-i-mcp.yml
- group: build
  href: https://artifacts.apis.io/pay-i/mcp/pay-i-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pay-i-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pay-i/llms/pay-i-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pay-i-llms.txt
- group: agent
  href: https://artifacts.apis.io/pay-i/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pay-i/conformance/pay-i-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pay-i-conformance.yml
- group: design
  href: https://artifacts.apis.io/pay-i/errors/pay-i-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pay-i-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pay-i/lifecycle/pay-i-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pay-i-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/pay-i/security/pay-i-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pay-i-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pay-i/plans/pay-i-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pay-i-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pay-i/rate-limits/pay-i-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pay-i-rate-limits.yml
created: '2026-08-26'
description: 'Pay-i is a GenAI cost, capacity and ROI optimization platform founded by Microsoft veterans. It instruments generative-AI applications so enterprises can prove the business value of their AI spend. Pay-i exposes a REST API at api.pay-i.com built around three surfaces: a metering proxy that fronts OpenAI, Azure OpenAI, Anthropic, Azure Anthropic, AWS Bedrock and Google Vertex and records cost, latency and failure metadata for every inference request; an ingest API for submitting events from providers Pay-i does not proxy; and a management API covering Limits (spend budgets with risk thresholds and blocking states), Use Cases and their versions and instances, KPIs and value policies, Categories and Resources for model and price catalogs, and Reports. Instrumentation is driven by a family of xProxy-* request headers and first-party Python and TypeScript SDKs, plus an n8n community node and a Databricks integration.'
finops:
- has_sources: true
  method: derived
  name: Pay-i Finops
  primary_unit: ''
  service_category: ''
  slug: pay-i-finops
  template: true
image: https://cdn.prod.website-files.com/698b13d019d0be64f91a6ae7/69a72aad61995c2a45243b2e_open-graph.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.pay-i.com over HTTP; 4 tools listed.
  name: Pay-i MCP Server
  slug: pay-i-docs
modified: '2026-08-26'
name: Pay-i
nav: Providers
network: true
overview: 'Pay-i publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Anthropic Requests API, AWS Bedrock Requests API, Azure Anthropic Requests API, and 11 more. Tagged areas include Company, Artificial Intelligence, FinOps, Observability, and Cost Management.


  The Pay-i catalog on APIs.io includes 1 Spectral governance ruleset.


  Pay-i''s developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, and 18 more developer resources.'
plans:
- name: Pay-i Plans Pricing
  plan_count: 0
  slug: pay-i-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Pay-i Rate Limits
  slug: pay-i-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Pay-i API Rules
  rule_count: 52
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 6
  slug: pay-i-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 41.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.76
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 52.7
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 42.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/pay-i/pay-i-2026-09-02T150923.png
security:
- kind: authentication
  name: Pay-i Authentication
  slug: pay-i-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pay-i Domain Security
  slug: pay-i-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: pay-i-enforce-spend-limit
  slug: pay-i-enforce-spend-limit
  url: https://artifacts.apis.io/pay-i/skills/pay-i-enforce-spend-limit.md
- name: pay-i-ingest-cost-events
  slug: pay-i-ingest-cost-events
  url: https://artifacts.apis.io/pay-i/skills/pay-i-ingest-cost-events.md
- name: pay-i-instrument-genai-requests
  slug: pay-i-instrument-genai-requests
  url: https://artifacts.apis.io/pay-i/skills/pay-i-instrument-genai-requests.md
- name: pay-i-measure-use-case-value
  slug: pay-i-measure-use-case-value
  url: https://artifacts.apis.io/pay-i/skills/pay-i-measure-use-case-value.md
slug: pay-i
tags:
- Company
- Artificial Intelligence
- FinOps
- Observability
- Cost Management
- Generative AI
- LLM
- Analytics
- Governance
- Metering
website: https://www.pay-i.com/
---

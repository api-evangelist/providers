---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    mcp_registry_listing: hosted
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Lucas Andersen Agentic Access
  operation_count: 11
  slug: lucasandersen-ai-agentic-access
  summary_line: 11 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.lucasandersen.ai
  baseurl_source: declared
  description: K-1 partner basis worksheet
  name: Lucas Andersen Basis API
  slug: lucasandersen-ai-basis-api
- baseURL: https://api.lucasandersen.ai
  baseurl_source: declared
  description: Model Context Protocol server
  name: Lucas Andersen MCP API
  slug: lucasandersen-ai-mcp-api
- baseURL: https://api.lucasandersen.ai
  baseurl_source: declared
  description: MLP tax projection + analysis
  name: Lucas Andersen Mlp API
  slug: lucasandersen-ai-mlp-api
- baseURL: https://api.lucasandersen.ai
  baseurl_source: declared
  description: Supported MLPs + API status
  name: Lucas Andersen Reference API
  slug: lucasandersen-ai-reference-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/lucasandersen-ai/agentic-access/lucasandersen-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lucasandersen-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lucasandersen-ai/rules/lucasandersen-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lucasandersen-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lucasandersen-ai/json-ld/lucasandersen-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lucasandersen-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/lucasandersen-ai/vocabulary/lucasandersen-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lucasandersen-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lucasandersen-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lucasandersen-ai/data-model/lucasandersen-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lucasandersen-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/lucasandersen-ai/errors/lucasandersen-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lucasandersen-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lucasandersen-ai/conformance/lucasandersen-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lucasandersen-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lucasandersen-ai/llms/lucasandersen-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lucasandersen-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/lucasandersen-ai/mcp/lucasandersen-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lucasandersen-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/lucasandersen-ai/hosts/lucasandersen-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lucasandersen-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lucasandersen-ai/vendors/lucasandersen-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lucasandersen-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lucasandersen.ai/privacy
- group: auth
  href: https://artifacts.apis.io/lucasandersen-ai/authentication/lucasandersen-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lucasandersen-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lucasandersen-ai/security/lucasandersen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucasandersen-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lucasandersen.ai/
created: '2026-11-17'
description: Lucas Andersen provides independent MLP tax tools and guides for investors and financial decision‑makers. The platform offers free self‑serve calculators for K‑1 basis tracking, partnership tax modeling, and estate planning, alongside paid reconstruction workpapers for private partnership interests. All content is authored by Lucas Andersen, a finance professional with over $720M in institutional portfolio experience, ensuring accurate IRS‑compliant calculations and transparent methodology. The site emphasizes no affiliate links, ads, or sponsorships, focusing solely on reliable tax guidance.
image: https://lucasandersen.ai/og-image.png
json_schemas:
- name: CompareData
  property_count: 3
  slug: lucasandersen-ai-compare-data
- name: CompareInput
  property_count: 7
  slug: lucasandersen-ai-compare-input
- name: EstateData
  property_count: 4
  slug: lucasandersen-ai-estate-data
- name: EstateInput
  property_count: 5
  slug: lucasandersen-ai-estate-input
- name: ProjectData
  property_count: 1
  slug: lucasandersen-ai-project-data
- name: SuccessEnvelope
  property_count: 7
  slug: lucasandersen-ai-success-envelope
jsonld:
- class_count: 19
  name: Lucasandersen Ai Context
  property_count: 67
  slug: lucasandersen-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lucasandersen.ai.
  name: Lucas Andersen MCP Server
  slug: lucasandersen-ai-mcp-yml
modified: '2026-11-17'
name: Lucas Andersen
nav: Providers
network: true
overview: 'Lucas Andersen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Basis API, MCP API, Mlp API, and 1 more. Tagged areas include Company, Finance, Tax, MLP, and Tools.


  The Lucas Andersen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lucas Andersen''s developer surface includes authentication and 15 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Lucas Andersen API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 2
  slug: lucasandersen-ai-rules
score:
  band: thin
  composite: 30.7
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
    base: 31.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 17.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/lucasandersen-ai/lucasandersen-ai-2026-12-08T225446.png
security:
- kind: authentication
  name: Lucas Andersen Authentication
  slug: lucasandersen-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lucas Andersen Domain Security
  slug: lucasandersen-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lucasandersen-ai
tags:
- Company
- Finance
- Tax
- MLP
- Tools
website: https://lucasandersen.ai/
---

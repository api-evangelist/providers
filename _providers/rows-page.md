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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Rows.page Agentic Access
  operation_count: 28
  slug: rows-page-agentic-access
  summary_line: 28 operations · 18 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://rows.page
  baseurl_source: declared
  description: The Billing API from Rows.page — 2 operation(s) for billing.
  name: Rows.page Billing API
  slug: rows-page-billing-api
- baseURL: https://rows.page
  baseurl_source: declared
  description: The Datasets API from Rows.page — 8 operation(s) for datasets.
  name: Rows.page Datasets API
  slug: rows-page-datasets-api
- baseURL: https://rows.page
  baseurl_source: declared
  description: The Events API from Rows.page — 1 operation(s) for events.
  name: Rows.page Events API
  slug: rows-page-events-api
- baseURL: https://rows.page
  baseurl_source: declared
  description: The Fetch API from Rows.page — 1 operation(s) for fetch.
  name: Rows.page Fetch API
  slug: rows-page-fetch-api
- baseURL: https://rows.page
  baseurl_source: declared
  description: The Health API from Rows.page — 1 operation(s) for health.
  name: Rows.page Health API
  slug: rows-page-health-api
- baseURL: https://rows.page
  baseurl_source: declared
  description: The Interest API from Rows.page — 1 operation(s) for interest.
  name: Rows.page Interest API
  slug: rows-page-interest-api
- baseURL: https://rows.page
  baseurl_source: declared
  description: The Keys API from Rows.page — 2 operation(s) for keys.
  name: Rows.page Keys API
  slug: rows-page-keys-api
- baseURL: https://rows.page
  baseurl_source: declared
  description: The Me API from Rows.page — 1 operation(s) for me.
  name: Rows.page Me API
  slug: rows-page-me-api
- baseURL: https://rows.page
  baseurl_source: declared
  description: The Push API from Rows.page — 1 operation(s) for push.
  name: Rows.page Push API
  slug: rows-page-push-api
- baseURL: https://rows.page
  baseurl_source: declared
  description: The Raw API from Rows.page — 1 operation(s) for raw.
  name: Rows.page Raw API
  slug: rows-page-raw-api
- baseURL: https://rows.page
  baseurl_source: declared
  description: The Rows.page API API from Rows.page — 1 operation(s) for rows.page api.
  name: Rows.page Rows.page API
  slug: rows-page-rows-page-api-api
- baseURL: https://rows.page
  baseurl_source: declared
  description: The Uploads API from Rows.page — 3 operation(s) for uploads.
  name: Rows.page Uploads API
  slug: rows-page-uploads-api
- baseURL: https://rows.page
  baseurl_source: declared
  description: The V{n} API from Rows.page — 1 operation(s) for v{n}.
  name: Rows.page V{n} API
  slug: rows-page-v-n-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/rows-page/capabilities/rows-page-capability-edges.yml
  title: Rows.page Business Capability Map
  type: CapabilityMap
  url: capabilities/rows-page-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rows-page/agentic-access/rows-page-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rows-page-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rows-page/plans/rows-page-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rows-page-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rows-page/rules/rows-page-rules.yml
  title: ''
  type: Spectral
  url: rules/rows-page-rules.yml
- group: design
  href: https://artifacts.apis.io/rows-page/json-ld/rows-page-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rows-page-context.jsonld
- group: design
  href: https://artifacts.apis.io/rows-page/vocabulary/rows-page-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rows-page-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rows-page/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rows-page/data-model/rows-page-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rows-page-data-model.yml
- group: auth
  href: https://artifacts.apis.io/rows-page/authentication/rows-page-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rows-page-authentication.yml
- group: design
  href: https://artifacts.apis.io/rows-page/errors/rows-page-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rows-page-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rows-page/conformance/rows-page-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rows-page-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rows-page/llms/rows-page-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rows-page-llms.txt
- group: build
  href: https://artifacts.apis.io/rows-page/mcp/rows-page-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rows-page-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rows-page/mcp/rows-page-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rows-page-mcp.yml
- group: other
  href: https://artifacts.apis.io/rows-page/hosts/rows-page-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rows-page-hosts.yml
- group: other
  href: https://artifacts.apis.io/rows-page/vendors/rows-page-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rows-page-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://rows.page/docs/mcp
- group: auth
  href: https://artifacts.apis.io/rows-page/security/rows-page-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rows-page-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rows.page/
- group: docs
  title: ''
  type: Documentation
  url: https://rows.page/docs
- group: docs
  title: ''
  type: APIReference
  url: https://rows.page/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://rows.page/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rows.page/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rows.page/terms
created: '2026-11-23'
description: Rows.page provides an in-browser data workbench allowing users to upload, explore, and share CSV, JSON, and Parquet files without sign‑up. It offers free exploration with limits, paid plans for larger datasets, and features like SQL querying, version control, and link sharing. The platform emphasizes privacy, no‑account usage, and easy data transformation tools, positioning itself as a collaborative data analysis service.
image: https://rows.page/og/home.png
json_schemas:
- name: ApiKeyInfo
  property_count: 5
  slug: rows-page-api-key-info
- name: DatasetMeta
  property_count: 13
  slug: rows-page-dataset-meta
- name: DatasetResponse
  property_count: 6
  slug: rows-page-dataset-response
- name: FindingInput
  property_count: 8
  slug: rows-page-finding-input
- name: Finding
  property_count: 9
  slug: rows-page-finding
- name: PushResponse
  property_count: 15
  slug: rows-page-push-response
jsonld:
- class_count: 8
  name: Rows Page Context
  property_count: 51
  slug: rows-page-context
layout: provider
mcp_servers:
- description: Remote MCP server at rows.page requiring an API key.
  name: Rows.page MCP Server
  slug: rows-page-mcp-yml
modified: '2026-11-23'
name: Rows.page
nav: Providers
network: true
overview: 'Rows.page publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Billing API, Datasets API, Events API, and 10 more. Tagged areas include Data, Collaboration, CSV, JSON, and Parquet.


  The Rows.page catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rows.page''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: Rows.page Plans Pricing
  plan_count: 3
  slug: rows-page-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Rows.page API Rules
  rule_count: 47
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 5
  slug: rows-page-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.2
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 67.0
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rows.page Authentication
  slug: rows-page-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rows.page Domain Security
  slug: rows-page-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: rows-page-upload-file
  slug: rows-page-upload-file
  url: https://artifacts.apis.io/rows-page/skills/rows-page-upload-file.md
slug: rows-page
tags:
- Data
- Collaboration
- CSV
- JSON
- Parquet
website: https://rows.page/
---

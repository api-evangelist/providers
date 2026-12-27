---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Typed merchant data points API for Ballerine.
  name: Signal API
  slug: signal-api
- description: 'Typed merchant data points. Guides: /docs/signal-api on this docs host; agent index: /llms.txt. Set the base URL yourself: the quickstart names the host.'
  name: Ballerine Signal API Signal-api API
  slug: ballerine-signal-api-signal-api-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/ballerine/rules/ballerine-rules.yml
  title: ''
  type: Spectral
  url: rules/ballerine-rules.yml
- group: design
  href: https://artifacts.apis.io/ballerine/json-ld/ballerine-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ballerine-context.jsonld
- group: design
  href: https://artifacts.apis.io/ballerine/vocabulary/ballerine-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ballerine-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ballerine/conventions/ballerine-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ballerine-conventions.yml
- group: design
  href: https://artifacts.apis.io/ballerine/conventions/ballerine-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ballerine-conventions.yml
- group: design
  href: https://artifacts.apis.io/ballerine/conformance/ballerine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ballerine-conformance.yml
- group: design
  href: https://artifacts.apis.io/ballerine/data-model/ballerine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ballerine-data-model.yml
- group: design
  href: https://artifacts.apis.io/ballerine/errors/ballerine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ballerine-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/ballerine/llms/ballerine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ballerine-llms.txt
- group: agent
  href: https://artifacts.apis.io/ballerine/mcp/ballerine-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ballerine-mcp.yml
- group: other
  href: https://artifacts.apis.io/ballerine/hosts/ballerine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ballerine-hosts.yml
- group: other
  href: https://artifacts.apis.io/ballerine/vendors/ballerine-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ballerine-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://ballerine.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ballerine.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ballerine.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/ballerine/security/ballerine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ballerine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ballerine.com
created: '2026-12-10'
description: Ballerine provides an AI‑driven platform that transforms merchant risk management, underwriting, monitoring and compliance for payment service providers, banks and fintechs. Their agentic AI automates workflow, scales portfolio capacity and reduces headcount while ensuring audit‑ready, SOC‑2 and Mastercard‑certified operations. The solution integrates with existing payment infrastructure and offers customizable AI transformation programs.
image: https://cdn.prod.website-files.com/68b5d7ce342c5a0fe67bae1a/6ad68101292d7b103813b28c_meta_homepage.png
json_schemas:
- name: Catalog
  property_count: 7
  slug: ballerine-catalog
- name: CheckRequest
  property_count: 13
  slug: ballerine-check-request
- name: CheckResponse
  property_count: 21
  slug: ballerine-check-response
jsonld:
- class_count: 6
  name: Ballerine Context
  property_count: 57
  slug: ballerine-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.ballerine.app requiring an API key.
  name: Ballerine MCP Server
  slug: ballerine-mcp-yml
modified: '2026-12-10'
name: Ballerine
nav: Providers
network: true
overview: 'Ballerine publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Signal API Signal-api API, and 1 more. Tagged areas include Company, Artificial Intelligence, Merchant Risk, Compliance, and Fintech.


  The Ballerine catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ballerine''s developer surface includes engineering blog, documentation, API reference, and 14 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Ballerine API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 1
  slug: ballerine-rules
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 19.5
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.36
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 25.4
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Ballerine Domain Security
  slug: ballerine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ballerine
tags:
- Company
- Artificial Intelligence
- Merchant Risk
- Compliance
- Fintech
website: https://ballerine.com
---
